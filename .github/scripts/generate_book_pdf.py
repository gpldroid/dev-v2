#!/usr/bin/env python3
from __future__ import annotations
import re, html
from pathlib import Path
from xml.sax.saxutils import escape
import arabic_reshaper
from bidi.algorithm import get_display
from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT, TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
    PageBreak, Table, TableStyle, Image, KeepTogether, Flowable, NextPageTemplate)
from reportlab.platypus.tableofcontents import TableOfContents
from svglib.svglib import svg2rlg

ROOT=Path(__file__).resolve().parents[2]
BOOK=ROOT/"content/books/book-01-seo-geo-foundations.md"
CHAPTERS=ROOT/"content/book-chapters/book-01-seo-geo-foundations"
OUT=ROOT/"static/books/pdf/book-01-seo-geo-2027.pdf"
FONT=ROOT/"static/vendor/fonts/tajawal/Tajawal-Regular.ttf"
BOLD=ROOT/"static/vendor/fonts/tajawal/Tajawal-Bold.ttf"
BLUE=colors.HexColor("#155C91"); DARK=colors.HexColor("#14283B"); MUTED=colors.HexColor("#607487")
for name,path in (("Tajawal",FONT),("Tajawal-Bold",BOLD)):
    if not path.is_file(): raise FileNotFoundError(f"Arabic font missing: {path}")
    pdfmetrics.registerFont(TTFont(name,str(path)))
pdfmetrics.registerFontFamily("Tajawal",normal="Tajawal",bold="Tajawal-Bold",italic="Tajawal",boldItalic="Tajawal-Bold")

def rtl_markup(value:str)->str:
    value=value.replace("&","&amp;")
    parts=re.split(r"(<[^>]+>)",value)
    return "".join(p if p.startswith("<") and p.endswith(">") else get_display(arabic_reshaper.reshape(p)) for p in parts)

styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name="BodyAR",fontName="Tajawal",fontSize=10.2,leading=17.5,alignment=TA_RIGHT,textColor=DARK,spaceAfter=6,wordWrap="RTL"))
styles.add(ParagraphStyle(name="H1AR",fontName="Tajawal-Bold",fontSize=21,leading=29,alignment=TA_RIGHT,textColor=DARK,spaceBefore=14,spaceAfter=12,keepWithNext=True))
styles.add(ParagraphStyle(name="H2AR",fontName="Tajawal-Bold",fontSize=15,leading=22,alignment=TA_RIGHT,textColor=BLUE,spaceBefore=12,spaceAfter=7,keepWithNext=True))
styles.add(ParagraphStyle(name="H3AR",fontName="Tajawal-Bold",fontSize=12,leading=19,alignment=TA_RIGHT,textColor=DARK,spaceBefore=9,spaceAfter=5,keepWithNext=True))
styles.add(ParagraphStyle(name="SmallAR",fontName="Tajawal",fontSize=8.5,leading=13,alignment=TA_RIGHT,textColor=MUTED))
styles.add(ParagraphStyle(name="TOCHeadingAR",fontName="Tajawal-Bold",fontSize=22,leading=30,alignment=TA_RIGHT,textColor=DARK,spaceAfter=18))
styles.add(ParagraphStyle(name="TOC1AR",fontName="Tajawal",fontSize=11,leading=18,alignment=TA_RIGHT,leftIndent=5*mm,firstLineIndent=0,textColor=DARK))
styles.add(ParagraphStyle(name="TOC2AR",fontName="Tajawal",fontSize=9.5,leading=15,alignment=TA_RIGHT,leftIndent=12*mm,textColor=MUTED))
styles.add(ParagraphStyle(name="CoverTitleAR",fontName="Tajawal-Bold",fontSize=27,leading=38,alignment=TA_CENTER,textColor=colors.white))
styles.add(ParagraphStyle(name="CoverSubAR",fontName="Tajawal",fontSize=13,leading=22,alignment=TA_CENTER,textColor=colors.HexColor("#D9EAF7")))

