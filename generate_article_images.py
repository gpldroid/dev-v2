#!/usr/bin/env python3
"""Generate topic-aware 1200x675 WebP covers for Hugo articles."""
from __future__ import annotations
import hashlib, json, re
import arabic_reshaper
from bidi.algorithm import get_display
from pathlib import Path
import yaml
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT=Path(__file__).resolve().parent
ARTICLES=ROOT/"content/blog/articles"
OUTPUT=ROOT/"static/images/posts"
LOGO=ROOT/"assets/brand/larache-logo-source.png"
ARABIC_FONT=ROOT/"assets/fonts/NotoSansArabic-VF.ttf"
W,H=1200,675
PALETTES=[((12,22,34),(34,95,112),(62,210,190)),((24,18,42),(87,52,126),(190,145,255)),((12,28,25),(30,104,82),(105,224,160)),((35,22,14),(125,73,30),(255,190,90)),((16,24,43),(45,75,132),(125,174,255))]
def font(size,bold=False):
    if not ARABIC_FONT.is_file():
        raise FileNotFoundError(f"Required bundled Arabic font is missing: {ARABIC_FONT}")
    loaded=ImageFont.truetype(str(ARABIC_FONT),size,layout_engine=ImageFont.Layout.RAQM)
    # Noto Sans Arabic is a variable font with wdth and wght axes.
    if not hasattr(loaded,"set_variation_by_axes"):
        raise RuntimeError("Pillow/FreeType variable-font support is required for Noto Sans Arabic.")
    loaded.set_variation_by_axes([100,700 if bold else 400])
    return loaded

def shape_arabic(text):
    """Shape Arabic joining and apply the Unicode bidirectional algorithm."""
    return get_display(arabic_reshaper.reshape(str(text)))

def draw_rtl(draw, xy, text, *, font, fill, anchor="ra", **kwargs):
    # Draw the already-shaped visual-order string; do not apply RAQM RTL twice.
    visual_text=shape_arabic(text)
    draw.text(xy,visual_text,font=font,fill=fill,anchor=anchor,**kwargs)
    return visual_text

