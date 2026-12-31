"""Validate the main bucket with a modn binary and write its release ZIP.

The modn binary must be built with the `test-main-key` feature. Validation
signs a copy of the ZIP with an ephemeral key from the `sign_catalog` example,
so the release ZIP in the output directory stays unsigned.
"""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile

from metadata import metadata_problems
from pack import pack

REQUIRED_COLLECTIONS = ("essentials", "featured")

SEMVER_RE = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")

GAME_MARKERS = {
    "cyberpunk-2077": "bin/x64/Cyberpunk2077.exe",
    "balatro": "Balatro.exe",
    "valheim": "valheim.exe",
}


class ValidationError(Exception):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def current_releases(bucket: Path) -> set[tuple[str, str]]:
    return {
        (path.parent.name, path.stem)
        for path in (bucket / "mods").glob("*/*.json")
        if "@" not in path.stem
    }


def require_metadata(bucket: Path) -> None:
    for path in sorted((bucket / "mods").glob("*/*.json")):
        problems = metadata_problems(json.loads(path.read_text(encoding="utf-8")))
        require(not problems, f"{path.relative_to(bucket).as_posix()}: {', '.join(problems)}")


def sign_copy(archive: Path, signer: Path, work: Path) -> tuple[Path, str]:
    """Sign a copy of the archive with an ephemeral key; return it and the public key."""
    extracted = work / "extracted"
    with zipfile.ZipFile(archive) as contents:
        contents.extractall(extracted)
    signed = work / "main-bucket.zip"
    shutil.copyfile(archive, signed)
    public_key = work / "main-bucket.pub"
    result = subprocess.run(
        [str(signer.resolve()), str(extracted), f"{signed}.minisig", str(public_key)],
        capture_output=True, text=True, check=False)
    require(result.returncode == 0, f"sign_catalog: {result.stderr.strip()}")
    return signed, public_key.read_text(encoding="ascii")


def parse_semver(value: object, context: str) -> tuple[int, int, int]:
    require(isinstance(value, str), f"{context} must be a version string")
    match = SEMVER_RE.match(value)
    require(match is not None, f"{context} is not a plain X.Y.Z version: {value!r}")
    return tuple(int(part) for part in match.groups())


def write_requires(archive: Path, output: Path) -> dict[str, object]:
    """Generate and validate main-bucket.requires.json from the packed archive."""
    with zipfile.ZipFile(archive) as contents:
        names = set(contents.namelist())
        require("bucket.json" in names, "packed bucket is missing bucket.json")
        bucket_meta = json.loads(contents.read("bucket.json").decode("utf-8"))
        schema_version = bucket_meta.get("schema_version")
        require(
            isinstance(schema_version, int) and not isinstance(schema_version, bool) and schema_version >= 2,
            f"invalid bucket.json schema_version: {schema_version!r}",
        )
        module_paths = sorted(
            name for name in names
            if name.startswith("games/") and name.endswith("/module.json") and name.count("/") == 2
        )
        require(bool(module_paths), "packed bucket has no games/*/module.json")
        highest: tuple[tuple[int, int, int], str] | None = None
        for module_path in module_paths:
            module = json.loads(contents.read(module_path).decode("utf-8"))
            raw = module.get("min_modn_version")
            parsed = parse_semver(raw, f"{module_path} min_modn_version")
            if highest is None or parsed > highest[0]:
                highest = (parsed, raw)
    assert highest is not None
    document = {"schema_version": schema_version, "min_modn_version": highest[1]}
    requires_path = output.resolve() / "main-bucket.requires.json"
    requires_path.write_text(json.dumps(document, separators=(",", ":")) + "\n", encoding="utf-8")
    loaded = json.loads(requires_path.read_text(encoding="utf-8"))
    require(loaded == document, "main-bucket.requires.json failed round-trip validation")
    return document


def fixture_modn(archive: Path, modn_binary: Path, signer: Path, work: Path):
    """Return a function that runs modn against a signed copy of the archive, with its state in work."""
    signed, public_key = sign_copy(archive, signer, work)
    env = {key: value for key, value in os.environ.items() if not key.startswith("MODN_")}
    env["LOCALAPPDATA"] = str(work / "data")
    env["APPDATA"] = str(work / "appdata")
    (work / "appdata").mkdir()
    env["MODN_MAIN_BUCKET_SOURCE"] = str(signed)
    env["MODN_TEST_MAIN_BUCKET_PUBLIC_KEY"] = public_key

    def modn(*command: str):
        result = subprocess.run(
            [str(modn_binary.resolve()), "--json", "--state-dir", str(work / "state"),
             *command],
            env=env, capture_output=True, text=True, check=False)
        require(result.returncode == 0, f"modn {' '.join(command)}: {result.stderr.strip()}")
        return json.loads(result.stdout)

    return modn


def validate(bucket: Path, modn_binary: Path, signer: Path, output: Path) -> str:
    require_metadata(bucket)
    archive = output.resolve() / "main-bucket.zip"
    pack(bucket, archive)
    requires = write_requires(archive, output)
    with tempfile.TemporaryDirectory() as work:
        work = Path(work)
        repeat = work / "repeat.zip"
        pack(bucket, repeat)
        require(repeat.read_bytes() == archive.read_bytes(), "packing is not deterministic")
        modn = fixture_modn(archive, modn_binary, signer, work)
        require(modn("bucket", "update")["changed"], "first update reported no change")
        require(not modn("bucket", "update")["changed"], "repeated update reported a change")
        listed = {(p["game"], p["id"]) for p in modn("search") if p["bucket"] == "main"}
        expected = current_releases(bucket)
        require(listed == expected, f"search differs from manifests: {sorted(listed ^ expected)}")
        games = sorted({game for game, _ in expected})
        for game in games:
            require(game in GAME_MARKERS, f"no installation marker for {game} in validate.py")
            marker = work / "games" / game / GAME_MARKERS[game]
            marker.parent.mkdir(parents=True, exist_ok=True)
            marker.write_bytes(b"validation fixture")
            for collection in REQUIRED_COLLECTIONS:
                path = bucket / "collections" / game / f"{collection}.json"
                require(path.is_file(), f"no {collection} collection for {game}")
        for listing in modn("collection", "list"):
            reference = f"main/{listing['game']}/{listing['id']}"
            missing = modn("collection", "show", reference)["missing"]
            require(not missing, f"{reference} lists unpublished mods: {', '.join(missing)}")
        for game, package in sorted(expected):
            reference = f"main/{game}/{package}"
            # The validator is a disposable fixture, so it approves every
            # declared native injector explicitly. Lovely also reaches a
            # plan as Steamodded's dependency.
            plan = modn(
                "install", reference, "--dry-run",
                "--allow-native-injector",
                "--path", str(work / "games" / game),
            )
            require(plan["package"] == reference, f"{reference} planned {plan['package']}")
    return (
        f"Validated {len(expected)} packages for {len(games)} games: {', '.join(games)} "
        f"(requires schema_version={requires['schema_version']}, min_modn_version={requires['min_modn_version']})"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bucket", type=Path)
    parser.add_argument("modn", type=Path)
    parser.add_argument("signer", type=Path, help="the modn-core sign_catalog example")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        print(validate(args.bucket, args.modn, args.signer, args.output))
    except ValidationError as error:
        raise SystemExit(f"bucket validation failed: {error}") from None


if __name__ == "__main__":
    main()
