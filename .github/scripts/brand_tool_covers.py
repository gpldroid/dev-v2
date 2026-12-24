#!/usr/bin/env python3
"""Brand every tool-card and social-preview SVG with the official Larache logo.

Runs before Hugo. Existing artwork is preserved; missing covers for newly
registered tools are generated as lightweight SVG illustrations.
"""
from __future__ import annotations

import copy
import hashlib
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
TOOLS_DIR = ROOT / "content" / "tools"
COVERS_DIR = ROOT / "static" / "images" / "tools"
SOCIAL_DIR = ROOT / "static" / "images" / "tool-social"
LOGO_FILE = ROOT / "assets" / "brand" / "larache-logo.svg"
LOGO_PNG = ROOT / "assets" / "brand" / "larache-logo-source.png"
NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)

LABELS = {
    "javascript-formatter": "JS",
    "typescript-formatter": "TS",
    "markdown-formatter": "MD",
    "yaml-formatter": "YAML",
}
PALETTE = [
    ("#0b1424", "#2563a6", "#78b8ff"),
    ("#101b18", "#237a60", "#7be2b3"),
    ("#21152a", "#7042a0", "#c69aff"),
    ("#251b12", "#9b5d24", "#ffc36d"),
]


def tag(name: str) -> str:
    return f"{{{NS}}}{name}"


def add_logo(root: ET.Element, logo_root: ET.Element) -> bool:
    if root.find(".//*[@id='larache-brand-mark']") is not None:
        return False
    mark = ET.SubElement(root, tag("svg"), {
        "id": "larache-brand-mark",
        "x": "1060", "y": "490", "width": "100", "height": "100",
        "viewBox": "0 0 640 640", "role": "img",
        "aria-label": "Larache Web Dev",
    })
    for child in list(logo_root):
        mark.append(copy.deepcopy(child))
    return True


def create_cover(path: Path, tool_id: str) -> None:
    digest = hashlib.sha256(tool_id.encode("utf-8")).digest()
    bg, secondary, accent = PALETTE[digest[0] % len(PALETTE)]
    label = LABELS.get(tool_id, "CODE")
    root = ET.Element(tag("svg"), {
        "width": "1200", "height": "630", "viewBox": "0 0 1200 630",
        "role": "img", "aria-label": f"{label} code formatter illustration",
    })
    defs = ET.SubElement(root, tag("defs"))
    gradient = ET.SubElement(defs, tag("linearGradient"), {"id": "tool-bg", "x1": "0", "y1": "0", "x2": "1", "y2": "1"})
    ET.SubElement(gradient, tag("stop"), {"offset": "0", "stop-color": bg})
    ET.SubElement(gradient, tag("stop"), {"offset": "1", "stop-color": secondary})
    ET.SubElement(root, tag("rect"), {"width": "1200", "height": "630", "fill": "url(#tool-bg)"})
    ET.SubElement(root, tag("rect"), {"x": "38", "y": "38", "width": "1124", "height": "554", "rx": "38", "fill": "none", "stroke": accent, "stroke-opacity": ".38", "stroke-width": "2"})
    ET.SubElement(root, tag("circle"), {"cx": "600", "cy": "315", "r": "220", "fill": accent, "fill-opacity": ".08"})
    panel = ET.SubElement(root, tag("g"), {"fill": "none", "stroke": accent, "stroke-width": "12", "stroke-linecap": "round", "stroke-linejoin": "round"})
    ET.SubElement(panel, tag("rect"), {"x": "355", "y": "165", "width": "490", "height": "300", "rx": "24", "stroke-opacity": ".85"})
    ET.SubElement(panel, tag("path"), {"d": "M355 220h490", "stroke-opacity": ".5"})
    for y, width in ((280, 250), (335, 340), (390, 190)):
        ET.SubElement(panel, tag("path"), {"d": f"M420 {y}h{width}", "stroke-opacity": ".8"})
    text = ET.SubElement(root, tag("text"), {"x": "600", "y": "355", "text-anchor": "middle", "font-family": "Arial, sans-serif", "font-size": "70", "font-weight": "800", "fill": "#f7fbff"})
    text.text = label
    path.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)


