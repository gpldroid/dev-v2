#!/usr/bin/env python3
"""Build consistent 1200x675 WebP covers for every Hugo blog article."""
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
ARTICLES = ROOT / "content" / "blog" / "articles"
OUTPUT = ROOT / "public" / "assets" / "images" / "blog" / "articles"
PUBLIC = ROOT / "public"
BRAND_SVG = ROOT / "assets" / "brand" / "larache-logo.svg"
BRAND_PNG = ROOT / "assets" / "brand" / "larache-logo-source.png"
WIDTH, HEIGHT = 1200, 675


def article_title(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    match = re.search(r"(?m)^title:\s*(?:\"([^\"]+)\"|'([^']+)'|(.+))\s*$", text)
    if not match:
        return path.stem.replace("-", " ")
    return next((part.strip() for part in match.groups() if part), path.stem)


def font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).is_file():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def fallback_artwork(title: str) -> Image.Image:
    image = Image.new("RGB", (WIDTH, HEIGHT), (13, 16, 22))
    draw = ImageDraw.Draw(image, "RGBA")
    # Lightweight abstract artwork; avoid per-pixel Python loops during CI builds.
    for y in range(0, HEIGHT, 3):
        shade = int(18 * (1 - abs(y - 260) / 675))
        draw.rectangle((0, y, WIDTH, y + 3), fill=(13 + shade, 16 + shade // 2, 22 + shade // 3, 255))
    draw.ellipse((570, -70, 1240, 600), fill=(255, 84, 41, 24))
    for x in range(0, WIDTH, 100):
        draw.line((x, 0, x, HEIGHT), fill=(220, 230, 240, 18), width=1)
    for y in range(0, HEIGHT, 100):
        draw.line((0, y, WIDTH, y), fill=(220, 230, 240, 18), width=1)
    draw.rounded_rectangle((760, 145, 1080, 500), radius=34, outline=(255, 103, 58, 150), width=5)
    draw.rounded_rectangle((690, 235, 1000, 555), radius=26, fill=(31, 37, 47, 210), outline=(255, 120, 72, 170), width=4)
    draw.line((760, 410, 840, 470, 950, 350), fill=(235, 240, 246, 210), width=14)
    return image


def wrap_text(draw: ImageDraw.ImageDraw, text: str, face: ImageFont.ImageFont, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        try:
            width = draw.textbbox((0, 0), candidate, font=face, direction="rtl")[2]
        except (TypeError, ValueError):
            width = draw.textbbox((0, 0), candidate, font=face)[2]
        if current and width > max_width:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return lines[:2]


def add_brand_and_title(image: Image.Image, title: str, logo: Image.Image) -> Image.Image:
    image = image.convert("RGBA")
    overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    # A restrained title panel guarantees readable contrast over every source illustration.
    draw.rounded_rectangle((42, 38, 1158, 205), radius=24, fill=(5, 8, 13, 205), outline=(255, 255, 255, 35), width=2)
    draw.rectangle((42, 70, 50, 174), fill=(255, 101, 54, 255))
    face = font(47)
    lines = wrap_text(draw, title, face, 1030)
    y = 74 if len(lines) == 1 else 60
    for line in lines:
        try:
            draw.text((1115, y), line, font=face, fill=(255, 255, 255, 255), anchor="ra", direction="rtl", stroke_width=1, stroke_fill=(0, 0, 0, 170))
        except (TypeError, ValueError):
            draw.text((1115, y), line, font=face, fill=(255, 255, 255, 255), anchor="ra")
        y += 59
    image = Image.alpha_composite(image, overlay)

    # Bottom-right brand lockup, with a dark translucent safety pad and no distortion.
    logo = logo.convert("RGBA")
    logo.thumbnail((104, 104), Image.Resampling.LANCZOS)
    pad = Image.new("RGBA", (126, 126), (7, 10, 15, 220))
    pad_draw = ImageDraw.Draw(pad)
    pad_draw.ellipse((1, 1, 125, 125), fill=(7, 10, 15, 225), outline=(255, 255, 255, 110), width=2)
    pad.alpha_composite(logo, ((126 - logo.width) // 2, (126 - logo.height) // 2))
    image.alpha_composite(pad, (1032, 507))
    return image.convert("RGB")


def main() -> int:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    articles = sorted(ARTICLES.glob("*.md"))
    if not articles:
        print(f"No Markdown articles found in {ARTICLES}", file=sys.stderr)
        return 1
    if BRAND_SVG.is_file():
        logo_bytes = cairosvg.svg2png(url=str(BRAND_SVG), output_width=256, output_height=256)
        logo = Image.open(BytesIO(logo_bytes)).convert("RGBA")
    elif BRAND_PNG.is_file():
        logo = Image.open(BRAND_PNG).convert("RGBA")
    else:
        raise FileNotFoundError("Expected assets/brand/larache-logo.svg or larache-logo-source.png")

    converted = 0
    missing_sources: list[str] = []
    for article in articles:
        title = article_title(article)
        source = SOURCE / f"{article.stem}.svg"
        if source.is_file():
            svg_png = cairosvg.svg2png(url=str(source), output_width=WIDTH, output_height=HEIGHT)
            with Image.open(BytesIO(svg_png)) as opened:
                base = opened.convert("RGB")
        else:
            missing_sources.append(article.stem)
            base = fallback_artwork(title)
        result = add_brand_and_title(base, title, logo)
        destination = OUTPUT / f"{article.stem}.webp"
        result.save(destination, "WEBP", quality=86, method=6)
        if result.size != (WIDTH, HEIGHT):
            raise RuntimeError(f"Unexpected dimensions for {destination}: {result.size}")
        converted += 1
        print(f"{article.stem}.webp — {WIDTH}x{HEIGHT}")

    stylesheet = PUBLIC / "assets" / "css" / "style.css"
    if stylesheet.is_file():
        stylesheet.write_text(rcssmin.cssmin(stylesheet.read_text(encoding="utf-8")), encoding="utf-8")
    if BRAND_PNG.is_file():
        with Image.open(BRAND_PNG) as brand:
            brand.convert("RGBA").save(PUBLIC / "favicon.ico", format="ICO", sizes=[(16, 16), (32, 32), (48, 48)])
    print(f"Generated {converted} article covers. Source illustrations missing: {len(missing_sources)}")
    for slug in missing_sources:
        print(f"  Generated neutral branded fallback: {slug}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
