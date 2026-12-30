#!/usr/bin/env python3
"""Generate responsive 480px, 768px and 1200px WebP covers for Hugo articles."""
from __future__ import annotations
import hashlib, json, re
import arabic_reshaper
from bidi.algorithm import get_display
from pathlib import Path
import yaml
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT=Path(__file__).resolve().parent
ARTICLE_SECTIONS=("web-development","artificial-intelligence","digital-marketing","productivity","python")
ARTICLES=[ROOT/"content"/section for section in ARTICLE_SECTIONS]
OUTPUT=ROOT/"static/images/posts"
LOGO=ROOT/"assets/brand/larache-logo-source.png"
ARABIC_FONT=ROOT/"assets/fonts/NotoSansArabic-VF.ttf"
W,H=1200,675
PALETTES=[((12,22,34),(34,95,112),(62,210,190)),((24,18,42),(87,52,126),(190,145,255)),((12,28,25),(30,104,82),(105,224,160)),((35,22,14),(125,73,30),(255,190,90)),((16,24,43),(45,75,132),(125,174,255))]
def font(size,bold=False):
    if not ARABIC_FONT.is_file():
        raise FileNotFoundError(f"Required bundled Arabic font is missing: {ARABIC_FONT}")
    loaded=ImageFont.truetype(str(ARABIC_FONT),size,layout_engine=ImageFont.Layout.BASIC)
    if not hasattr(loaded,"get_variation_axes") or not hasattr(loaded,"set_variation_by_axes"):
        raise RuntimeError("Pillow/FreeType variable-font support is required for bundled Noto Sans Arabic.")
    axes=loaded.get_variation_axes()
    values=[axis["default"] for axis in axes]
    for index,axis in enumerate(axes):
        name=str(axis.get("name","")).lower()
        if "weight" in name or name=="wght": values[index]=700 if bold else 400
        elif "width" in name or name=="wdth": values[index]=100
    loaded.set_variation_by_axes(values)
    return loaded

def shape_arabic(text):
    """Shape Arabic joining and apply Unicode bidirectional ordering."""
    return get_display(arabic_reshaper.reshape(str(text)))

def draw_rtl(draw,xy,text,*,font,fill,anchor="ra",**kwargs):
    draw.text(xy,shape_arabic(text),font=font,fill=fill,anchor=anchor,**kwargs)

def visual(data,slug,cat):
    if data.get("cover_icon"): return str(data["cover_icon"]).lower()
    s=" ".join([slug,cat,str(data.get("title",""))," ".join(map(str,data.get("tags") or []))]).lower()
    rules=[(("wordpress","woocommerce","blogger","cms"),"cms"),(("cloudflare","dns","domain","hosting","vps","server"),"cloud"),(("seo","search-console","google","analytics","ga4"),"analytics"),(("security","https","ssl","tls","password"),"shield"),(("php","mysql","database","sql"),"database"),(("ecommerce","checkout","shop","product","payment"),"commerce"),(("email","mail","smtp"),"mail"),(("mobile","responsive","accessibility"),"mobile"),(("github","code","html","website","web"),"code")]
    return next((icon for words,icon in rules if any(w in s for w in words)),"document")

