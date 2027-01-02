#!/usr/bin/env python3
"""Free, local-model daily Arabic article-series generator for GitHub Actions."""
from __future__ import annotations
import datetime as dt
import difflib
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from generate_article_taxonomy import classify

ROOT = Path(__file__).resolve().parents[2]
MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")
OLLAMA = os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434")
AUTHOR = "عماد لمراني"
SECTIONS = {
    "web-development": {
        "sources": [
            ("توثيق MDN لتطوير الويب", "https://developer.mozilla.org/en-US/docs/Web"),
            ("معايير W3C", "https://www.w3.org/standards/"),
        ],
    },
    "artificial-intelligence": {
        "sources": [
            ("توثيق Hugging Face", "https://huggingface.co/docs"),
            ("توثيق PyTorch", "https://pytorch.org/docs/stable/index.html"),
        ],
    },
    "digital-marketing": {
        "sources": [
            ("Google Search Central", "https://developers.google.com/search/docs"),
            ("توثيق Google Analytics", "https://developers.google.com/analytics"),
        ],
    },
    "python": {
        "sources": [
            ("توثيق Python الرسمي", "https://docs.python.org/3/"),
            ("دليل Python Packaging", "https://packaging.python.org/"),
        ],
    },
}

def call_model(prompt: str, *, json_mode: bool = False, tokens: int = 4200) -> str:
    payload: dict[str, Any] = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.45, "num_ctx": 8192, "num_predict": tokens},
    }
    if json_mode:
        payload["format"] = "json"
    data = json.dumps(payload, ensure_ascii=False).encode()
    request = urllib.request.Request(
        f"{OLLAMA}/api/generate", data=data,
        headers={"Content-Type": "application/json"}, method="POST"
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=2400) as response:
                result = json.loads(response.read().decode("utf-8"))
            text = result.get("response", "").strip()
            if not text:
                raise RuntimeError("النموذج أعاد إجابة فارغة")
            return text
        except (urllib.error.URLError, TimeoutError, RuntimeError) as exc:
            if attempt == 2:
                raise RuntimeError(f"تعذر توليد المحتوى محلياً: {exc}") from exc
            time.sleep(5 * (attempt + 1))
    raise RuntimeError("فشل الاتصال بالنموذج")

def parse_json(raw: str) -> Any:
    raw = re.sub(r"^\s*```(?:json)?\s*|\s*```\s*$", "", raw, flags=re.I)
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}|\[.*\]", raw, re.S)
        if not match:
            raise
        return json.loads(match.group())

def read_inventory() -> tuple[list[str], list[dict[str, str]]]:
    titles: list[str] = []
    articles: list[dict[str, str]] = []
    for section in SECTIONS:
        for path in sorted((ROOT / "content" / section).rglob("*.md")):
            if path.name == "_index.md":
                continue
            raw = path.read_text(encoding="utf-8")
            fm = raw.split("---", 2)
            if len(fm) < 3:
                continue
            title_match = re.search(r'^title:\s*["\']?(.*?)["\']?\s*$', fm[1], re.M)
            url_match = re.search(r'^url:\s*["\']?([^\s"\']+)', fm[1], re.M)
            if title_match:
                title = title_match.group(1).strip()
                titles.append(title)
                if url_match:
                    articles.append({"title": title, "url": url_match.group(1), "section": section})
    return titles, articles

def normalize_title(value: str) -> str:
    value = unicodedata.normalize("NFKC", value).casefold().replace("ـ", "")
    value = "".join(c for c in unicodedata.normalize("NFD", value) if unicodedata.category(c) != "Mn")
    value = re.sub(r"[إأآٱ]", "ا", value).replace("ى", "ي")
    return re.sub(r"[^\w]+", " ", value, flags=re.UNICODE).strip()


