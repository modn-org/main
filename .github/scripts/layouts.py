"""Check what the Valheim module does with synthetic packages."""
import json
from pathlib import Path
import tempfile
import zipfile

from pack import pack
from validate import GAME_MARKERS, fixture_modn, require

GAME = "valheim"
DOCUMENTS = ("manifest.json", "icon.png", "README.md", "CHANGELOG.md", "LICENSE.txt")
LOADER = "BepInExPack_Valheim"

LOADER_FILES = {
    f"{LOADER}/winhttp.dll": "winhttp.dll",
    f"{LOADER}/doorstop_config.ini": "doorstop_config.ini",
    f"{LOADER}/.doorstop_version": ".doorstop_version",
    f"{LOADER}/BepInEx/config/BepInEx.cfg": "BepInEx/config/BepInEx.cfg",
    f"{LOADER}/BepInEx/core/BepInEx.dll": "BepInEx/core/BepInEx.dll",
    f"{LOADER}/BepInEx/core/BepInEx.Preloader.dll": "BepInEx/core/BepInEx.Preloader.dll",
}

PLACED = {
    "loader": {
        **LOADER_FILES,
        f"{LOADER}/changelog.txt": None,
        f"{LOADER}/start_game_bepinex.sh": None,
        f"{LOADER}/doorstop_libs/libdoorstop_x64.so": None,
    },
    "loose library": {
        "Extra Slots.English.json": "BepInEx/plugins/ExtraSlots/Extra Slots.English.json",
        "ExtraSlots.dll": "BepInEx/plugins/ExtraSlots/ExtraSlots.dll",
    },
    "plugins folder": {
        "plugins/Example.dll": "BepInEx/plugins/Example/Example.dll",
        "plugins/Translations/English/a.json":
            "BepInEx/plugins/Example/Translations/English/a.json",
        "plugins/Translations/French/a.json":
            "BepInEx/plugins/Example/Translations/French/a.json",
    },
    "full BepInEx path": {
        "BepInEx/plugins/Example.dll": "BepInEx/plugins/Example/Example.dll",
        "BepInEx/config/example.cfg": "BepInEx/config/example.cfg",
    },
    "wrapped plugins folder": {
        "BetterArchery/plugins/BetterArchery.dll":
            "BepInEx/plugins/BetterArchery/BetterArchery.dll",
        "BetterArchery/plugins/SFX/exhale.wav": "BepInEx/plugins/BetterArchery/SFX/exhale.wav",
    },
    "folder in another case": {
        "Plugins/Example.dll": "BepInEx/plugins/Example/Example.dll",
        "Plugins/Sounds/horn.wav": "BepInEx/plugins/Example/Sounds/horn.wav",
    },
    "settings beside a library": {
        "Warfare.dll": "BepInEx/plugins/Warfare/Warfare.dll",
        "config/Translations/Warfare/English.yml":
            "BepInEx/config/Translations/Warfare/English.yml",
    },
    "patcher": {
        "config/HookGen.cfg": "BepInEx/config/HookGen.cfg",
        "patchers/HookGen/HookGen.dll": "BepInEx/patchers/HookGen/HookGen/HookGen.dll",
    },
    "core and monomod": {
        "core/Example.dll": "BepInEx/core/Example/Example.dll",
        "monomod/Assembly.Example.mm.dll":
            "BepInEx/monomod/Example/Assembly.Example.mm.dll",
        "plugins/Example.dll": "BepInEx/plugins/Example/Example.dll",
    },
    "loose monomod patch": {
        "Assembly.Example.mm.dll": "BepInEx/monomod/Assembly.Example.mm/Assembly.Example.mm.dll",
    },
    "unknown folder": {
        "QuickStack.dll": "BepInEx/plugins/QuickStack/QuickStack.dll",
        "Translations/QuickStack.English.json":
            "BepInEx/plugins/QuickStack/QuickStack.English.json",
    },
    "SlimVML": {
        "SlimVML/Example.dll": "BepInEx/SlimVML/Example/Example.dll",
    },
    "libraries with the name of a document": {
        "ChangelogViewer.dll": "BepInEx/plugins/ChangelogViewer+LicenseManager/ChangelogViewer.dll",
        "LicenseManager.dll":
            "BepInEx/plugins/ChangelogViewer+LicenseManager/LicenseManager.dll",
    },
    "library name without a letter": {
        "\u6a21\u7ec4.dll": "BepInEx/plugins/mod-6c8bf2fe/\u6a21\u7ec4.dll",
    },
    "loader files in another folder": {
        "x/BepInEx/core/BepInEx.Preloader.dll":
            "BepInEx/core/winhttp/BepInEx.Preloader.dll",
        "x/winhttp.dll": "BepInEx/plugins/winhttp/winhttp.dll",
    },
    "bundled shared library": {
        "0Harmony.dll": "BepInEx/plugins/Example/0Harmony.dll",
        "ServerSync.dll": "BepInEx/plugins/Example/ServerSync.dll",
        "Example.dll": "BepInEx/plugins/Example/Example.dll",
    },
    "many libraries": {
        f"{name}.dll": f"BepInEx/plugins/A+B+C+2/{name}.dll" for name in "ABCDE"
    },
    "one library in two folders": {
        "plugins/Example.dll": "BepInEx/plugins/Example/Example.dll",
        "plugins/old/example.dll": "BepInEx/plugins/Example/old/example.dll",
    },
    "no library": {
        "Sounds/horn.wav": "BepInEx/plugins/mod-2919e103/horn.wav",
    },
}

