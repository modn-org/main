import contextlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest import mock

import autoupdate
from autoupdate import Held, Outcome, declared_version, is_descendant, render, update_provenance

OLD, NEW = "a" * 40, "b" * 40


def git_manifest(version: str, commit: str, kind: str = "git") -> dict:
    return {
        "id": "mod", "game": "balatro", "version": version,
        "sources": [{"kind": "git", "repository": "owner/repo", "commit": commit}],
        "checkver": {"kind": kind, "repository": "owner/repo"},
    }


class DeclaredVersion(unittest.TestCase):
    def test_follows_the_file_that_declared_the_recorded_version(self):
        old = {"lovely.toml": 'version = "1.0.0"', "mod.json": '{"version": "1.7.3a"}'}
        new = {"lovely.toml": 'version = "9.0.0"', "mod.json": '{"version": "1.7.4"}'}
        self.assertEqual(declared_version(old, new, "1.7.3a"), "1.7.4")

    def test_prefers_mod_metadata_to_a_lovely_placeholder(self):
        old = {"lovely.toml": 'version = "1.0.0"', "mod.lua": "--- VERSION: 1.0.0\n"}
        new = {"lovely.toml": 'version = "1.0.0"', "mod.lua": "--- VERSION: 1.1.0\n"}
        self.assertEqual(declared_version(old, new, "1.0.0"), "1.1.0")

    def test_reads_a_thunderstore_manifest(self):
        old = {"manifest.json": '{"version_number":"4.0.0"}'}
        new = {"manifest.json": '{"version_number":"4.1.0"}'}
        self.assertEqual(declared_version(old, new, "4.0.0"), "4.1.0")

    def test_holds_an_unknown_missing_or_unusable_version(self):
        old = {"mod.json": '{"version": "1.0.0"}'}
        for new, recorded in (
            (old, "2.0.0"),
            ({}, "1.0.0"),
            ({"mod.json": '{"version": "1.1 `x`"}'}, "1.0.0"),
        ):
            with self.subTest(new=new, recorded=recorded), self.assertRaises(Held):
                declared_version(old, new, recorded)


class Lineage(unittest.TestCase):
    def test_only_a_descendant_is_an_update(self):
        for relation, expected in (("ahead", True), ("behind", False), ("identical", False)):
            with self.subTest(relation), mock.patch.object(autoupdate, "run", return_value=relation):
                self.assertIs(is_descendant("owner/repo", OLD, NEW), expected)

    def test_a_diverged_or_unknown_commit_is_held(self):
        with mock.patch.object(autoupdate, "run", return_value="diverged"):
            self.assertRaises(Held, is_descendant, "owner/repo", OLD, NEW)
        with mock.patch.object(autoupdate, "run", side_effect=RuntimeError("404")):
            self.assertRaises(Held, is_descendant, "owner/repo", OLD, NEW)