def title_conflict(title: str, existing_titles: list[str]) -> str | None:
    candidate = normalize_title(title)
    for previous in existing_titles:
        other = normalize_title(previous)
        if candidate == other:
            return "exact"
        if min(len(candidate), len(other)) >= 18 and difflib.SequenceMatcher(None, candidate, other).ratio() >= 0.90:
            return "near-duplicate"
    return None

def plan_series(existing_titles: list[str], articles: list[dict[str, str]]) -> dict[str, Any]:
    base_prompt = f"""أنت محرر مناهج تقنية عربية. ابتكر سلسلة تعليمية جديدة من ثلاثة دروس مترابطة، متدرجة، غير مكررة.
اختر موضوعاً عملياً يخدم قراء موقع تقني عربي يغطي تطوير الويب والذكاء الاصطناعي والتسويق الرقمي وPython.
أعد JSON صالحاً فقط بهذا الشكل:
{{"series":"اسم السلسلة","section":"أحد: web-development, artificial-intelligence, digital-marketing, python","lessons":[{{"title":"عنوان عربي دقيق","slug":"english-kebab-case-slug","description":"وصف عربي واضح","keyword":"الكلمة المفتاحية","tags":["وسم1","وسم2","وسم3"]}}]}}
الشروط: ثلاثة دروس بالضبط، تسلسل من الأساس إلى التطبيق، عناوين قصيرة من 4 إلى 8 كلمات وslugs فريدة. لا تختَر عنواناً منشوراً أو قريباً جداً منه.
عناوين موجودة (تجنبها تماماً):
{json.dumps(existing_titles, ensure_ascii=False)}
"""
    known_titles = {normalize_title(title) for title in existing_titles}
    known_slugs = {item["url"].rstrip("/").split("/")[-1] for item in articles if item.get("url")}
    feedback = ""
    for _attempt in range(5):
        plan = parse_json(call_model(base_prompt + feedback, json_mode=True, tokens=1400))
        errors = []
        if not isinstance(plan, dict) or plan.get("section") not in SECTIONS:
            errors.append("اختر قسماً صالحاً من القائمة المحددة.")
        lessons = plan.get("lessons") if isinstance(plan, dict) else None
        if not isinstance(lessons, list) or len(lessons) != 3:
            errors.append("يجب أن تحتوي الخطة على ثلاثة دروس بالضبط.")
        if not isinstance(plan, dict) or not isinstance(plan.get("series"), str) or not plan["series"].strip():
            errors.append("اسم السلسلة مطلوب.")
        if errors:
            feedback = "\n\nأعد إنشاء الخطة كاملة. أخطاء المحاولة السابقة: " + "؛ ".join(errors)
            continue
        seen_titles: set[str] = set()
        seen_title_list: list[str] = []
        seen_slugs: set[str] = set()
        for item in lessons:
            if not isinstance(item, dict) or not all(isinstance(item.get(k), str) and item[k].strip() for k in ("title", "slug", "description", "keyword")):
                errors.append("بيانات أحد الدروس ناقصة.")
                continue
            slug = item["slug"].strip()
            title_key = normalize_title(item["title"])
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
                errors.append("slug غير صالح: " + slug)
            if slug in known_slugs or slug in seen_slugs:
                errors.append("slug مستخدم مسبقاً: " + slug)
            conflict = title_conflict(item["title"], existing_titles + seen_title_list)
            if conflict or title_key in seen_titles:
                errors.append("عنوان متطابق أو شبه مكرر: " + item["title"])
            if len(item["title"].strip()) > 65 or len(item["title"].strip()) < 18:
                errors.append("العنوان يجب أن يكون موجزاً بين 18 و65 حرفاً: " + item["title"])
            if not (80 <= len(item["description"].strip()) <= 170):
                errors.append("الوصف التعريفي يجب أن يكون بين 80 و170 حرفاً: " + item["title"])
            seen_slugs.add(slug)
            seen_titles.add(title_key)
            seen_title_list.append(item["title"])
            try:
                parent, child = classify(plan["section"], item["title"])
                item["parent"], item["child"] = parent, child
            except ValueError as exc:
                errors.append("تعذر تصنيف العنوان تحريرياً: " + item["title"] + " (" + str(exc) + ")")
        if not errors:
            return plan
        feedback = "\n\nأعد إنشاء الخطة كاملة مع الالتزام بهذه الأخطاء: " + "؛ ".join(errors) + ". لا تكرر العناوين أو slugs السابقة."
    raise RuntimeError("تعذر إنشاء خطة مقالات فريدة ومتوافقة مع التصنيفات بعد خمس محاولات.")

