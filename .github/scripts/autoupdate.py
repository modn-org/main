"""Update the package manifests from their upstream GitHub repositories.

`modn catalog checkver --update` finds each newer upstream release and pins it.
This script keeps an update only when it is safe to propose:

- A new Git commit must descend from the pinned commit. A release that the
  pinned commit already contains is not an update.
- A package that follows a branch gets the version that the mod declares in its
  own files. New commits without a new version are not an update.
- The pinned modn must download the new version and plan its installation.

Each accepted update becomes one commit in the bucket repository. Run it in a
clean checkout with a modn that has the `test-main-key` feature.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from pack import pack
from validate import GAME_MARKERS, ValidationError, current_releases, fixture_modn

WORKERS = 6
RELEASE_URL = re.compile(r"https://github\.com/([^/]+/[^/]+)/releases/download/([^/]+)/([^/]+)")
VERSION_TEXT = re.compile(r"[0-9A-Za-z][0-9A-Za-z.+~_-]{0,63}")
# In order of preference: `lovely.toml` often keeps a placeholder version.
VERSION_FIELDS = (
    (".json", re.compile(r'"version(?:_number)?"\s*:\s*"([^"]*)"')),
    (".lua", re.compile(r"^-{2,}\s*VERSION\s*:\s*(\S+)", re.MULTILINE | re.IGNORECASE)),
    (".toml", re.compile(r'^version\s*=\s*"([^"]*)"', re.MULTILINE)),
)


class Held(Exception):
    """A newer upstream exists, but a maintainer must handle it."""


@dataclass
class Outcome:
    game: str
    id: str
    status: str
    old: dict
    new: dict | None = None
    text: str = ""
    detail: str = ""


def run(*command: object, cwd: Path | None = None) -> str:
    result = subprocess.run(
        [str(part) for part in command], cwd=cwd, capture_output=True, encoding="utf-8",
        errors="replace", check=False)
    if result.returncode != 0:
        raise RuntimeError(f"{command[0]} {command[1]}: {result.stderr.strip()}")
    return result.stdout


def github_source(manifest: dict) -> dict:
    """The first GitHub source, with a release asset URL read as a release selector."""
    for source in manifest["sources"]:
        if source["kind"] in ("git", "github-release"):
            return source
        if match := RELEASE_URL.fullmatch(source.get("url", "")):
            repository, tag, asset = match.groups()
            return {"kind": "github-release", "repository": repository, "tag": tag, "asset": asset}
    raise RuntimeError("the manifest has no GitHub source")


def replace_source(text: str, before: dict, after: dict) -> str:
    before, after = (json.dumps(s, indent=2).replace("\n", "\n    ") for s in (before, after))
    if text.count(before) != 1:
        raise RuntimeError("the manifest source does not have the usual JSON layout")
    return text.replace(before, after)


def https_source(release: dict) -> dict:
    return {
        "kind": "https",
        "url": "https://github.com/{repository}/releases/download/{tag}/{asset}".format(**release),
    }


def declared_version(old_files: dict[str, str], new_files: dict[str, str], recorded: str) -> str:
    """Read the new version from the field that declared the recorded version."""
    for suffix, field in VERSION_FIELDS:
        paths = sorted((p for p in old_files if p.endswith(suffix)), key=lambda p: (p.count("/"), p))
        for path in paths:
            before = field.findall(old_files[path])
            if recorded not in before:
                continue
            after = field.findall(new_files.get(path, ""))
            if len(after) != len(before):
                raise Held(f"`{path}` no longer declares the version the same way")
            version = after[before.index(recorded)]
            if not VERSION_TEXT.fullmatch(version):
                raise Held(f"`{path}` declares an unusable version")
            return version
    raise Held(f"no upstream file declares the recorded version {recorded}")


def version_files(repository: str, commits: list[str]) -> list[dict[str, str]]:
    """Read the text files that can declare a version at each commit."""
    with tempfile.TemporaryDirectory() as work:
        git = ("git", "-C", work)
        run(*git, "init", "--quiet", "--bare")
        run(*git, "fetch", "--quiet", "--depth=1", f"https://github.com/{repository}", *commits)
        trees = []
        for commit in commits:
            names = run(*git, "ls-tree", "-r", "-z", "--name-only", commit).split("\0")
            suffixes = tuple(suffix for suffix, _ in VERSION_FIELDS)
            trees.append({
                name: run(*git, "show", f"{commit}:{name}")
                for name in names if name.endswith(suffixes) and name.count("/") < 2
            })
        return trees


def is_descendant(repository: str, old: str, new: str) -> bool:
    """Whether the new commit is ahead of the pinned one, not already part of it."""
    try:
        relation = run(
            "gh", "api", f"repos/{repository}/compare/{old}...{new}", "--jq", ".status").strip()
    except RuntimeError as error:
        raise Held(f"GitHub cannot compare it with the pinned commit: {error}") from None
    if relation == "diverged":
        raise Held("its commit does not descend from the pinned commit")
    return relation == "ahead"


def dependents(bucket: Path, game: str, package: str) -> list[str]:
    found = []
    for path in sorted((bucket / "mods" / game).glob("*.json")):
        if "@" not in path.stem:
            if package in json.loads(path.read_bytes()).get("dependencies", []):
                found.append(path.stem)
    return found


def try_install(bucket: Path, game: str, package: str, modn: Path, signer: Path) -> None:
    """Download the package, plan it, and plan every package that depends on it."""
    with tempfile.TemporaryDirectory() as work:
        work = Path(work)
        archive = work / "bucket.zip"
        pack(bucket, archive)
        call = fixture_modn(archive, modn, signer, work)
        root = work / "game"
        marker = root / GAME_MARKERS[game]
        marker.parent.mkdir(parents=True)
        marker.write_bytes(b"validation fixture")
        plan = ("--dry-run", "--allow-native-injector", "--path", str(root))
        try:
            call("bucket", "update")
            call("install", f"main/{game}/{package}", "--download", *plan)
            for dependent in dependents(bucket, game, package):
                call("install", f"main/{game}/{dependent}", *plan)
        except ValidationError as error:
            _, _, message = str(error).partition(': {"error":')
            raise Held(f"modn refuses it: {message or error}") from None


def check(source: Path, game: str, package: str, modn: Path, signer: Path) -> Outcome:
    path = Path("mods") / game / f"{package}.json"
    old = json.loads((source / path).read_bytes())
    with tempfile.TemporaryDirectory() as work:
        bucket = Path(work) / "bucket"
        shutil.copytree(source, bucket, ignore=shutil.ignore_patterns(".git", "dist"))
        # `modn catalog checkver` updates only `github-release` sources. The bucket
        # keeps `https` ones, because Modn installs them without the GitHub API.
        https = "checkver" in old and old["sources"][0]["kind"] == "https"
        if https:
            text = (source / path).read_bytes().decode("utf-8")
            text = replace_source(text, old["sources"][0], github_source(old))
            (bucket / path).write_bytes(text.encode("utf-8"))
        result = subprocess.run(
            [str(modn.resolve()), "--json", "catalog", "checkver", str(bucket),
             f"{game}/{package}", "--update"],
            capture_output=True, encoding="utf-8", check=False)
        try:
            report = json.loads(result.stdout)["packages"][0]
        except (ValueError, LookupError):
            return Outcome(game, package, "error", old, detail=result.stderr.strip())
        if report["status"] != "updated":
            return Outcome(game, package, report["status"], old, detail=report["error"] or "")
        text = (bucket / path).read_bytes().decode("utf-8")
        new = json.loads(text)
        if https:
            text = replace_source(text, new["sources"][0], https_source(new["sources"][0]))
            new = json.loads(text)
            (bucket / path).write_bytes(text.encode("utf-8"))
        try:
            source_old, source_new = github_source(old), github_source(new)
            if source_new["kind"] == "git":
                commits = [source_old["commit"], source_new["commit"]]
                if not is_descendant(source_new["repository"], *commits):
                    return Outcome(game, package, "up_to_date", old)
                if new["checkver"]["kind"] == "git":
                    files = version_files(source_new["repository"], commits)
                    version = declared_version(*files, old["version"])
                    if version == old["version"]:
                        return Outcome(game, package, "unreleased", old, new)
                    text = text.replace(json.dumps(new["version"]), json.dumps(version), 1)
                    new = json.loads(text)
                    (bucket / path).write_bytes(text.encode("utf-8"))
            try_install(bucket, game, package, modn, signer)
        except Held as reason:
            return Outcome(game, package, "held", old, new, detail=str(reason))
        except RuntimeError as error:
            return Outcome(game, package, "error", old, detail=str(error))
    return Outcome(game, package, "updated", old, new, text)


def update_provenance(text: str, old: dict, new: dict) -> str:
    """Rewrite the version and pin cells of every row of one package."""
    source = github_source(new)
    if source["kind"] == "git":
        pin = f"commit `{source['commit']}`"
    else:
        pin = f"tag `{source['tag']}`, asset `{source['asset']}`, BLAKE3 `{new['blake3']}`"
    lines = text.split("\n")
    for index, line in enumerate(lines):
        cells = line.split(" | ")
        if cells[0] != f"| `{old['id']}`" or f"github.com/{source['repository']})" not in line:
            continue
        cells[1] = new["version"]
        if len(cells) == 6:
            cells[5] = f"{pin} |"
        lines[index] = " | ".join(cells)
    return "\n".join(lines)


def commit(bucket: Path, outcome: Outcome) -> None:
    manifest = f"mods/{outcome.game}/{outcome.id}.json"
    (bucket / manifest).write_bytes(outcome.text.encode("utf-8"))
    provenance = bucket / "PROVENANCE.md"
    text = provenance.read_bytes().decode("utf-8")
    provenance.write_bytes(update_provenance(text, outcome.old, outcome.new).encode("utf-8"))
    run("git", "add", manifest, provenance.name, cwd=bucket)
    run("git", "commit", "--quiet", "-m",
        f"{outcome.id}: Update to version {outcome.new['version']}", cwd=bucket)


def changes_link(outcome: Outcome) -> str:
    old, new = github_source(outcome.old), github_source(outcome.new)
    before, after = (s.get("commit") or s["tag"] for s in (old, new))
    return f"[changes](https://github.com/{new['repository']}/compare/{before}...{after})"


def one_line(text: str) -> str:
    return " ".join(text.split()).replace("|", "\\|")[:400]


def render(outcomes: list[Outcome]) -> str:
    groups = {
        status: [o for o in outcomes if o.status == status]
        for status in ("updated", "held", "error", "unreleased")
    }
    lines = [f"Checked {len(outcomes)} packages. {len(groups['updated'])} have a safe update."]
    if groups["updated"]:
        lines += ["", "| Package | From | To | Upstream |", "| --- | --- | --- | --- |"]
        lines += [
            f"| `{o.game}/{o.id}` | {o.old['version']} | {o.new['version']} | {changes_link(o)} |"
            for o in groups["updated"]
        ]
        lines += [
            "", "Modn downloaded and planned each new version. Check these by hand, because this "
            "workflow does not change them: `dependencies`, `dependency_versions` and descriptions.",
        ]
    if groups["held"]:
        lines += ["", "### Held back", ""]
        lines += [
            f"- `{o.game}/{o.id}` {o.old['version']} ({changes_link(o)}): {one_line(o.detail)}"
            for o in groups["held"]
        ]
    if groups["error"]:
        lines += ["", "### Checks that failed", ""]
        lines += [f"- `{o.game}/{o.id}`: {one_line(o.detail)}" for o in groups["error"]]
    if groups["unreleased"]:
        lines += ["", "### New commits without a new version", ""]
        lines += [f"- `{o.game}/{o.id}` ({changes_link(o)})" for o in groups["unreleased"]]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("bucket", type=Path)
    parser.add_argument("modn", type=Path)
    parser.add_argument("signer", type=Path, help="the modn-core sign_catalog example")
    parser.add_argument("summary", type=Path, help="Markdown report to write")
    args = parser.parse_args()
    if run("git", "status", "--porcelain", cwd=args.bucket).strip():
        raise SystemExit("the bucket checkout has uncommitted changes")
    packages = sorted(current_releases(args.bucket))
    with ThreadPoolExecutor(WORKERS) as pool:
        outcomes = list(pool.map(
            lambda package: check(args.bucket, *package, args.modn, args.signer), packages))
    for outcome in outcomes:
        if outcome.status == "updated":
            commit(args.bucket, outcome)
    summary = render(outcomes)
    args.summary.write_text(summary, encoding="utf-8")
    print(summary)
    if output := os.environ.get("GITHUB_OUTPUT"):
        with open(output, "a", encoding="utf-8") as file:
            for status in ("updated", "error"):
                file.write(f"{status}={sum(o.status == status for o in outcomes)}\n")


if __name__ == "__main__":
    main()
