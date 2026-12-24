#!/usr/bin/env python3
from __future__ import annotations
import re
import html
import subprocess
from pathlib import Path
import arabic_reshaper
from bidi.algorithm import get_display
from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT, TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image, KeepTogether
from reportlab.platypus.tableofcontents import TableOfContents
from svglib.svglib import svg2rlg

ROOT = Path(__file__).resolve().parents[2]
RESHAPER = arabic_reshaper.ArabicReshaper(configuration={"support_ligatures": False})
FONT_SOURCE = ROOT / "assets/fonts/NotoSansArabic-VF.ttf"
if not FONT_SOURCE.is_file():
    raise FileNotFoundError("Noto Sans Arabic variable font is required to generate Arabic PDFs.")
from fontTools.ttLib import TTFont as FontToolsTTFont
from fontTools.varLib.instancer import instantiateVariableFont
import tempfile

variable_font = FontToolsTTFont(str(FONT_SOURCE))
axis_tags = {axis.axisTag for axis in variable_font["fvar"].axes}
if "wght" not in axis_tags:
    raise ValueError(f"Expected a wght axis in {FONT_SOURCE}; found {sorted(axis_tags)}")
font_dir = Path(tempfile.mkdtemp(prefix="prompt-pdf-fonts-"))
FONT = font_dir / "NotoSansArabic-Regular.ttf"
BOLD = font_dir / "NotoSansArabic-Bold.ttf"
instantiateVariableFont(variable_font, {"wght": 400}, inplace=False).save(str(FONT))
instantiateVariableFont(variable_font, {"wght": 700}, inplace=False).save(str(BOLD))
pdfmetrics.registerFont(TTFont("NotoArabic", str(FONT)))
pdfmetrics.registerFont(TTFont("NotoArabic-Bold", str(BOLD)))
pdfmetrics.registerFontFamily("NotoArabic", normal="NotoArabic", bold="NotoArabic-Bold", italic="NotoArabic", boldItalic="NotoArabic-Bold")

BOOKS = [
    {
        "file": "book-02-ai-practical-guide.md",
        "folder": "book-02-ai-practical-guide",
        "pdf": "book-02-practical-ai-guide.pdf",
        "title": "الدليل العملي للتعامل مع الذكاء الاصطناعي",
        "subtitle": "من الفهم إلى الاستخدام الواعي والفعّال",
        "cover": "book-02-practical-ai-guide.svg",
        "footer": "الدليل العملي للتعامل مع الذكاء الاصطناعي",
    },
    {
        "file": "book-03-prompt-atlas.md",
        "folder": "book-03-prompt-atlas",
        "pdf": "book-03-prompt-atlas.pdf",
        "title": "موسوعة هندسة الأوامر PROMPTS",
        "subtitle": "قوالب عملية وأمثلة قابلة للتخصيص",
        "cover": "book-03-prompt-atlas.svg",
        "footer": "موسوعة هندسة الأوامر PROMPTS",
    },
]

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="ArabicBody", fontName="NotoArabic", fontSize=10, leading=17, alignment=TA_RIGHT, textColor=colors.HexColor("#14283B"), spaceAfter=6, wordWrap="RTL"))
styles.add(ParagraphStyle(name="ArabicH1", fontName="NotoArabic-Bold", fontSize=20, leading=28, alignment=TA_RIGHT, textColor=colors.HexColor("#14283B"), spaceBefore=13, spaceAfter=10, keepWithNext=True))
styles.add(ParagraphStyle(name="ArabicH2", fontName="NotoArabic-Bold", fontSize=14, leading=21, alignment=TA_RIGHT, textColor=colors.HexColor("#155C91"), spaceBefore=11, spaceAfter=6, keepWithNext=True))
styles.add(ParagraphStyle(name="ArabicH3", fontName="NotoArabic-Bold", fontSize=12, leading=18, alignment=TA_RIGHT, textColor=colors.HexColor("#14283B"), spaceBefore=8, spaceAfter=5, keepWithNext=True))
styles.add(ParagraphStyle(name="ArabicSmall", fontName="NotoArabic", fontSize=8, leading=12, alignment=TA_RIGHT, textColor=colors.HexColor("#30465A")))
styles.add(ParagraphStyle(name="ArabicPromptLabel", fontName="NotoArabic-Bold", fontSize=9.5, leading=14, alignment=TA_RIGHT, textColor=colors.HexColor("#155C91")))
styles.add(ParagraphStyle(name="ArabicPromptId", fontName="Courier", fontSize=7.5, leading=12, alignment=TA_LEFT, textColor=colors.HexColor("#155C91")))
styles.add(ParagraphStyle(name="ArabicPromptBody", fontName="NotoArabic", fontSize=9, leading=15, alignment=TA_RIGHT, textColor=colors.HexColor("#14283B")))
styles.add(ParagraphStyle(name="ArabicCover", fontName="NotoArabic-Bold", fontSize=24, leading=35, alignment=TA_CENTER, textColor=colors.HexColor("#14283B")))
styles.add(ParagraphStyle(name="ArabicCoverSub", fontName="NotoArabic", fontSize=12, leading=20, alignment=TA_CENTER, textColor=colors.HexColor("#456174")))
styles.add(ParagraphStyle(name="ArabicTOCTitle", fontName="NotoArabic-Bold", fontSize=19, leading=27, alignment=TA_RIGHT, textColor=colors.HexColor("#14283B"), spaceAfter=12))
styles.add(ParagraphStyle(name="ArabicTOC0", fontName="NotoArabic-Bold", fontSize=9.5, leading=13, alignment=TA_RIGHT, rightIndent=28, leftIndent=0, firstLineIndent=0, spaceBefore=2))
styles.add(ParagraphStyle(name="ArabicTOC1", fontName="NotoArabic", fontSize=8, leading=11, alignment=TA_RIGHT, rightIndent=18, leftIndent=0, firstLineIndent=0))