def inline(text:str)->str:
    text=re.sub(r'!\[([^\]]*)\]\(([^)]+)\)',lambda m: m.group(0),text)
    text=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',r'<link href="\2" color="#155C91">\1</link>',text)
    text=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',text)
    text=re.sub(r'\*(.+?)\*',r'<i>\1</i>',text)
    text=re.sub(r'`([^`]+)`',r'<font name="Courier" size="9">\1</font>',text)
    text=re.sub(r'~~(.+?)~~',r'<strike>\1</strike>',text)
    return rtl_markup(text)

class BookDoc(BaseDocTemplate):
    def __init__(self,filename,**kw):
        super().__init__(filename,**kw)
        frame=Frame(19*mm,19*mm,A4[0]-38*mm,A4[1]-38*mm,id="normal",leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        self.addPageTemplates([PageTemplate(id="book",frames=frame,onPage=self.footer)])
        self._heading_level=0
    def footer(self,canvas,doc):
        if doc.page>1:
            canvas.saveState()
            canvas.setStrokeColor(colors.HexColor("#DCE5EC")); canvas.line(19*mm,14*mm,A4[0]-19*mm,14*mm)
            canvas.setFont("Tajawal",8); canvas.setFillColor(MUTED)
            canvas.drawRightString(A4[0]-19*mm,9*mm,get_display(arabic_reshaper.reshape("أساسيات SEO وGEO — Larache Web Dev")))
            canvas.drawString(19*mm,9*mm,str(doc.page-1))
            canvas.restoreState()
    def afterFlowable(self,flowable):
        if isinstance(flowable,Paragraph) and getattr(flowable,"toc_level",None) is not None:
            level=flowable.toc_level
            text=flowable.getPlainText()
            key=f"toc-{self.page}-{len(self.multiBuild)-1 if isinstance(self.multiBuild,list) else id(flowable)}"
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(text,key,level,False)
            self.notify("TOCEntry",(level,text,self.page))

class Heading(Paragraph):
    def __init__(self,text,style,level):
        super().__init__(text,style); self.toc_level=level

def image_flow(path:Path):
    try:
        drawing=svg2rlg(str(path))
        if not drawing: return None
        maxw=A4[0]-42*mm; maxh=105*mm
        scale=min(maxw/drawing.width,maxh/drawing.height,1)
        drawing.width*=scale; drawing.height*=scale; drawing.scale(scale,scale)
        drawing.hAlign="CENTER"
        return drawing
    except Exception:
        return None

def parse_table(lines):
    rows=[]
    for line in lines:
        if re.match(r'^\s*\|?\s*:?-{3,}',line): continue
        cells=[c.strip() for c in line.strip().strip("|").split("|")]
        rows.append([Paragraph(inline(c),styles["SmallAR"]) for c in cells])
    if not rows: return None
    cols=max(map(len,rows)); rows=[r+[Paragraph("",styles["SmallAR"])]*(cols-len(r)) for r in rows]
    rows=[list(reversed(row)) for row in rows]
    widths=[(A4[0]-38*mm)/cols]*cols
    t=Table(rows,colWidths=widths,repeatRows=1,hAlign="RIGHT")
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#EAF2F8")),
        ("TEXTCOLOR",(0,0),(-1,0),DARK),("GRID",(0,0),(-1,-1),.35,colors.HexColor("#D5E0E8")),
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),("ALIGN",(0,0),(-1,-1),"RIGHT"),
        ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
        ("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6)]))
    return t

def read_chapter(path:Path,story):
    lines=path.read_text(encoding="utf-8").splitlines()
    lines=[line for line in lines if not line.startswith("---")]
    lines=[line for line in lines if not re.match(r'^(title|description|date|draft|weight):',line)]
    i=0; para=[]
    def flush():
        nonlocal para
        if para:
            txt=" ".join(x.strip() for x in para)
            if txt.strip(): story.append(Paragraph(inline(txt),styles["BodyAR"]))
            para=[]
    while i<len(lines):
        line=lines[i].strip()
        if not line: flush(); i+=1; continue
        img=re.match(r'!\[([^\]]*)\]\(([^)]+\.svg)\)',line)
        if img:
            flush(); p=ROOT/"static"/img.group(2).lstrip("/")
            if p.is_file():
                drawing=image_flow(p)
                if drawing: story.extend([Spacer(1,5),drawing,Spacer(1,4)])
            i+=1; continue
        if line.startswith("|"):
            flush(); table_lines=[]
            while i<len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i].strip()); i+=1
            table=parse_table(table_lines)
            if table: story.extend([table,Spacer(1,8)])
            continue
        if line.startswith("# "):
            flush(); story.append(Heading(inline(line[2:]),styles["H1AR"],0)); i+=1; continue
        if line.startswith("## "):
            flush(); story.append(Heading(inline(line[3:]),styles["H2AR"],1)); i+=1; continue
        if line.startswith("### "):
            flush(); story.append(Heading(inline(line[4:]),styles["H3AR"],2)); i+=1; continue
        if line.startswith(">"):
            flush(); story.append(Paragraph(inline(line.lstrip("> ")),ParagraphStyle("QuoteAR",parent=styles["BodyAR"],backColor=colors.HexColor("#F0F5F9"),borderPadding=8,borderColor=BLUE,borderWidth=2))); i+=1; continue
        if re.match(r'^[-*] ',line) or re.match(r'^\d+\. ',line):
            flush(); item=re.sub(r'^([-*]|\d+\.)\s*',"",line)
            story.append(Paragraph("• "+inline(item),styles["BodyAR"])); i+=1; continue
        para.append(line); i+=1
    flush()

