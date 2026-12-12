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
    return lines[:3]


def add_branding(image: Image.Image, title: str, logo: Image.Image) -> Image.Image:
    image = image.convert("RGBA")
    # A dark lower gradient guarantees title contrast without obscuring the artwork.
    shade = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    shade_draw = ImageDraw.Draw(shade)
    for y in range(420, HEIGHT):
        alpha = int(205 * ((y - 420) / (HEIGHT - 420)))
        shade_draw.line((0, y, WIDTH, y), fill=(5, 8, 13, alpha))
    image = Image.alpha_composite(image, shade)
    draw = ImageDraw.Draw(image)
    font = load_font(38)
    lines = wrap_arabic(title, font, 850, draw)
    line_height = 52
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


def create_fallback_svg(slug: str) -> None:
    """Create a consistent editorial illustration when an article has no source artwork."""
    SOURCE.mkdir(parents=True, exist_ok=True)
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675">
<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#101318"/><stop offset="1" stop-color="#292e36"/></linearGradient>
<radialGradient id="glow"><stop stop-color="#ff5429" stop-opacity=".42"/><stop offset="1" stop-color="#ff5429" stop-opacity="0"/></radialGradient></defs>
<rect width="1200" height="675" fill="url(#bg)"/><circle cx="850" cy="300" r="380" fill="url(#glow)"/>
<g opacity=".12" stroke="#dce2e9"><path d="M0 100h1200M0 200h1200M0 300h1200M0 400h1200M0 500h1200M0 600h1200M150 0v675M300 0v675M450 0v675M600 0v675M750 0v675M900 0v675M1050 0v675"/></g>
<g fill="none" stroke="#ff7043" stroke-width="10" opacity=".9"><rect x="660" y="125" width="360" height="360" rx="42"/><path d="M735 230h210M735 300h150M735 370h185"/></g>
</svg>"""
    (SOURCE / f"{slug}.svg").write_text(svg, encoding="utf-8")


def main() -> int:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    articles = sorted(CONTENT.glob("*.md"))
    if not articles:
        print(f"No Markdown articles found in {CONTENT}", file=sys.stderr)
        return 1
    for article in articles:
        if not (SOURCE / f"{article.stem}.svg").is_file():
            create_fallback_svg(article.stem)
            print(f"Generated fallback artwork: {article.stem}.svg")
    sources = sorted(SOURCE.glob("*.svg"))
    if not sources:
        print(f"No article SVG covers found in {SOURCE}", file=sys.stderr)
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
