"""Check where the Valheim module places the files of synthetic packages."""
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
    "bundled shared library": {
        "0Harmony.dll": "BepInEx/plugins/Example/0Harmony.dll",
        "Example.dll": "BepInEx/plugins/Example/Example.dll",
    },
    "no library": {
        "Sounds/horn.wav": "BepInEx/plugins/mod-2919e103/horn.wav",
    },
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

        def plan(name: str, files) -> dict:
            package = work / f"{name}.zip"
            with zipfile.ZipFile(package, "w") as contents:
                for entry in (*DOCUMENTS, *files):
                    contents.writestr(entry, entry)
            return modn("install", str(package), "--game", GAME,
                        "--path", str(game), "--dry-run")

        for name, files in PLACED.items():
            planned = plan(name, files)
            require(not planned["blockers"], f"{name}: blocked: {planned['blockers']}")
            actual = {item["source"]: item["destination"] for item in planned["operations"]}
            expected = {source: place for source, place in files.items() if place}
            require(actual == expected, f"{name}: placed {json.dumps(actual, indent=1)}")
        for name, (files, code) in BLOCKED.items():
            codes = {item["code"] for item in plan(name, files)["blockers"]}
            require(code in codes, f"{name}: expected {code}, got {sorted(codes)}")
    return f"Checked {len(PLACED)} placed and {len(BLOCKED)} blocked Valheim layouts."