def cover(story):
    story.append(Spacer(1,36*mm))
    cover_svg=ROOT/"static/books/covers/book-01-seo-geo-2027.svg"
    drawing=image_flow(cover_svg) if cover_svg.is_file() else None
    if drawing: story.append(drawing)
    story += [Spacer(1,8*mm),Paragraph(rtl_markup("أساسيات SEO وGEO"),styles["CoverTitleAR"]),
              Spacer(1,4*mm),Paragraph(rtl_markup("دليل عملي للبحث التقليدي والإجابات التوليدية"),styles["CoverSubAR"]),
              Spacer(1,12*mm),Paragraph(rtl_markup("إصدار 2027 · Larache Web Dev"),styles["CoverSubAR"]),PageBreak()]

def main():
    OUT.parent.mkdir(parents=True,exist_ok=True)
    story=[]
    cover(story)
    story.append(Paragraph(rtl_markup("فهرس المحتويات"),styles["TOCHeadingAR"]))
    toc=TableOfContents(); toc.levelStyles=[styles["TOC1AR"],styles["TOC2AR"],styles["TOC2AR"]]
    story += [toc,PageBreak()]
    story.append(Paragraph(rtl_markup("مقدمة الكتاب"),styles["H1AR"]))
    story.append(Paragraph(inline("هذا الدليل يشرح أساسيات تحسين محركات البحث SEO وتحسين الظهور في تجارب الإجابة التوليدية GEO. يركز على الممارسات القابلة للتحقق، ولا يعد بترتيب أو استشهاد مضمون. تاريخ المراجعة المعرفية: 15 ديسمبر 2026."),styles["BodyAR"]))
    for idx in range(1,5):
        path=CHAPTERS/f"chapter-{idx:02d}.md"
        if not path.is_file(): raise FileNotFoundError(path)
        story.append(PageBreak()); read_chapter(path,story)
    doc=BookDoc(str(OUT),pagesize=A4,title="أساسيات SEO وGEO — إصدار 2027",author="Larache Web Dev",
                leftMargin=19*mm,rightMargin=19*mm,topMargin=19*mm,bottomMargin=20*mm)
    doc.multiBuild(story)
    metadata = BOOK.read_text(encoding="utf-8")
    replacements = {
        "pdf_pending": "false",
        "pdf_file": '"/books/pdf/book-01-seo-geo-2027.pdf"',
        "allow_download": "true",
        "allow_embed": "true",
    }
    for key, value in replacements.items():
        pattern = rf"(?m)^{re.escape(key)}:.*$"
        if re.search(pattern, metadata):
            metadata = re.sub(pattern, f"{key}: {value}", metadata, count=1)
        else:
            metadata = metadata.replace("---\\n", f"---\\n{key}: {value}\\n", 1)
    BOOK.write_text(metadata, encoding="utf-8")
    print(f"Generated {OUT} ({OUT.stat().st_size} bytes)")
if __name__=="__main__": main()
