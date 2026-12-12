#!/usr/bin/env python3
"""Generate branded 1200x675 WebP covers for Hugo Markdown articles."""
from __future__ import annotations
import json, math, re
from pathlib import Path
import yaml
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT=Path(__file__).resolve().parent
ARTICLES=ROOT/"content"/"blog"/"articles"
OUTPUT=ROOT/"static"/"images"/"posts"
RAW=ROOT/"assets"/"raw-images"
LOGO=ROOT/"assets"/"brand"/"larache-logo-source.png"
W,H=1200,675
GOLD=(212,175,55); WHITE=(250,248,240); MUTED=(210,202,180)

def font_path(bold=False):
    paths=[
      "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf" if bold else "/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf",
      "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for p in paths:
        if Path(p).is_file(): return p
    raise FileNotFoundError("Arabic font missing; install fonts-noto-core.")

def font(size,bold=False):
    return ImageFont.truetype(font_path(bold),size,layout_engine=ImageFont.Layout.RAQM)

def wrap(text,limit=25):
    lines=[]; current=""
    for word in str(text).split():
        candidate=(current+" "+word).strip()
        if current and len(candidate)>limit: lines.append(current); current=word
        else: current=candidate
    if current: lines.append(current)
    return lines[:3] or ["مقال جديد"]

def raw_bg(slug):
    for ext in (".jpg",".jpeg",".png",".webp"):
        p=RAW/(slug+ext)
        if p.is_file():
            try:
                im=Image.open(p).convert("RGB")
                scale=max(W/im.width,H/im.height)
                im=im.resize((round(im.width*scale),round(im.height*scale)),Image.Resampling.LANCZOS)
                x=(im.width-W)//2; y=(im.height-H)//2
                return im.crop((x,y,x+W,y+H)).filter(ImageFilter.GaussianBlur(2))
            except Exception as e: print(f"Warning: {p}: {e}")
    return None

def make_cover(title,category,slug,dest):
    im=raw_bg(slug)
    if im is None:
        im=Image.new("RGB",(W,H),(8,10,13)); px=im.load()
        for y in range(H):
            for x in range(W):
                glow=max(0,1-math.sqrt(((x-180)/900)**2+((y-560)/700)**2))
                px[x,y]=(int(8+glow*20),int(10+glow*16),int(13+glow*7))
    overlay=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(overlay)
    d.rectangle((0,0,W,H),fill=(4,5,7,118))
    d.ellipse((760,-270,1420,390),outline=(*GOLD,100),width=3)
    d.ellipse((850,-190,1330,290),outline=(*GOLD,55),width=2)
    d.arc((760,270,1370,880),190,330,fill=(*GOLD,110),width=4)
    for x in range(70,560,42): d.line((x,0,x-240,H),fill=(255,255,255,13),width=1)
    d.rounded_rectangle((70,72,1130,603),radius=30,outline=(*GOLD,125),width=2)
    im=Image.alpha_composite(im.convert("RGBA"),overlay); d=ImageDraw.Draw(im)
    d.rounded_rectangle((850,100,1080,154),radius=18,fill=(*GOLD,235))
    d.text((1055,110),"LARACHE WEB DEV",font=font(22,True),fill=(12,12,12),anchor="ra")
    d.text((1080,205),str(category)[:30],font=font(28,True),fill=(*GOLD,255),anchor="ra",direction="rtl",language="ar")
    lines=wrap(title); size=70 if len(lines)==1 else 62; tf=font(size,True)
    while size>44:
        widths=[d.textbbox((0,0),line,font=tf,direction="rtl",language="ar")[2] for line in lines]
        if max(widths)<=920: break
        size-=3; tf=font(size,True)
    y=270 if len(lines)==1 else 245
    for line in lines:
        d.text((1080,y),line,font=tf,fill=WHITE,anchor="ra",direction="rtl",language="ar",stroke_width=1,stroke_fill=(0,0,0,100))
        y+=size+24
    d.line((770,510,1080,510),fill=(*GOLD,210),width=3)
    d.text((1080,535),"محتوى عملي • حلول رقمية • معرفة موثوقة",font=font(23),fill=MUTED,anchor="ra",direction="rtl",language="ar")
    if LOGO.is_file():
        try:
            logo=Image.open(LOGO).convert("RGBA"); logo.thumbnail((112,112),Image.Resampling.LANCZOS); im.alpha_composite(logo,(100,95))
        except Exception as e: print(f"Warning: logo: {e}")
    dest.parent.mkdir(parents=True,exist_ok=True)
    im.convert("RGB").save(dest,"WEBP",quality=88,method=6)

def main():
    if not ARTICLES.is_dir(): raise SystemExit(f"Missing: {ARTICLES}")
    OUTPUT.mkdir(parents=True,exist_ok=True); made=changed=0
    for article in sorted(ARTICLES.glob("*.md")):
        raw=article.read_text(encoding="utf-8")
        m=re.match(r"\A---\s*\n(.*?)\n---\s*\n?",raw,re.S)
        if not m: print(f"Skip no YAML front matter: {article}"); continue
        data=yaml.safe_load(m.group(1)) or {}
        if data.get("draft") is True: continue
        title=str(data.get("title") or article.stem.replace("-"," "))
        cats=data.get("categories") or ["مقالات تقنية"]
        category=str(cats[0] if isinstance(cats,list) else cats)
        rel=f"/images/posts/{article.stem}.webp"
        make_cover(title,category,article.stem,OUTPUT/(article.stem+".webp")); made+=1
        fm=m.group(1); line="images: ["+json.dumps(rel,ensure_ascii=False)+"]"
        if re.search(r"(?m)^images\s*:",fm): fm=re.sub(r"(?m)^images\s*:.*$",line,fm,count=1)
        else: fm+="\n"+line
        alt="image_alt: "+json.dumps("غلاف مقال: "+title,ensure_ascii=False)
        if re.search(r"(?m)^image_alt\s*:",fm): fm=re.sub(r"(?m)^image_alt\s*:.*$",alt,fm,count=1)
        else: fm+="\n"+alt
        updated="---\n"+fm.strip()+"\n---\n"+raw[m.end():]
        if updated!=raw: article.write_text(updated,encoding="utf-8"); changed+=1
    print(f"Generated {made} WebP covers (1200x675); updated {changed} article front matters.")

if __name__=="__main__": main()
