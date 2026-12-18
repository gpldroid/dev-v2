#!/usr/bin/env python3
"""Generate a reproducible inventory of Hugo blog articles using Python stdlib only."""
import argparse
import ast
import difflib
import re
from collections import defaultdict
from pathlib import Path


def get_front_matter(text):
    match = re.match(r"^---\\s*\\n(.*?)\\n---\\s*(?:\\n|$)", text, re.S)
    return match.group(1) if match else ""


def get_scalar(block, key):
    match = re.search(r"^" + re.escape(key) + r":\\s*(.*?)\\s*$", block, re.M)
    if not match:
        return ""
    value = match.group(1).strip()
    try:
        parsed = ast.literal_eval(value)
        return parsed if isinstance(parsed, str) else value
    except (ValueError, SyntaxError):
        return value.strip('"\\'')


def get_list(block, key):
    lines = block.splitlines()
    for index, line in enumerate(lines):
        match = re.match(r"^" + re.escape(key) + r":\\s*(.*?)\\s*$", line)
        if not match:
            continue
        value = match.group(1).strip()
        if value.startswith("["):
            try:
                parsed = ast.literal_eval(value)
                if isinstance(parsed, (list, tuple)):
                    return [str(item).strip() for item in parsed if str(item).strip()]
            except (ValueError, SyntaxError):
                return [part.strip().strip('"\\'') for part in value.strip("[]").split(",") if part.strip()]
        if value:
            return [value.strip('"\\'')]
        result = []
        for following in lines[index + 1:]:
            if re.match(r"^[A-Za-z0-9_-]+:", following):
                break
            item = re.match(r"^\\s+-\\s+(.+?)\\s*$", following)
            if item:
                result.append(item.group(1).strip('"\\''))
        return result
    return []


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    files = sorted((args.root / "content/blog/articles").glob("*.md"))
    categories = defaultdict(list)
    titles = []
    missing = []
    for path in files:
        content = path.read_text(encoding="utf-8")
        front = get_front_matter(content)
        title = get_scalar(front, "title") or path.stem
        assigned = get_list(front, "categories") or ["غير مصنف"]
        body = re.sub(r"^---\\s*\\n.*?\\n---\\s*", "", content, count=1, flags=re.S)
        words = len(re.findall(r"\\S+", body))
        titles.append((path.name, title))
        if not front or not get_scalar(front, "title"):
            missing.append(path.relative_to(args.root).as_posix())
        for category in assigned:
            categories[category].append((path.name, title, words))

    lines = [
        "# جرد المقالات المنشور آلياً", "",
        "- عدد ملفات المقالات: **" + str(len(files)) + "**",
        "- عدد التصنيفات: **" + str(len(categories)) + "**",
        "- ملفات تحتاج مراجعة Front Matter: **" + str(len(missing)) + "**", "",
        "## التوزيع حسب التصنيف", "",
        "| التصنيف | عدد المقالات |", "|---|---:|"
    ]
    for category, entries in sorted(categories.items(), key=lambda item: (-len(item[1]), item[0])):
        lines.append("| " + category + " | " + str(len(entries)) + " |")
    lines += ["", "## فهرس المقالات", ""]
    for category, entries in sorted(categories.items()):
        lines += ["### " + category, ""]
        for filename, title, words in entries:
            lines.append("- " + title + " — " + filename + " — " + str(words) + " كلمة تقريباً")
        lines.append("")

    normalized = defaultdict(list)
    for filename, title in titles:
        normalized[re.sub(r"\\s+", " ", title.casefold()).strip()].append((filename, title))
    lines += ["## تنبيهات التشابه العنواني", ""]
    exact = [items for items in normalized.values() if len(items) > 1]
    if exact:
        for items in exact:
            lines.append("- عناوين متطابقة: " + "؛ ".join(name + " (" + title + ")" for name, title in items))
    else:
        lines.append("- لا توجد عناوين متطابقة حرفياً بعد تطبيع المسافات.")
    similar = []
    for index, (file_a, title_a) in enumerate(titles):
        for file_b, title_b in titles[index + 1:]:
            score = difflib.SequenceMatcher(None, title_a.casefold(), title_b.casefold()).ratio()
            if 0.78 <= score < 1:
                similar.append((score, file_a, title_a, file_b, title_b))
    lines.append("")
    for score, file_a, title_a, file_b, title_b in sorted(similar, reverse=True):
        lines.append("- تشابه عنواني " + str(round(score * 100)) + "%: " + file_a + " (" + title_a + ") / " + file_b + " (" + title_b + ")")
    if not similar:
        lines.append("- لم يرصد الفحص النصي البسيط أزواجاً فوق العتبة.")
    lines += ["", "> هذا فحص للعنوان والبيانات الوصفية فقط؛ لا يثبت أصالة النص ولا يكشف التداخل الدلالي في المتن.", ""]
    if missing:
        lines += ["## ملفات تحتاج مراجعة", ""] + ["- " + item for item in missing] + [""]
    report = "\\n".join(lines)
    if args.output:
        target = args.output if args.output.is_absolute() else args.root / args.output
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(report, encoding="utf-8")
        print("تم إنشاء التقرير: " + str(target))
    else:
        print(report)


if __name__ == "__main__":
    main()