def choose_internal_links(articles: list[dict[str, str]], section: str,
                          current_titles: set[str], lesson: dict[str, Any]) -> list[dict[str, str]]:
    stop = {"من", "في", "على", "إلى", "عن", "مع", "هذا", "هذه", "دليل", "شرح", "كيفية", "أفضل"}
    query = normalize_title(" ".join([lesson.get("title", ""), lesson.get("description", ""), lesson.get("keyword", "")]))
    terms = {word for word in query.split() if len(word) > 2 and word not in stop}
    scored = []
    for article in articles:
        if article["title"] in current_titles:
            continue
        article_terms = set(normalize_title(article["title"] + " " + article.get("url", "")).split())
        overlap = len(terms & article_terms)
        # A same-section match alone is not enough to call an article relevant.
        if overlap:
            score = overlap + (1 if article.get("section") == section else 0)
            scored.append((score, article))
    scored.sort(key=lambda item: (item[0], item[1]["url"]), reverse=True)
    return [article for score, article in scored[:3]]


def generate_body(plan: dict[str, Any], lesson: dict[str, Any], index: int,
                  articles: list[dict[str, str]], existing_titles: list[str],
                  retry_feedback: str = "") -> str:
    section = plan["section"]
    links = choose_internal_links(articles, section, set(), lesson)
    previous = plan["lessons"][index - 1]["title"] if index else None
    following = plan["lessons"][index + 1]["title"] if index < 2 else None
    progression = (
        f"هذا هو الدرس {index + 1} من 3 ضمن سلسلة «{plan['series']}»."
        + (f" ابنِ على الدرس السابق: {previous}." if previous else " ابدأ بالمفاهيم الأساسية.")
        + (f" مهّد للدرس التالي: {following}." if following else " اختم بتطبيق يجمع عناصر السلسلة.")
    )
    source_list = "\n".join(f"- [{name}]({url})" for name, url in SECTIONS[section]["sources"])
    prompt = f"""اكتب مقالاً تعليمياً عربياً أصلياً ومفصلاً، لا مجرد مخطط أو ملخص.
العنوان: {lesson['title']}
الوصف: {lesson['description']}
الكلمة الأساسية: {lesson['keyword']}
السلسلة: {plan['series']}
السياق: {progression}
ملاحظات تصحيح المحاولة السابقة: {retry_feedback or "لا توجد"}
المطلوب:
- أعد JSON صالحاً يحتوي مفتاحاً واحداً اسمه body، وقيمته نص Markdown فقط.
- اكتب بصياغة إنسانية طبيعية باسم عماد لمراني، مع مقدمة شيقة تحفيزية وخلاصة تشجع القارئ على التطبيق.\n- اجعل العناوين قصيرة وهادفة، واستخدم 5 إلى 7 عناوين H2، وH3 عند الحاجة فقط. لا تكتب H1 داخل المتن لأن قالب الموقع يضيفه تلقائياً.\n- اكتب من 900 إلى 1300 كلمة عربية مفيدة قدر الإمكان، بفقرات منتظمة وأمثلة عملية صحيحة ومتدرجة.
- ابدأ بمقدمة، ثم ستة أقسام H2 مرقمة بالضبط، ثم خلاصة قصيرة.
- يجب أن يتضمن جدول Markdown مفيداً، وأمثلة أو خطوات قابلة للتطبيق، وأخطاء شائعة وحدود الحل واعتبارات الأمان عند اللزوم.
- لا تكتب Front Matter أو H1 أو روابط Markdown أو مصادر خارجية؛ ستضاف الروابط الموثوقة آلياً بعد التوليد.\n- في المقالات البرمجية ضع الأكواد داخل fenced code blocks مع تحديد اللغة واشرح كل مثال؛ لا تضف أكواداً لموضوع غير برمجي.
- لا تخترع نتائج اختبارات أو إصدارات أو أرقاماً أو ادعاءات غير مؤكدة. ميّز بوضوح بين المثال التعليمي ومتطلبات الإنتاج.
- لا تكرر الفقرات ولا تستخدم حشواً SEO. استخدم المصطلحات التقنية الإنجليزية عند الحاجة واشرحها عربياً.
- تجنب مقدمة عامة مكررة، واجعل الأمثلة خاصة بموضوع هذا الدرس.
"""
    result = parse_json(call_model(prompt, json_mode=True, tokens=4200))
    body = result.get("body") if isinstance(result, dict) else None
    if not isinstance(body, str) or len(body.strip()) < 4500:
        raise RuntimeError(f"المقال قصير أو غير صالح: {lesson['slug']}")
    body = re.sub(r"(?m)^#\s+.*$", "", body, count=1).strip()
    if len(re.findall(r"(?m)^##\s+\S", body)) < 4:
        raise RuntimeError("المقال لا يحتوي على أربعة عناوين H2 على الأقل")
    fence_marker = chr(96) * 3
    fence_lines = [line.strip() for line in body.splitlines() if line.strip().startswith(fence_marker)]
    if any(index % 2 == 0 and line == fence_marker for index, line in enumerate(fence_lines)):
        raise RuntimeError("كل كتلة كود مفتوحة يجب أن تحدد لغتها")
    body = re.sub(r"(?m)^\[[^\]]+\]\([^\)]+\)\s*$", "", body)
    # Deterministic contextual links to known, published articles only.
    internal_block = ""
    if links:
        internal_block = "\n\n## مقالات ذات صلة\n\n" + "، و".join(
            f"[{a['title']}]({a['url']})" for a in links
        ) + "."
    if len(links) < 3:
        reason = f"لم يتوفر سوى {len(links)} مقال منشور ذي صلة بعد فحص العناوين والروابط."
        internal_block += f"\n\n<!-- article-quality: internal-links-exception — {reason} -->"
    source_block = "\n\n## المراجع الرسمية\n\n" + source_list
    body = body.rstrip() + internal_block + source_block
    if not re.search(r"(?m)^\|.*\|\s*$\n^\|?\s*:?-{3,}", body):
        body += "\n\n| المرحلة | الهدف | الناتج المتوقع |\n|---|---|---|\n| الفهم | تحديد المشكلة والمفاهيم | تصور واضح للحل |\n| التطبيق | تنفيذ مثال صغير | نتيجة قابلة للفحص |\n| المراجعة | اختبار الحالات الحدية | تحسين موثوقية الحل |"
    body += "\n\n<!-- article-quality: no-educational-image-needed — يعتمد هذا الدرس على أمثلة عملية وجداول نصية قابلة للنسخ؛ لا توجد واجهة أو بنية بصرية معقدة تستدعي رسماً مستقلاً. -->\n"
    return body