INSTALLED = {
    "loader": LOADER_FILES,
    "large mod": ["plugins/Large.dll", *(f"plugins/Sounds/{n}.wav" for n in range(200))],
    "first of one folder": ["Zeta.dll", "first.txt"],
    "second of one folder": ["Zeta.dll", "second.txt"],
    "library mod": ["Jotunn.dll"],
    "mod that bundles the library": ["Jotunn.dll", "MyMod.dll"],
}

BLOCKED = {
    "only documents": ({}, "NO_INSTALLABLE_FILES"),
    "program": ({"Setup.exe": None}, "EXECUTABLE_PAYLOAD"),
    "game file": ({"valheim_Data/Managed/a.dll": None}, "GAME_FILE_PAYLOAD"),
    "two files with one place": (
        {"Example.dll": None, "English/a.json": None, "French/a.json": None},
        "DUPLICATE_DESTINATION"),
    "unknown loader file": (
        {**LOADER_FILES, f"{LOADER}/other.dll": None}, "UNRECOGNIZED_LAYOUT"),
    "mod in the loader package": (
        {**LOADER_FILES, f"{LOADER}/BepInEx/plugins/Other/other.dll": None},
        "UNRECOGNIZED_LAYOUT"),
}


def check_layouts(bucket: Path, modn_binary: Path, signer: Path) -> str:
    with tempfile.TemporaryDirectory() as work:
        work = Path(work)
        archive = work / "bucket.zip"
        pack(bucket, archive)
        modn = fixture_modn(archive, modn_binary, signer, work)
        modn("bucket", "update")
        game = work / "game"
        marker = game / GAME_MARKERS[GAME]
        marker.parent.mkdir(parents=True)
        marker.write_bytes(b"validation fixture")

        def install(name: str, files, approval: str) -> dict:
            package = work / f"{name}.zip"
            with zipfile.ZipFile(package, "w") as contents:
                for entry in (*DOCUMENTS, *files):
                    contents.writestr(entry, f"{name} {entry}")
            return modn("install", str(package), "--game", GAME,
                        "--path", str(game), approval)

        def plan(name: str, files) -> dict:
            return install(name, files, "--dry-run")

        def findings() -> set[str]:
            report = modn("doctor", "--game", GAME, "--path", str(game))
            return {item["code"] for item in report["findings"]}

        def check_places() -> None:
            for name, files in PLACED.items():
                planned = plan(name, files)
                require(not planned["blockers"], f"{name}: blocked: {planned['blockers']}")
                actual = {item["source"]: item["destination"] for item in planned["operations"]}
                expected = {source: place for source, place in files.items() if place}
                require(actual == expected, f"{name}: placed {json.dumps(actual, indent=1)}")
                claims = [item["owned_directory"] for item in planned["operations"]
                          if item.get("owned_directory")]
                require(not claims, f"{name}: claims {claims}")

        check_places()
        for name, (files, code) in BLOCKED.items():
            codes = {item["code"] for item in plan(name, files)["blockers"]}
            require(code in codes, f"{name}: expected {code}, got {sorted(codes)}")

        require("BEPINEX_MISSING" in findings(), "doctor does not miss the loader")
        for name, files in INSTALLED.items():
            install(name, files, "--yes")
        found = findings()
        require("BEPINEX_PRESENT" in found and "UNMANAGED_CONTENT" not in found,
                f"doctor reports {sorted(found)} after the installs")
        scanned = {item["relative_path"]
                   for item in modn("scan", "--game", GAME, "--path", str(game))["mods"]}
        folders = ("Large", "Zeta", "Jotunn", "Jotunn+MyMod")
        require(scanned == {f"BepInEx/plugins/{name}" for name in folders},
                f"scan finds {sorted(scanned)}")
        manual = game / "BepInEx" / "core" / "Manual"
        manual.mkdir()
        require("UNMANAGED_CONTENT" in findings(), "doctor does not see a manual mod")
        manual.rmdir()
        check_places()
        settings = "BepInEx/config/BepInEx.cfg"
        (game / settings).write_bytes(b"changed by the player")
        kept = plan("loader", LOADER_FILES).get("kept_settings")
        require(kept == [settings], f"a changed settings file: keeps {kept}")
    return (f"Checked {len(PLACED)} placed and {len(BLOCKED)} blocked Valheim layouts "
            f"and installed {len(INSTALLED)} packages.")
