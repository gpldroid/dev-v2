#!/usr/bin/env python3
"""Rasterize article cover SVGs to optimized WebP files in the Hugo output."""
from __future__ import annotations

from io import BytesIO
from pathlib import Path
import sys

import cairosvg
from PIL import Image
import rcssmin

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "assets" / "images" / "blog" / "articles"
OUTPUT = ROOT / "public" / "assets" / "images" / "blog" / "articles"
PUBLIC = ROOT / "public"

def main() -> int:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    sources = sorted(SOURCE.glob("*.svg"))
    articles = sorted((ROOT / "content" / "blog" / "articles").glob("*.md"))
    if len(sources) != len(articles):
        print(f"Article/image count mismatch: {len(articles)} articles, {len(sources)} SVG covers", file=sys.stderr)
        return 1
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
    # Minify the mounted stylesheet (Hugo does not minify static assets).
    stylesheet = PUBLIC / "assets" / "css" / "style.css"
    if stylesheet.is_file():
        stylesheet.write_text(rcssmin.cssmin(stylesheet.read_text(encoding="utf-8")), encoding="utf-8")

    # Generate a real ICO file so browsers do not fall back to a missing /favicon.ico.
    brand = ROOT / "assets" / "brand" / "larache-logo-source.png"
    if brand.is_file():
        with Image.open(brand) as logo:
            logo.convert("RGBA").save(PUBLIC / "favicon.ico", format="ICO", sizes=[(16, 16), (32, 32), (48, 48)])
    print(f"Converted {converted} article covers to WebP and generated favicon.ico.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