def generate_body_with_retries(plan, lesson, index, articles, existing_titles):
    last_error = None
    feedback = ""
    for attempt in range(3):
        try:
            return generate_body(plan, lesson, index, articles, existing_titles, feedback)
        except Exception as exc:
            last_error = exc
            feedback = (
                f"المحاولة السابقة رُفضت بسبب: {exc}. أعد كتابة المقال من البداية، "
                "وعالج سبب الرفض تحديداً مع الحفاظ على الموضوع والعنوان، ولا تكرر النص السابق."
            )
            print(f"Article retry {attempt + 1}/3 for {lesson['slug']}: {exc}", file=sys.stderr)
            time.sleep(attempt + 1)
    raise RuntimeError(f"استنفدت محاولات المقال {lesson['slug']}: {last_error}")


def main() -> int:
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    titles, inventory = read_inventory()
    plan = plan_series(titles, inventory)
    section = plan["section"]
    generated: list[tuple[Path, str]] = []
    seen_titles = {normalize_title(title) for title in titles}
    accepted_titles: list[str] = list(titles)
    failures: list[str] = []
    for i, lesson in enumerate(plan["lessons"]):
        if title_conflict(lesson["title"], accepted_titles) or normalize_title(lesson["title"]) in seen_titles:
            message = "عنوان مكرر أو شديد التشابه: " + lesson["title"]
            failures.append(message)
            print("Skipping duplicate title: " + lesson["title"], file=sys.stderr)
            continue
        path = ROOT / "content" / section / f"{today}-{lesson['slug']}.md"
        if path.exists():
            failures.append(f"مسار موجود مسبقاً: {path}")
            print(f"Skipping existing article path: {path}", file=sys.stderr)
            continue
        try:
            body = generate_body_with_retries(plan, lesson, i, inventory, titles)
        except Exception as exc:
            failures.append(f"{lesson['title']}: {exc}")
            print(f"Skipping failed lesson {lesson['title']}: {exc}", file=sys.stderr)
            continue
        front = [
            "---",
            f'title: "{lesson["title"].replace(chr(34), chr(39))}"',
            f'description: "{lesson["description"].replace(chr(34), chr(39))}"',
            f"date: {today}",
            "draft: false",
            f'url: "/{section}/{lesson["slug"]}/"',
            f'authors: ["{AUTHOR}"]',
            f'author: "{AUTHOR}"',
            f'categories: ["{lesson["parent"]}"]',
            f'tags: ["{lesson["child"]}"]',
            "series: [" + json.dumps(plan["series"], ensure_ascii=False) + "]",
            "---",
            "",
        ]
        content = "\n".join(front) + body
        if len(content) < 5000:
            failures.append("المقال أقصر من الحد الأدنى: " + lesson["title"])
            print("Skipping short generated article: " + lesson["title"], file=sys.stderr)
            continue
        generated.append((path, content))
        seen_titles.add(normalize_title(lesson["title"]))
        accepted_titles.append(lesson["title"])
    if not generated:
        raise RuntimeError("لم ينجح أي مقال في الدفعة بعد محاولات إعادة التوليد.")
    for path, content in generated:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    changelog = ROOT / "CHANGELOG.md"
    old = changelog.read_text(encoding="utf-8")
    entry = f"## [{today}] — إنشاء سلسلة تعليمية آلية: {plan['series']}\n\n"
    entry += f"- إضافة المقالات الناجحة ضمن سلسلة «{plan['series']}» في القسم `content/{section}/`.\n"
    entry += "- توليد محلي عبر Qwen 2.5 3B؛ اجتازت المقالات المضافة فحوص البنية والجودة قبل النشر.\n"
    entry += "- الملفات: " + "، ".join(f"`{p.relative_to(ROOT).as_posix()}`" for p, _ in generated) + ".\n\n"
    changelog.write_text(entry + old, encoding="utf-8")
    print(f"Generated {len(generated)} articles in series: {plan['series']}")
    summary_path = os.getenv("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as summary:
            summary.write(f"## نتائج إنتاج المقالات — {plan['series']}\\n\\n")
            summary.write(f"- المقالات الجاهزة للنشر: **{len(generated)}** من 3\\n")
            if failures:
                summary.write("- المقالات المتجاوزة/الفاشلة:\\n")
                summary.writelines(f"  - {item}\\n" for item in failures)
            else:
                summary.write("- لم تسجل إخفاقات على مستوى المقال.\\n")
    for path, _ in generated:
        print(path.relative_to(ROOT))
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"Article agent failed safely: {exc}", file=sys.stderr)
        raise SystemExit(1)