def pictogram(d,kind,a,b):
    cx,cy=345,345
    d.ellipse((145,145,545,545),fill=(*b,72),outline=(*a,190),width=3)
    d.ellipse((180,180,510,510),outline=(*a,90),width=2)
    white=(245,248,255,255); accent=(*a,255)
    if kind in ("code","cms"):
        d.rounded_rectangle((245,260,445,420),radius=22,outline=white,width=13)
        d.line((292,310,255,340,292,370),fill=accent,width=13)
        d.line((398,310,435,340,398,370),fill=accent,width=13)
        d.line((365,298,330,382),fill=accent,width=12)
        if kind=="cms": d.ellipse((310,205,380,275),fill=accent)
    elif kind=="cloud":
        d.ellipse((250,305,385,435),fill=white); d.ellipse((320,255,470,425),fill=white)
        d.rounded_rectangle((235,350,465,435),radius=40,fill=white)
        d.line((350,325,350,400),fill=(*b,255),width=12); d.line((320,370,350,400,380,370),fill=(*b,255),width=12)
    elif kind=="analytics":
        d.line((245,435,245,255,450,255),fill=white,width=12)
        d.line((270,395,325,340,370,365,430,285),fill=accent,width=17,joint="curve")
        for x,y in ((270,395),(325,340),(370,365),(430,285)): d.ellipse((x-12,y-12,x+12,y+12),fill=white)
    elif kind=="shield":
        d.polygon([(345,230),(450,275),(430,385),(345,455),(260,385),(240,275)],fill=(*b,130),outline=white)
        d.line((300,345,335,380,400,305),fill=accent,width=17,joint="curve")
    elif kind=="database":
        d.ellipse((260,245,430,315),fill=(*b,255),outline=white,width=9); d.rectangle((260,280,430,420),fill=(*b,255))
        d.arc((260,275,430,345),0,180,fill=white,width=9); d.arc((260,345,430,415),0,180,fill=white,width=9)
        d.arc((260,385,430,455),0,180,fill=white,width=9)
    elif kind=="commerce":
        d.line((245,260,280,260,310,405,425,405),fill=white,width=12)
        d.line((295,300,455,300,425,370,310,370),fill=accent,width=13)
        d.ellipse((315,425,350,460),fill=white); d.ellipse((395,425,430,460),fill=white)
    elif kind=="mail":
        d.rounded_rectangle((235,275,455,420),radius=20,outline=white,width=12)
        d.line((250,300,345,370,440,300),fill=accent,width=15,joint="curve")
    elif kind=="mobile":
        d.rounded_rectangle((285,220,410,465),radius=24,outline=white,width=13)
        d.line((315,255,380,255),fill=accent,width=9); d.ellipse((337,420,357,440),fill=accent)
    else:
        d.rounded_rectangle((245,250,445,440),radius=22,outline=white,width=12)
        for y,x2 in ((300,405),(345,405),(390,365)): d.line((285,y,x2,y),fill=accent if y==300 else white,width=10)

def make_cover(data,slug,dest):
    title=str(data.get("title") or slug.replace("-"," "))
    cats=data.get("categories") or ["مقالات تقنية"]
    cat=str(cats[0] if isinstance(cats,list) else cats)
    seed=hashlib.sha256((slug+cat).encode()).digest()
    bg,secondary,accent=PALETTES[seed[0]%len(PALETTES)]
    im=Image.new("RGB",(W,H)); gradient=ImageDraw.Draw(im)
    # Draw the gradient as horizontal scanlines instead of a Python loop per pixel.
    for y in range(H):
        t=y/(H-1)
        color=tuple(round(bg[i]*(1-t)+secondary[i]*t) for i in range(3))
        gradient.line((0,y,W,y),fill=color)
    glow=Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
    gd.ellipse((80,110,620,650),fill=(*accent,40)); gd.ellipse((760,-330,1420,330),fill=(*accent,28))
    im=Image.alpha_composite(im.convert("RGBA"),glow.filter(ImageFilter.GaussianBlur(70)))
    d=ImageDraw.Draw(im); d.rounded_rectangle((44,44,1156,631),radius=34,outline=(*accent,150),width=2)
    d.rounded_rectangle((650,100,1090,154),radius=18,fill=(*accent,235))
    draw_rtl(d,(1060,111),cat[:34],font=font(23,True),fill=(9,15,22,255))
    pictogram(d,visual(data,slug,cat),accent,secondary)
    # Wrap and size the title inside a dedicated right-hand text column.
    words=title.split(); lines=[]; line=""
    for word in words:
        candidate=(line+" "+word).strip()
        if line and d.textbbox((0,0),shape_arabic(candidate),font=font(51,True))[2]>565:
            lines.append(line); line=word
        else: line=candidate
    if line: lines.append(line)
    lines=lines[:3] or ["مقال تقني"]
    size=58 if len(lines)==1 else 50; tf=font(size,True)
    while size>38 and max(d.textbbox((0,0),shape_arabic(v),font=tf)[2] for v in lines)>565:
        size-=2; tf=font(size,True)
    y=235 if len(lines)==1 else 215
    for line in lines:
        draw_rtl(d,(1080,y),line,font=tf,fill=(250,251,255,255),stroke_width=1,stroke_fill=(0,0,0,150))
        y+=size+25
    d.rounded_rectangle((720,500,1080,505),radius=3,fill=(*accent,230))
    draw_rtl(d,(1080,526),"دليل عملي • معرفة تقنية • حلول رقمية",font=font(21,True),fill=(220,229,240,255))
    # Logo anchored at bottom-right with a 44px safe margin.
    if LOGO.is_file():
        logo=Image.open(LOGO).convert("RGBA"); logo.thumbnail((86,86),Image.Resampling.LANCZOS)
        im.alpha_composite(logo,(W-44-logo.width,H-44-logo.height))
    dest.parent.mkdir(parents=True,exist_ok=True)
    final_image=im.convert("RGB")
    final_image.save(dest,"WEBP",quality=90,method=6)
    # Serve appropriately sized variants to high-density mobile screens instead
    # of transferring the full 1200px cover into 350-400px card slots.
    for width,quality in ((480,80),(768,85)):
        variant=dest.with_name(f"{dest.stem}-{width}.webp")
        final_image.resize((width,round(H*width/W)),Image.Resampling.LANCZOS).save(variant,"WEBP",quality=quality,method=6)
    with Image.open(dest) as check:
        if check.size!=(W,H) or check.format!="WEBP":
            raise RuntimeError(f"Invalid cover output: {dest} ({check.size}, {check.format})")
    for width in (480,768):
        variant=dest.with_name(f"{dest.stem}-{width}.webp")
        with Image.open(variant) as check:
            if check.size!=(width,round(H*width/W)) or check.format!="WEBP":
                raise RuntimeError(f"Invalid responsive cover output: {variant} ({check.size}, {check.format})")