def shape_text(s: str) -> str:
    escaped = html.escape(s, quote=False)
    return get_display(RESHAPER.reshape(escaped))

def rtl(s: str) -> str:
    return shape_text(s)

def inline(s: str) -> str:
    token_re = re.compile(r"\[[^\]]+\]\(https?://[^)]+\)|\*\*.*?\*\*|\*.*?\*|`.*?`")
    rendered = []
    cursor = 0
    for match in token_re.finditer(s):
        rendered.append(shape_text(s[cursor:match.start()]))
        part = match.group(0)
        if part.startswith("[") and "](" in part and part.endswith(")"):
            label, url = part[1:].split("](", 1)
            url = url[:-1]
            rendered.append('<link href="' + html.escape(url, quote=True) + '" color="#155C91">' + shape_text(label) + "</link>")
        elif part.startswith("**") and part.endswith("**"):
            rendered.append("<b>" + shape_text(part[2:-2]) + "</b>")
        elif part.startswith("*") and part.endswith("*"):
            rendered.append("<i>" + shape_text(part[1:-1]) + "</i>")
        elif part.startswith("`") and part.endswith("`"):
            rendered.append("<font name='Courier' size='8'>" + html.escape(part[1:-1]) + "</font>")
        cursor = match.end()
    rendered.append(shape_text(s[cursor:]))
    return "".join(rendered)

def footer(canvas, doc, title):
    if doc.page > 1:
        canvas.saveState()
        canvas.setStrokeColor(colors.HexColor("#DCE5EC"))
        canvas.line(18*mm, 14*mm, A4[0]-18*mm, 14*mm)
        canvas.setFont("NotoArabic", 8)
        canvas.setFillColor(colors.HexColor("#607487"))
        canvas.drawRightString(A4[0]-18*mm, 9*mm, get_display(arabic_reshaper.reshape(title)))
        canvas.drawString(18*mm, 9*mm, str(doc.page-1))
        canvas.restoreState()

def add_table(lines, story):
    rows = []
    for line in lines:
        if re.match(r'^\s*\|?\s*:?-{3,}', line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        rows.append([Paragraph(inline(c), styles["ArabicSmall"]) for c in cells])
    if not rows:
        return
    cols = max(len(r) for r in rows)
    rows = [r + [Paragraph("", styles["ArabicSmall"])]*(cols-len(r)) for r in rows]
    rows = [list(reversed(r)) for r in rows]
    width = (A4[0]-36*mm)/cols
    table = Table(rows, colWidths=[width]*cols, repeatRows=1, hAlign="RIGHT")
    table.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#EAF2F8")),
        ("GRID",(0,0),(-1,-1),0.35,colors.HexColor("#D5E0E8")),
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ("ALIGN",(0,0),(-1,-1),"RIGHT"),
        ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
        ("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6),
    ]))
    story.extend([table, Spacer(1, 7)])

