#!/usr/bin/env python3
"""Structural and text checks for the three Arabic specialist PROMPTS PDFs."""
from pathlib import Path
import re
import subprocess
import unicodedata

ROOT = Path(__file__).resolve().parents[2]
FILES = {
    "cinema-prompts.pdf": ("موسوعة أوامر السينما", 10),
    "photography-prompts.pdf": ("موسوعة أوامر التصوير", 10),
    "design-architecture-prompts.pdf": ("موسوعة أوامر التصميم", 10),
}

def run(args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout

def main():
    pdf_dir = ROOT / "static/books/pdf"
    for name, (expected, min_pages) in FILES.items():
        path = pdf_dir / name
        if not path.is_file() or path.stat().st_size < 12000:
            raise SystemExit(f"Missing or unexpectedly small PDF: {path}")
        info = run(["pdfinfo", str(path)])
        match = re.search(r"(?m)^Pages:\s+(\d+)", info)
        if not match or int(match.group(1)) < min_pages:
            raise SystemExit(f"Insufficient page count for {name}: {match.group(1) if match else 'unknown'}")
        if "A4" not in info:
            raise SystemExit(f"Unexpected page size for {name}")
        text = run(["pdftotext", "-layout", str(path), "-"])
        if not re.search(r"[\u0600-\u06FF]", text):
            raise SystemExit(f"No Arabic text extracted from {name}")
        if expected not in text:
            raise SystemExit(f"Missing title text in {name}")
        for marker in ("الفصل الأول", "الفصل الثاني", "الفصل الثالث", "الفصل الرابع", "الفصل الخامس"):
            if marker not in text:
                raise SystemExit(f"Missing chapter marker {marker} in {name}")
        if "قائمة تحقق" not in text and "قائمة اعتماد" not in text:
            raise SystemExit(f"Missing quality checklist in {name}")
        print(f"PASS {name}: {match.group(1)} pages, {path.stat().st_size} bytes, Arabic text and five chapters found")
        pages = int(match.group(1))
        for label, page in (("cover", 1), ("contents", 2), ("last", pages)):
            subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-scale-to", "1200", "-png", "-singlefile", str(path), str(pdf_dir / f"{path.stem}-{label}")], check=True, capture_output=True)

if __name__ == "__main__":
    main()
