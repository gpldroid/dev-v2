#!/usr/bin/env python3
"""Build branded, 1200x675 WebP article covers from Hugo SVG artwork."""
from __future__ import annotations

from io import BytesIO
from pathlib import Path
import re
import sys

import cairosvg
from PIL import Image, ImageDraw, ImageFont
import rcssmin

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "assets" / "images" / "blog" / "articles"
CONTENT = ROOT / "content" / "blog" / "articles"
LOGO = ROOT / "assets" / "brand" / "larache-logo.svg"
OUTPUT = ROOT / "public" / "assets" / "images" / "blog" / "articles"
PUBLIC = ROOT / "public"
WIDTH, HEIGHT = 1200, 675


def article_title(slug: str) -> str:
    article = CONTENT / f"{slug}.md"
    if not article.is_file():
        raise FileNotFoundError(f"Missing Markdown article for cover: {article}")
    text = article.read_text(encoding="utf-8")
    match = re.search(r"(?m)^title:\s*(?:\"([^\"]+)\"|'([^']+)'|(.+))\s*$", text)
    if not match:
        raise ValueError(f"Missing title in front matter: {article}")
    return next(value for value in match.groups() if value).strip()


def load_font(size: int) -> ImageFont.FreeTypeFont:
    candidates = (
        "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    )
    for candidate in candidates:
        if Path(candidate).is_file():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def wrap_arabic(text: str, font: ImageFont.FreeTypeFont, max_width: int, draw: ImageDraw.ImageDraw) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        bounds = draw.textbbox((0, 0), candidate, font=font, direction="rtl", language="ar")
        if current and bounds[2] - bounds[0] > max_width:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return lines[:2]


def add_branding(image: Image.Image, title: str, logo: Image.Image) -> Image.Image:
    image = image.convert("RGBA")
    # A dark lower gradient guarantees title contrast without obscuring the artwork.
    shade = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    pixels = shade.load()
    for y in range(420, HEIGHT):
        alpha = int(205 * ((y - 420) / (HEIGHT - 420)))
        for x in range(WIDTH):
            pixels[x, y] = (5, 8, 13, alpha)
    image = Image.alpha_composite(image, shade)
    draw = ImageDraw.Draw(image)
    font = load_font(43)
    lines = wrap_arabic(title, font, 850, draw)
    line_height = 62
    block_height = len(lines) * line_height
    y = 545 - block_height // 2
    for line in lines:
        draw.text((930, y), line, font=font, fill=(255, 255, 255, 255),
                  anchor="ra", direction="rtl", language="ar",
                  stroke_width=1, stroke_fill=(0, 0, 0, 180))
        y += line_height

    # Keep the original circular brand mark clear of the title and away from edges.
    mark = logo.copy().convert("RGBA")
    mark.thumbnail((132, 132), Image.Resampling.LANCZOS)
    x, y = WIDTH - mark.width - 42, HEIGHT - mark.height - 34
    image.alpha_composite(mark, (x, y))
    return image.convert("RGB")


def main() -> int:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    sources = sorted(SOURCE.glob("*.svg"))
    articles = sorted(CONTENT.glob("*.md"))
    if not sources:
        print(f"No article SVG covers found in {SOURCE}", file=sys.stderr)
        return 1
    source_slugs = {item.stem for item in sources}
    article_slugs = {item.stem for item in articles}
    missing = sorted(article_slugs - source_slugs)
    if missing:
        print("Articles missing SVG cover artwork: " + ", ".join(missing), file=sys.stderr)
        return 1

    logo_png = cairosvg.svg2png(url=str(LOGO), output_width=320, output_height=320)
    with Image.open(BytesIO(logo_png)) as raw_logo:
        logo = raw_logo.convert("RGBA")

    for source in sources:
        title = article_title(source.stem)
        rendered = cairosvg.svg2png(url=str(source), output_width=WIDTH, output_height=HEIGHT)
        with Image.open(BytesIO(rendered)) as raw:
            cover = raw.convert("RGBA")
            if cover.size != (WIDTH, HEIGHT):
                cover = cover.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
            cover = add_branding(cover, title, logo)
            destination = OUTPUT / f"{source.stem}.webp"
            cover.save(destination, "WEBP", quality=86, method=6)
            with Image.open(destination) as check:
                if check.size != (WIDTH, HEIGHT):
                    raise RuntimeError(f"Unexpected output dimensions: {destination}: {check.size}")
        print(f"{source.name} -> {destination.name} ({WIDTH}x{HEIGHT})")

    stylesheet = PUBLIC / "assets" / "css" / "style.css"
    if stylesheet.is_file():
        stylesheet.write_text(rcssmin.cssmin(stylesheet.read_text(encoding="utf-8")), encoding="utf-8")

    brand = ROOT / "assets" / "brand" / "larache-logo-source.png"
    if brand.is_file():
        with Image.open(brand) as favicon:
            favicon.convert("RGBA").save(PUBLIC / "favicon.ico", format="ICO",
                                         sizes=[(16, 16), (32, 32), (48, 48)])
    print(f"Successfully generated {len(sources)} branded WebP article covers.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