def main():
    missing=[directory for directory in ARTICLES if not directory.is_dir()]
    if missing: raise SystemExit("Missing article section directories: "+", ".join(map(str,missing)))
    OUTPUT.mkdir(parents=True,exist_ok=True); made=changed=0
    for article in sorted((path for directory in ARTICLES for path in directory.glob("*.md")),key=lambda path:path.as_posix()):
        raw=article.read_text(encoding="utf-8")
        m=re.match(r"\A---\s*\n(.*?)\n---\s*\n?",raw,re.S)
        if not m: raise ValueError(f"Cannot generate a cover: missing YAML front matter in {article}")
        data=yaml.safe_load(m.group(1)) or {}
        if data.get("draft") is True: continue
        slug=article.stem; rel=f"/images/posts/{slug}.webp"
        make_cover(data,slug,OUTPUT/(slug+".webp")); made+=1
        front=m.group(1)
        # Replace the entire YAML images value, including any indented list
        # items. Replacing only the key line leaves stale list entries behind
        # and makes the article front matter invalid YAML.
        images_line="images: ["+json.dumps(rel,ensure_ascii=False)+"]"
        images_pattern=r"(?ms)^images\s*:\s*(?:\[[^\n]*\]|[^\n]*)(?:\n[ \t]+-[^\n]*)*"
        if re.search(images_pattern,front):
            front=re.sub(images_pattern,lambda _:images_line,front,count=1)
        else:
            front=front+"\n"+images_line
        for key,line in (("image_alt","image_alt: "+json.dumps("غلاف توضيحي لمقال: "+str(data.get("title") or slug),ensure_ascii=False)),("image_width","image_width: 1200"),("image_height","image_height: 675")):
            pattern=rf"(?m)^{key}\s*:.*$"
            front=re.sub(pattern,lambda _:line,front,count=1) if re.search(pattern,front) else front+"\n"+line
        updated="---\n"+front.strip()+"\n---\n"+raw[m.end():]
        if updated!=raw: article.write_text(updated,encoding="utf-8"); changed+=1
    if made == 0:
        raise RuntimeError("No published articles were found; refusing to continue without generated covers.")
    expected = [OUTPUT / f"{article.stem}.webp" for directory in ARTICLES for article in directory.glob("*.md")]
    missing_outputs = [path for path in expected if not path.is_file() or path.stat().st_size < 5000]
    if missing_outputs:
        raise RuntimeError("Article cover generation incomplete: " + ", ".join(map(str, missing_outputs)))
    print(f"Generated and verified {made} topic-specific 1200x675 WebP covers; normalized {changed} front matters.")

if __name__=="__main__": main()
