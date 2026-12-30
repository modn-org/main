"""Tag vocabulary of the bucket and the display metadata each manifest needs."""

TAGS = {
    "balatro": {
        "audio": "music and sound",
        "blinds": "new or changed blinds",
        "cheats": "spawning items, seed search or run editing",
        "consumables": "Tarot, Planet, Spectral or new consumable cards",
        "content": "broad expansions with several kinds of content",
        "controls": "keyboard, mouse and touch input",
        "decks": "decks, sleeves and deck building",
        "framework": "loaders and libraries that other mods need",
        "gameplay": "changed rules, difficulty or run setup",
        "humor": "jokes and parodies",
        "integration": "links to other programs",
        "interface": "on-screen information and menus",
        "jokers": "new or changed Jokers",
        "multiplayer": "play with other people",
        "quality-of-life": "small conveniences that keep the rules",
        "textures": "replaced or recoloured art",
        "tools": "debugging, save states and run analysis",
    },
    "cyberpunk-2077": {
        "controls": "key bindings and input",
        "framework": "loaders and libraries that other mods need",
        "interface": "on-screen information and menus",
        "scripting": "script languages and libraries",
    },
}

REQUIRED = ("summary", "authors", "tags")


def metadata_problems(manifest: dict) -> list[str]:
    problems = [f"missing {field}" for field in REQUIRED if not manifest.get(field)]
    allowed = TAGS.get(manifest["game"], {})
    problems += [
        f"unknown tag {tag!r}" for tag in manifest.get("tags", []) if tag not in allowed
    ]
    return problems
