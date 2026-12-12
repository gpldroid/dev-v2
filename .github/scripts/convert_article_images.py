#!/usr/bin/env python3
"""Rasterize article cover SVGs to optimized WebP files in the Hugo output."""
from __future__ import annotations

from io import BytesIO
from pathlib import Path
import sys

import cairosvg
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "assets" / "images" / "blog" / "articles"
OUTPUT = ROOT / "public" / "assets" / "images" / "blog" / "articles"

def main() -> int:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    sources = sorted(SOURCE.glob("*.svg"))
    if not sources:
        print(f"No article SVG covers found in {SOURCE}", file=sys.stderr)
        return 1
    converted = 0
    for source in sources:
        png = cairosvg.svg2png(url=str(source), output_width=1200, output_height=675)
        with Image.open(BytesIO(png)) as image:
            image = image.convert("RGB")
            destination = OUTPUT / f"{source.stem}.webp"
            image.save(destination, "WEBP", quality=84, method=6)
        converted += 1
        print(f"{source.name} -> {destination.name}")
    print(f"Converted {converted} article covers to WebP.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
