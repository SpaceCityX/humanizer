#!/usr/bin/env python3
"""Generate Android launcher and adaptive icon mipmaps from icon.png."""
import os
import sys
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_ICON = os.path.join(ROOT, "icon.png")
RES_DIR = os.path.join(ROOT, "android", "app", "src", "main", "res")
BG_HEX = "#191E24"
BG_RGBA = (0x19, 0x1E, 0x24, 255)

LEGACY_SIZES = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192,
}

ADAPTIVE_FG_SIZES = {
    "mipmap-mdpi": 108,
    "mipmap-hdpi": 162,
    "mipmap-xhdpi": 216,
    "mipmap-xxhdpi": 324,
    "mipmap-xxxhdpi": 432,
}


def make_round_icon(img: Image.Image, size: int) -> Image.Image:
    resized = img.resize((size, size), Image.Resampling.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0, size - 1, size - 1), fill=255)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(resized, (0, 0), mask)
    return out


def make_adaptive_foreground(img: Image.Image, canvas_size: int) -> Image.Image:
    # Place icon inside the 66% Android adaptive-icon safe zone
    inner = int(round(canvas_size * 0.68))
    resized = img.resize((inner, inner), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", (canvas_size, canvas_size), BG_RGBA)
    offset = (canvas_size - inner) // 2
    canvas.paste(resized, (offset, offset), resized)
    return canvas


def main() -> int:
    if not os.path.isfile(SRC_ICON):
        print(f"Source icon not found: {SRC_ICON}", file=sys.stderr)
        return 1
    if not os.path.isdir(RES_DIR):
        print(f"Android res directory not found: {RES_DIR}", file=sys.stderr)
        return 1

    src = Image.open(SRC_ICON).convert("RGBA")

    for folder, size in LEGACY_SIZES.items():
        out_dir = os.path.join(RES_DIR, folder)
        os.makedirs(out_dir, exist_ok=True)
        src.resize((size, size), Image.Resampling.LANCZOS).save(
            os.path.join(out_dir, "ic_launcher.png")
        )
        make_round_icon(src, size).save(
            os.path.join(out_dir, "ic_launcher_round.png")
        )

    for folder, canvas_size in ADAPTIVE_FG_SIZES.items():
        out_dir = os.path.join(RES_DIR, folder)
        os.makedirs(out_dir, exist_ok=True)
        make_adaptive_foreground(src, canvas_size).save(
            os.path.join(out_dir, "ic_launcher_foreground.png")
        )

    bg_xml_path = os.path.join(RES_DIR, "values", "ic_launcher_background.xml")
    os.makedirs(os.path.dirname(bg_xml_path), exist_ok=True)
    with open(bg_xml_path, "w", encoding="utf-8") as f:
        f.write(
            '<?xml version="1.0" encoding="utf-8"?>\n'
            "<resources>\n"
            f'    <color name="ic_launcher_background">{BG_HEX}</color>\n'
            "</resources>\n"
        )

    print("Generated Android launcher icons from icon.png.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
