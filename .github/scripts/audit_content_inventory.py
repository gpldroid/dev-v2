#!/usr/bin/env python3
"""Generate a reproducible Hugo article inventory using Python's standard library."""
import argparse
import ast
import difflib
import re
import unicodedata
from collections import defaultdict
from pathlib import Path


def get_front_matter(content):
    match = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", content, re.S)
    return match.group(1) if match else ""


def get_scalar(block, key):
    match = re.search(r"^" + re.escape(key) + r":\s*(.*?)\s*$", block, re.M)
    if not match:
        return ""
    value = match.group(1).strip()
    try:
        parsed = ast.literal_eval(value)
        return parsed if isinstance(parsed, (str, bool, int, float)) else value
    except (ValueError, SyntaxError):
        return value.strip("\"'")


def get_list(block, key):
    lines = block.splitlines()
    for index, line in enumerate(lines):
        match = re.match(r"^" + re.escape(key) + r":\s*(.*?)\s*$", line)
        if not match:
            continue
        value = match.group(1).strip()
        if value.startswith("["):
            try:
                parsed = ast.literal_eval(value)
                if isinstance(parsed, (list, tuple)):
                    return [str(item).strip() for item in parsed if str(item).strip()]
            except (ValueError, SyntaxError):
                return [part.strip().strip("\"'") for part in value.strip("[]").split(",") if part.strip()]
        if value:
            return [value.strip("\"'")]
        result = []
        for following in lines[index + 1:]:
            if re.match(r"^[A-Za-z0-9_-]+:", following):
                break
            item = re.match(r"^\s+-\s+(.+?)\s*$", following)
            if item:
                result.append(item.group(1).strip().strip("\"'"))
        return result
    return []


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--output", type=Path)
    parser.add_argument("--target-per-category", type=int, default=20)
    args = parser.parse_args()
    if args.target_per_category < 1:
        parser.error("--target-per-category must be at least 1")

    article_sections = {"web-development", "artificial-intelligence", "digital-marketing", "python"}
    content_root = args.root / "content"
    files = []
    for article in sorted(content_root.rglob("*.md")):
        if article.name == "_index.md":
            continue
        front = get_front_matter(article.read_text(encoding="utf-8"))
        section = article.relative_to(content_root).parts[0]
        if section in article_sections or get_scalar(front, "type") == "blog":
            files.append(article)
    outside_primary_sections = [
        article.relative_to(content_root).as_posix()
        for article in files
        if article.relative_to(content_root).parts[0] not in article_sections
    ]
    print(f"Article inventory: {len(files)} blog articles; {len(outside_primary_sections)} are outside the four primary editorial sections.")
    for article_path in outside_primary_sections:
        print("BLOG_OUTSIDE_PRIMARY_SECTIONS: " + article_path)

    categories = defaultdict(list)
    tag_usage = defaultdict(list)
    titles = []
    missing = []
    status_counts = defaultdict(int)
    multi_category = []
    no_front_matter = []

    for path in files:
        content = path.read_text(encoding="utf-8")
        front = get_front_matter(content)
        title = get_scalar(front, "title") or path.stem
        assigned = get_list(front, "categories")
        if not assigned:
            assigned = ["غير مصنف"]
        for tag in get_list(front, "tags"):
            tag_usage[tag].append(path.relative_to(args.root).as_posix())
        if len(assigned) > 1:
            multi_category.append(path.relative_to(args.root).as_posix())
        draft = get_scalar(front, "draft")
        if draft is False or str(draft).lower() == "false":
            status = "منشور (draft: false)"
        elif draft is True or str(draft).lower() == "true":
            status = "مسودة (draft: true)"
        else:
            status = "حالة غير محددة"
        status_counts[status] += 1

        body = re.sub(r"^---\s*\n.*?\n---\s*", "", content, count=1, flags=re.S)
        words = len(re.findall(r"\S+", body))
        relative = path.relative_to(args.root).as_posix()
        titles.append((path.name, title))
        if not front:
            no_front_matter.append(relative)
        if not front or not get_scalar(front, "title") or not get_scalar(front, "url"):
            missing.append(relative)
        for category in assigned:
            categories[category].append((path.name, title, words, status))

    lines = [
        "# جرد المقالات — خط الأساس",
        "",
        "> تقرير آلي قابل لإعادة التوليد من ملفات Markdown في أقسام Hugo الأربعة. لا يغيّر هذا التقرير التصنيفات أو روابط الموقع.",
        "",
        "## الملخص",
        "",
        f"- ملفات Markdown: **{len(files)}**",
        f"- التصنيفات الحالية: **{len(categories)}**",
        f"- المقالات المنشورة وفق `draft: false`: **{status_counts['منشور (draft: false)']}**",
        f"- المسودات وفق `draft: true`: **{status_counts['مسودة (draft: true)']}**",
        f"- ملفات بحالة نشر غير محددة: **{status_counts['حالة غير محددة']}**",
        f"- ملفات تحتاج مراجعة Front Matter أو URL: **{len(missing)}**",
        f"- ملفات بلا Front Matter: **{len(no_front_matter)}**",
        f"- ملفات تحمل أكثر من تصنيف: **{len(multi_category)}**",
        f"- الهدف التحريري لكل تصنيف: **{args.target_per_category} مقالاً**",
        "",
        "## التوزيع والفجوة إلى 20 مقالاً",
        "",
        "| التصنيف الحالي | المقالات | المتبقي للوصول إلى 20 |",
        "|---|---:|---:|",
    ]
    total_gap = 0
    for category, entries in sorted(categories.items(), key=lambda item: (-len(item[1]), item[0])):
        gap = max(0, args.target_per_category - len(entries))
        total_gap += gap
        lines.append(f"| {category} | {len(entries)} | {gap} |")
    lines += [
        "",
        f"- مجموع الفجوات الحسابية عبر التصنيفات الحالية: **{total_gap}** مقالة.",
        "- يعتمد التقرير على التصنيفات الفرعية الحالية داخل الأقسام الأربعة، لا على أقسام مستقلة لكل موضوع.",
        "",
        "## فهرس المقالات حسب التصنيف",
        "",
    ]
    for category, entries in sorted(categories.items()):
        lines += [f"### {category}", ""]
        for filename, title, words, status in entries:
            lines.append(f"- {title} — `{filename}` — {words} كلمة تقريباً — {status}")
        lines.append("")

    def normalize_tag(value):
        value = unicodedata.normalize("NFKC", value).casefold().strip()
        value = "".join(char for char in unicodedata.normalize("NFD", value) if unicodedata.category(char) != "Mn")
        value = value.replace("ـ", "")
        value = re.sub(r"\s+", " ", value)
        aliases = {
            "بايثون": "python", "python 3": "python",
            "جافاسكريبت": "javascript", "js": "javascript", "java script": "javascript",
            "nodejs": "node.js", "node js": "node.js",
            "ووردبريس": "wordpress",
            "تحسين محركات البحث": "seo",
            "لغة html": "html", "لغة css": "css",
        }
        return aliases.get(value, value)

    tag_groups = defaultdict(list)
    for tag, paths in tag_usage.items():
        tag_groups[normalize_tag(tag)].append((tag, len(paths), paths))
    duplicate_tag_groups = [group for group in tag_groups.values() if len(group) > 1]
    lines += [
        "",
        "## جرد الوسوم",
        "",
        f"- عدد استخدامات الوسوم: **{sum(len(paths) for paths in tag_usage.values())}**",
        f"- أسماء الوسوم المختلفة قبل التنظيف: **{len(tag_usage)}**",
        f"- مجموعات مرشحة للتوحيد بعد تطبيع الكتابة والمرادفات الصريحة: **{len(duplicate_tag_groups)}**",
        "",
        "| الوسم | مرات الاستخدام |",
        "|---|---:|",
    ]
    for tag, paths in sorted(tag_usage.items(), key=lambda item: (-len(item[1]), item[0].casefold())):
        lines.append(f"| {tag.replace('|', '/')} | {len(paths)} |")
    lines += ["", "### مجموعات وسوم مرشحة للتوحيد", ""]
    if duplicate_tag_groups:
        for group in sorted(duplicate_tag_groups, key=lambda items: sorted(items)[0][0]):
            lines.append("- " + "؛ ".join(f"{tag} ({count})" for tag, count, paths in sorted(group)))
    else:
        lines.append("- لم تُكتشف أسماء متكررة بعد التطبيع المحافظ.")
    lines += [
        "",
        "> هذه مجموعات مرشحة وليست حذفاً تلقائياً؛ يجب الحفاظ على المصطلحات التقنية التي تختلف دلالياً.",
        "",
    ]
    print(f"Tag audit: {len(tag_usage)} distinct labels, {sum(len(paths) for paths in tag_usage.values())} uses, {len(duplicate_tag_groups)} candidate groups.")
    for group in sorted(duplicate_tag_groups, key=lambda items: sorted(items)[0][0]):
        print("TAG_ALIAS_CANDIDATE: " + " | ".join(f"{tag} ({count})" for tag, count, paths in sorted(group)))
        for tag, count, paths in sorted(group):
            for article_path in paths:
                print(f"TAG_ALIAS_FILE: {tag} | {article_path}")

    normalized = defaultdict(list)
    for filename, title in titles:
        normalized[re.sub(r"\s+", " ", title.casefold()).strip()].append((filename, title))
    lines += ["## تنبيهات التشابه العنواني", ""]
    exact = [items for items in normalized.values() if len(items) > 1]
    if exact:
        for items in exact:
            lines.append("- عناوين متطابقة: " + "؛ ".join(f"{name} ({title})" for name, title in items))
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
        lines.append(f"- تشابه عنواني {round(score * 100)}%: {file_a} ({title_a}) / {file_b} ({title_b})")
    if not similar:
        lines.append("- لم يرصد الفحص النصي البسيط أزواجاً فوق العتبة.")
    lines += [
        "",
        "> فحص التشابه يعتمد على العناوين فقط؛ لا يثبت أصالة المتن ولا يكشف التداخل الدلالي. يلزم تدقيق تحريري قبل اعتماد موضوع جديد.",
        "",
    ]
    if missing:
        lines += ["## ملفات تحتاج مراجعة", ""] + [f"- `{item}`" for item in missing] + [""]
    if multi_category:
        lines += ["## ملفات متعددة التصنيفات", ""] + [f"- `{item}`" for item in multi_category] + [""]
    report = "\n".join(lines)
    if args.output:
        target = args.output if args.output.is_absolute() else args.root / args.output
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(report, encoding="utf-8")
        print("تم إنشاء التقرير: " + str(target))
    else:
        print(report)


if __name__ == "__main__":
    main()