def add_markdown(path: Path, story):
    lines = path.read_text(encoding="utf-8").splitlines()
    in_front = False
    clean = []
    for line in lines:
        if line.strip() == "---":
            in_front = not in_front
            continue
        if in_front:
            continue
        if re.match(r'^(title|description|date|draft|weight):', line):
            continue
        clean.append(line)
    i = 0
    para = []
    code = False
    code_lines = []
    def flush():
        nonlocal para
        if para:
            text = " ".join(x.strip() for x in para).strip()
            if text:
                prompt = re.match(r"^\*\*((?:CIN|PHO|ARC)-[A-Z0-9-]+)\s+—\s+(.+?):\*\*\s*(.*)$", text)
                if prompt:
                    identifier = Paragraph(html.escape(prompt.group(1)), styles["ArabicPromptId"])
                    label = Paragraph(shape_text(prompt.group(2)), styles["ArabicPromptLabel"])
                    body = Paragraph(inline(prompt.group(3)), styles["ArabicPromptBody"])
                    card = Table(
                        [[identifier, label], [body, ""]],
                        colWidths=[52*mm, A4[0]-88*mm],
                        hAlign="RIGHT",
                    )
                    card.setStyle(TableStyle([
                        ("SPAN",(0,1),(-1,1)),
                        ("BACKGROUND",(0,0),(-1,-1),colors.HexColor("#F4F8FB")),
                        ("BOX",(0,0),(-1,-1),0.5,colors.HexColor("#D5E0E8")),
                        ("LINEBEFORE",(0,0),(0,-1),2.2,colors.HexColor("#4B87A5")),
                        ("ALIGN",(0,0),(0,0),"LEFT"),("ALIGN",(1,0),(1,0),"RIGHT"),
                        ("LEFTPADDING",(0,0),(-1,-1),8),("RIGHTPADDING",(0,0),(-1,-1),8),
                        ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),
                    ]))
                    story.extend([KeepTogether([card, Spacer(1, 3)])])
                else:
                    story.append(Paragraph(inline(text), styles["ArabicBody"]))
            para = []
    while i < len(clean):
        raw = clean[i]
        line = raw.strip()
        if line.startswith("```"):
            flush()
            if code:
                text = "\n".join(code_lines)
                story.append(Paragraph(rtl(text).replace("\n","<br/>"), ParagraphStyle("CodeArabic", parent=styles["ArabicBody"], fontName="NotoArabic", backColor=colors.HexColor("#F0F4F8"), borderPadding=7, fontSize=8.5, leading=14)))
                code_lines = []
                code = False
            else:
                code = True
            i += 1
            continue
        if code:
            code_lines.append(raw)
            i += 1
            continue
        if not line:
            flush()
            i += 1
            continue
        if line.startswith("|"):
            flush()
            rows = []
            while i < len(clean) and clean[i].strip().startswith("|"):
                rows.append(clean[i].strip())
                i += 1
            add_table(rows, story)
            continue
        if line.startswith("# "):
            flush(); story.append(Paragraph(inline(line[2:]), styles["ArabicH1"])); i += 1; continue
        if line.startswith("## "):
            flush()
            heading = line[3:]
            story.append(Paragraph(inline(heading), styles["ArabicH2"])); i += 1; continue
        if line.startswith("### "):
            flush(); story.append(Paragraph(inline(line[4:]), styles["ArabicH3"])); i += 1; continue
        if line.startswith("!["):
            flush()
            m = re.match(r'!\[[^\]]*\]\(([^)]+)\)', line)
            if m:
                img_path = ROOT / "static" / m.group(1).lstrip("/")
                if img_path.is_file() and img_path.suffix.lower() in (".png",".jpg",".jpeg"):
                    story.append(Image(str(img_path), width=150*mm, height=65*mm, kind="proportional"))
                elif img_path.is_file() and img_path.suffix.lower() == ".svg":
                    drawing = svg2rlg(str(img_path))
                    if drawing:
                        scale = min(150*mm/drawing.width, 85*mm/drawing.height, 1)
                        drawing.width *= scale; drawing.height *= scale; drawing.scale(scale,scale)
                        story.append(drawing)
            i += 1
            continue
        if line.startswith(">"):
            flush(); story.append(Paragraph(inline(line.lstrip("> ")), ParagraphStyle("QuoteArabic", parent=styles["ArabicBody"], backColor=colors.HexColor("#F0F5F9"), borderPadding=7))); i += 1; continue
        if re.match(r'^[-*] ', line) or re.match(r'^\d+\. ', line):
            flush()
            item = re.sub(r'^([-*]|\d+\.)\s*', "", line)
            story.append(Paragraph("• " + inline(item), styles["ArabicBody"]))
            i += 1
            continue
        para.append(line)
        i += 1
    flush()