def create_social_cover(tool_id: str) -> None:
    """Render a 1200x630 WebP share image with the official raster logo."""
    digest = hashlib.sha256(tool_id.encode("utf-8")).digest()
    bg, secondary, accent = PALETTE[digest[0] % len(PALETTE)]
    rgb_a = tuple(int(bg[i:i + 2], 16) for i in (1, 3, 5))
    rgb_b = tuple(int(secondary[i:i + 2], 16) for i in (1, 3, 5))
    rgb_accent = tuple(int(accent[i:i + 2], 16) for i in (1, 3, 5))
    width, height = 1200, 630
    image = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(image)
    for y in range(height):
        ratio = y / max(1, height - 1)
        color = tuple(round(rgb_a[i] * (1 - ratio) + rgb_b[i] * ratio) for i in range(3))
        draw.line((0, y, width, y), fill=color)
    draw.rounded_rectangle((38, 38, 1162, 592), radius=38, outline=rgb_accent, width=3)
    draw.ellipse((330, 85, 870, 625), outline=rgb_accent, width=3)
    draw.rounded_rectangle((390, 165, 810, 465), radius=28, outline=(242, 246, 252), width=12)
    draw.line((390, 235, 810, 235), fill=rgb_accent, width=10)
    for y, x2 in ((300, 690), (355, 750), (410, 630)):
        draw.line((470, y, x2, y), fill=rgb_accent, width=12)
    if not LOGO_PNG.is_file():
        raise SystemExit(f"Official raster logo is missing: {LOGO_PNG}")
    logo = Image.open(LOGO_PNG).convert("RGBA")
    logo.thumbnail((112, 112), Image.Resampling.LANCZOS)
    canvas = image.convert("RGBA")
    canvas.alpha_composite(logo, (width - 48 - logo.width, height - 48 - logo.height))
    output = SOCIAL_DIR / f"{tool_id}.webp"
    SOCIAL_DIR.mkdir(parents=True, exist_ok=True)
    canvas.convert("RGB").save(output, "WEBP", quality=88, method=6)
    with Image.open(output) as check:
        if check.size != (width, height) or check.format != "WEBP":
            raise RuntimeError(f"Invalid social cover: {output} ({check.size}, {check.format})")


def main() -> None:
    if not TOOLS_DIR.is_dir() or not LOGO_FILE.is_file() or not LOGO_PNG.is_file():
        raise SystemExit("Tool content or official vector/raster brand logo is missing.")
    logo_root = ET.parse(LOGO_FILE).getroot()
    COVERS_DIR.mkdir(parents=True, exist_ok=True)
    created = branded = social = 0
    for page in sorted(TOOLS_DIR.glob("*.md")):
        raw = page.read_text(encoding="utf-8")
        match = re.search(r"(?m)^tool:\s*[\"']?([a-z0-9-]+)", raw)
        if not match:
            continue
        tool_id = match.group(1)
        cover = COVERS_DIR / f"{tool_id}.svg"
        if not cover.exists():
            create_cover(cover, tool_id)
            created += 1
        try:
            tree = ET.parse(cover)
        except ET.ParseError as exc:
            raise SystemExit(f"Invalid tool cover SVG {cover}: {exc}") from exc
        if add_logo(tree.getroot(), logo_root):
            tree.write(cover, encoding="utf-8", xml_declaration=True)
            branded += 1
        create_social_cover(tool_id)
        social += 1
    print(f"Tool covers ready: {created} SVG created, {branded} SVG branded, {social} 1200x630 WebP social images rendered with Larache logo.")


if __name__ == "__main__":
    main()
