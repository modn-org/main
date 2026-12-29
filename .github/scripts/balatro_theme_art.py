"""Generate the original art of the Balatro theme `ante-up`.

The script uses only the Python standard library and reads no game file. It
writes `icon.png` and one tileable paint swirl for the theme and for each
variant.

Usage:
    python .github/scripts/balatro_theme_art.py themes/balatro/ante-up/assets
"""
import math
from pathlib import Path
import struct
import sys
import zlib

SWIRL_CELLS = 256
SWIRL_CELL_PIXELS = 6
SWIRL_SHADES = 5

# Centre x, centre y, radius and turns, inside one tile of tau by tau.
VORTICES = (
    (1.9, 2.0, 1.9, 0.9),
    (4.4, 4.5, 1.75, -0.8),
)

SWIRLS = {
    "swirl.png": ((168, 50, 46), (14, 92, 150), (28, 38, 43)),
    "swirl-small-blind.png": ((47, 104, 84), (33, 80, 72), (24, 44, 42)),
    "swirl-boss-blind.png": ((104, 62, 128), (126, 36, 48), (30, 24, 36)),
}

ICON_CELL_PIXELS = 4
ICON_PALETTE = {
    ".": (0, 0, 0, 0),
    "k": (30, 43, 45, 255),
    "w": (255, 255, 255, 255),
    "g": (191, 199, 213, 255),
    "r": (254, 95, 85, 255),
    "b": (0, 157, 255, 255),
    "o": (253, 162, 0, 255),
}
ICON = (
    "................................",
    "................................",
    "......kkkkkkkkkkkkkkkkkkkk......",
    ".....kwwwwwwwwwwwwwwwwwwwwk.....",
    "....kwwwwwwwwwwwwwwwwwwwwwwk....",
    "....kwwrrrwwwwwwwwwwwwwwwwwk....",
    "....kwrrwrrwwwwwwwwwwwwwwwwk....",
    "....kwrrwrrwwwwwwwwwwwwwwwwk....",
    "....kwrrrrrwwwwkkwwwwwwwwwwk....",
    "....kwrrwrrwwwkookwwwwwwwwwk....",
    "....kwrrwrrwwwkookwwwwwwwwwk....",
    "....kwwwwwwwwwwkkwwwwwwwwwwk....",
    "....kwwwwwwwwwkrbkwwwwwwwwwk....",
    "....kwwwkkkwwkrrbbkwwkkkwwwk....",
    "....kwwkookwkrrrbbbkwkookwwk....",
    "....kwwkookkkrrrbbbkkkookwwk....",
    "....kwwwkkbbkrrrbbbkrrkkwwwk....",
    "....kwwwwkbbbkrrbbkrrrkwwwwk....",
    "....kwwwwkbbbbkrbkrrrrkwwwwk....",
    "....kwwwwkbbbbbkkrrrrrkwwwwk....",
    "....kwwwwkbbbbbkkrrrrrkwwwwk....",
    "....kwwwwkkkkkkkkkkkkkkwwwwk....",
    "....kwwwwkookookookookkwwwwk....",
    "....kwwwwkkkkkkkkkkkkkkwwwwk....",
    "....kwwwwwwwwwwwwwwwwwwwwwwk....",
    "....kwwwwwwwwwwwwwwwwwwwwwwk....",
    "....kggggggggggggggggggggggk....",
    ".....kggggggggggggggggggggk.....",
    "......kkkkkkkkkkkkkkkkkkkk......",
    "................................",
    "................................",
    "................................",
)


def chunk(tag, payload):
    body = tag + payload
    return struct.pack(">I", len(payload)) + body + struct.pack(">I", zlib.crc32(body))


def write_indexed_png(path, palette, rows, scale):
    """Write rows of palette indexes, each cell drawn as a scale x scale square."""
    raw = b"".join(
        (b"\0" + b"".join(bytes([index]) * scale for index in row)) * scale for row in rows
    )
    height = len(rows) * scale
    width = len(rows[0]) * scale
    path.write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 3, 0, 0, 0))
        + chunk(b"PLTE", b"".join(bytes(colour[:3]) for colour in palette))
        + chunk(b"tRNS", bytes(colour[3] for colour in palette))
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )
    print(f"wrote {path} ({width}x{height}, {path.stat().st_size} bytes)")


def twist(x, y, centre_x, centre_y, radius, turns):
    """Rotate a point around a centre. The effect fades to zero at the radius."""
    offset_x, offset_y = x - centre_x, y - centre_y
    distance = math.hypot(offset_x, offset_y) / radius
    if distance >= 1:
        return x, y
    angle = math.tau * turns * (1 - distance) ** 2
    return (
        centre_x + offset_x * math.cos(angle) - offset_y * math.sin(angle),
        centre_y + offset_x * math.sin(angle) + offset_y * math.cos(angle),
    )


def swirl_height(column, row):
    """Return the paint height from -1 to 1. Whole-number frequencies keep it tileable."""
    x = math.tau * column / SWIRL_CELLS
    y = math.tau * row / SWIRL_CELLS
    for vortex in VORTICES:
        x, y = twist(x, y, *vortex)
    for step in range(1, 5):
        x, y = (
            x + 0.5 / step * math.sin(step * y + 1.7 * step),
            y + 0.45 / step * math.cos(step * x + 0.6 * step),
        )
    return math.sin(2 * x + 3 * y)


def mix(left, right, amount):
    return tuple(round(a + (b - a) * amount) for a, b in zip(left, right))


def swirl_palette(first, second, gap):
    """Shade from `first` through `gap` to `second`."""
    steps = [index / (SWIRL_SHADES - 1) for index in range(SWIRL_SHADES)]
    colours = [mix(first, gap, step) for step in steps] + [mix(gap, second, step) for step in steps]
    return [(*colour, 255) for colour in colours]


def swirl_rows():
    """Return palette indexes: wide flat paint with short shaded edges."""
    rows = []
    for row in range(SWIRL_CELLS):
        cells = []
        for column in range(SWIRL_CELLS):
            height = swirl_height(column, row)
            paint = min(1.0, abs(height) / 0.42)
            shade = round((1 - paint) * (SWIRL_SHADES - 1))
            cells.append(shade if height < 0 else 2 * SWIRL_SHADES - 1 - shade)
        rows.append(cells)
    return rows


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: balatro_theme_art.py <assets-dir>")
    assets = Path(sys.argv[1])
    assets.mkdir(parents=True, exist_ok=True)
    keys = list(ICON_PALETTE)
    write_indexed_png(
        assets / "icon.png",
        list(ICON_PALETTE.values()),
        [[keys.index(cell) for cell in line] for line in ICON],
        ICON_CELL_PIXELS,
    )
    rows = swirl_rows()
    for name, colours in SWIRLS.items():
        write_indexed_png(assets / name, swirl_palette(*colours), rows, SWIRL_CELL_PIXELS)


if __name__ == "__main__":
    main()