def chapter_title(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    match = re.search("^title:\\s*(.+)$", text, re.MULTILINE)
    if match:
        return match.group(1).strip().strip('"').strip("'")
    return path.stem.replace("chapter-", "الفصل ")

class PromptDocTemplate(SimpleDocTemplate):
    def afterFlowable(self, flowable):
        if not isinstance(flowable, Paragraph):
            return
        style = flowable.style.name
        if style not in ("ArabicH1", "ArabicH2"):
            return
        title = flowable.getPlainText()
        level = 0
        if style == "ArabicH2":
            searchable = re.sub(r"[\u200e\u200f\u202a-\u202e\u2066-\u2069]", "", title)
            if not re.search(r"\d+\.\d+", searchable):
                return
            level = 1
        key = "prompt-heading-" + str(self.page) + "-" + str(self.seq.nextf("toc"))
        self.canv.bookmarkPage(key)
        self.canv.addOutlineEntry(title, key, level=level, closed=(level > 0))
        self.notify("TOCEntry", (level, title, self.page, key))

def main():
    for item in BOOKS:
        book_path = ROOT / "content/books" / item["file"]
        chapter_dir = ROOT / "content/book-chapters" / item["folder"]
        chapters = sorted(chapter_dir.glob("chapter-*.md"))
        if not book_path.is_file() or len(chapters) != 7:
            raise FileNotFoundError(f"Expected book overview and exactly seven indexed chapters for {item['title']}; found {len(chapters)}")
        out = ROOT / "static/books/pdf" / item["pdf"]
        out.parent.mkdir(parents=True, exist_ok=True)
        story = [Spacer(1, 6*mm)]
        cover = ROOT / "static/books/covers" / item["cover"]
        if not cover.is_file():
            raise FileNotFoundError(f"Missing cover artwork: {cover}")
        drawing = svg2rlg(str(cover))
        if not drawing:
            raise ValueError(f"Could not parse cover artwork: {cover}")
        scale = min(105*mm/drawing.width, 140*mm/drawing.height)
        drawing.width *= scale
        drawing.height *= scale
        drawing.scale(scale, scale)
        drawing.hAlign = "CENTER"
        story.extend([
            drawing,
            Spacer(1, 4*mm),
            Paragraph(rtl(item["title"]), styles["ArabicCover"]),
            Spacer(1, 2*mm),
            Paragraph(rtl(item["subtitle"]), styles["ArabicCoverSub"]),
            PageBreak(),
        ])
        story.append(Paragraph(rtl("فهرس المحتويات"), styles["ArabicTOCTitle"]))
        toc = TableOfContents()
        toc.levelStyles = [styles["ArabicTOC0"]]
        toc.dotsMinLevel = 0
        story.extend([toc, PageBreak()])
        for idx, chapter in enumerate(chapters):
            if idx:
                story.append(PageBreak())
            add_markdown(chapter, story)
        doc = PromptDocTemplate(
            str(out), pagesize=A4, rightMargin=18*mm, leftMargin=18*mm,
            topMargin=18*mm, bottomMargin=20*mm, title=item["title"],
            author="Larache Web Dev"
        )
        doc.multiBuild(
            story,
            onFirstPage=lambda c, d: None,
            onLaterPages=lambda c, d, t=item["footer"]: footer(c, d, t)
        )
        metadata = book_path.read_text(encoding="utf-8")
        metadata = re.sub(r"(?m)^pdf_pending:.*$", "pdf_pending: false", metadata)
        metadata = re.sub(r"(?m)^pdf_file:.*$", 'pdf_file: "/books/pdf/' + item["pdf"] + '"', metadata)
        metadata = re.sub(r"(?m)^allow_download:.*$", "allow_download: true", metadata)
        metadata = re.sub(r"(?m)^allow_embed:.*$", "allow_embed: true", metadata)
        pdf_info = subprocess.run(["pdfinfo", str(out)], check=True, capture_output=True, text=True).stdout
        page_match = re.search(r"(?m)^Pages:\s+(\d+)", pdf_info)
        if not page_match:
            raise RuntimeError(f"Could not determine page count for {out}")
        page_line = "pages: " + page_match.group(1)
        if re.search(r"(?m)^pages:.*$", metadata):
            metadata = re.sub(r"(?m)^pages:.*$", page_line, metadata)
        else:
            metadata = re.sub(r"(?m)^(pdf_file:.*)$", lambda match: match.group(1) + "\n" + page_line, metadata)
        book_path.write_text(metadata, encoding="utf-8")
        print(f"Generated {out} ({out.stat().st_size} bytes, {page_match.group(1)} pages)")

if __name__ == "__main__":
    main()