class Check(unittest.TestCase):
    """Run `check` with a fake modn that rewrites the manifest like the real one."""

    def check(self, kind: str, new_version: str, declared: str, install_error: str = "") -> Outcome:
        with tempfile.TemporaryDirectory() as work:
            bucket = Path(work)
            path = bucket / "mods" / "balatro" / "mod.json"
            path.parent.mkdir(parents=True)
            path.write_text(json.dumps(git_manifest("1.0.0", OLD, kind), indent=2), newline="\n")

            def fake_modn(command, **_):
                target = Path(command[4]) / "mods" / "balatro" / "mod.json"
                target.write_text(json.dumps(git_manifest(new_version, NEW, kind), indent=2), newline="\n")
                report = {"packages": [{"status": "updated", "error": None}]}
                return subprocess.CompletedProcess(command, 0, json.dumps(report), "")

            files = [{"m.json": '{"version": "1.0.0"}'}, {"m.json": f'{{"version": "{declared}"}}'}]
            install = mock.Mock(side_effect=Held(install_error) if install_error else None)
            with mock.patch.object(autoupdate.subprocess, "run", fake_modn), \
                    mock.patch.object(autoupdate, "is_descendant", return_value=True), \
                    mock.patch.object(autoupdate, "version_files", return_value=files), \
                    mock.patch.object(autoupdate, "try_install", install):
                return autoupdate.check(bucket, "balatro", "mod", Path("modn"), Path("signer"))

    def test_a_branch_update_records_the_declared_version(self):
        outcome = self.check("git", f"git.{NEW}", "1.1.0")
        self.assertEqual((outcome.status, outcome.new["version"]), ("updated", "1.1.0"))
        self.assertEqual(json.loads(outcome.text), outcome.new)
        self.assertEqual(outcome.new["sources"][0]["commit"], NEW)

    def test_new_commits_without_a_new_version_are_not_an_update(self):
        self.assertEqual(self.check("git", f"git.{NEW}", "1.0.0").status, "unreleased")

    def test_a_tag_update_keeps_the_tag_version(self):
        outcome = self.check("git-tag", "1.2.0", "unused")
        self.assertEqual((outcome.status, outcome.new["version"]), ("updated", "1.2.0"))

    def test_an_https_release_stays_https(self):
        def url(version: str) -> str:
            return f"https://github.com/owner/repo/releases/download/v{version}/Mod-{version}.zip"

        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "mods" / "balatro" / "mod.json"
            path.parent.mkdir(parents=True)
            old = {
                "id": "mod", "version": "1.0.0", "blake3": "0", "checkver": {"kind": "github-release"},
                "sources": [{"kind": "https", "url": url("1.0.0")}],
            }
            path.write_text(json.dumps(old, indent=2), newline="\n")

            def fake_modn(command, **_):
                target = Path(command[4]) / "mods" / "balatro" / "mod.json"
                manifest = json.loads(target.read_text())
                self.assertEqual(manifest["sources"], [{
                    "kind": "github-release", "repository": "owner/repo",
                    "tag": "v1.0.0", "asset": "Mod-1.0.0.zip"}])
                manifest["sources"][0].update(tag="v1.1.0", asset="Mod-1.1.0.zip")
                target.write_text(json.dumps(manifest | {"version": "1.1.0"}, indent=2), newline="\n")
                report = {"packages": [{"status": "updated", "error": None}]}
                return subprocess.CompletedProcess(command, 0, json.dumps(report), "")

            with mock.patch.object(autoupdate.subprocess, "run", fake_modn), \
                    mock.patch.object(autoupdate, "try_install"):
                outcome = autoupdate.check(
                    Path(work), "balatro", "mod", Path("modn"), Path("signer"))
        self.assertEqual(outcome.status, "updated")
        self.assertEqual(outcome.new["sources"], [{"kind": "https", "url": url("1.1.0")}])

    def test_a_version_that_modn_refuses_is_held(self):
        outcome = self.check("git-tag", "1.2.0", "unused", "EXECUTABLE_PAYLOAD")
        self.assertEqual((outcome.status, outcome.detail), ("held", "EXECUTABLE_PAYLOAD"))


class Commit(unittest.TestCase):
    def test_commits_in_a_bucket_given_by_a_relative_path(self):
        with tempfile.TemporaryDirectory() as work, contextlib.chdir(work):
            bucket = Path("bucket")
            path = bucket / "mods" / "balatro" / "mod.json"
            path.parent.mkdir(parents=True)
            path.write_text("{}")
            (bucket / "PROVENANCE.md").write_text("")
            git = ("git", "-C", "bucket")
            for command in (("init", "--quiet"), ("config", "user.name", "t"),
                            ("config", "user.email", "t@example.com"), ("add", "."),
                            ("commit", "--quiet", "-m", "base")):
                subprocess.run([*git, *command], check=True)
            old, new = git_manifest("1.0.0", OLD), git_manifest("1.1.0", NEW)
            autoupdate.commit(bucket, Outcome("balatro", "mod", "updated", old, new, json.dumps(new)))
            shown = subprocess.run(
                [*git, "show", "--format=%s", "--name-only"], check=True, capture_output=True, text=True)
        self.assertEqual(
            shown.stdout.split("\n\n"), ["mod: Update to version 1.1.0", "mods/balatro/mod.json\n"])


class Reports(unittest.TestCase):
    def test_provenance_changes_only_the_rows_of_the_package(self):
        row = "| `{}` | {} | git | [owner/repo](https://github.com/owner/repo) | MIT | commit `{}` |"
        text = "\n".join([row.format("mod", "1.0.0", OLD), row.format("other", "1.0.0", OLD), ""])
        expected = "\n".join([row.format("mod", "1.1.0", NEW), row.format("other", "1.0.0", OLD), ""])
        self.assertEqual(
            update_provenance(text, git_manifest("1.0.0", OLD), git_manifest("1.1.0", NEW)), expected)

    def test_summary_names_every_group(self):
        old, new = git_manifest("1.0.0", OLD), git_manifest("1.1.0", NEW)
        text = render([
            Outcome("balatro", "a", "updated", old, new), Outcome("balatro", "b", "up_to_date", old),
            Outcome("balatro", "c", "held", old, new, detail="diverged"),
            Outcome("balatro", "d", "error", old, detail="no asset\nmatches"),
            Outcome("balatro", "e", "unreleased", old, new),
        ])
        self.assertIn("Checked 5 packages. 1 have a safe update.", text)
        self.assertIn(f"| `balatro/a` | 1.0.0 | 1.1.0 | [changes](https://github.com/owner/repo/compare/{OLD}...{NEW}) |", text)
        self.assertIn("diverged", text)
        self.assertIn("- `balatro/d`: no asset matches", text)
        self.assertIn("- `balatro/e`", text)
        self.assertNotIn("balatro/b", text)


if __name__ == "__main__":
    unittest.main()
