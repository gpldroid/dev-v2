# خريطة بنية المستودع

## مصادر الإنتاج

| المسار | الوظيفة |
|---|---|
| `hugo.toml` | إعداد Hugo والروابط والتصنيفات |
| `content/` | المحتوى التحريري وصفحات الموقع |
| `content/web-development/` | مقالات تطوير الويب |
| `content/artificial-intelligence/` | مقالات الذكاء الاصطناعي |
| `content/digital-marketing/` | مقالات التسويق الرقمي |
| `content/productivity/` | مقالات الإنتاجية |
| `content/books/` و`content/book-chapters/` | بيانات الكتب وفصولها |
| `content/tools/` | صفحات الأدوات |
| `layouts/` | قوالب Hugo والأجزاء المشتركة |
| `assets/` | CSS وJavaScript والخطوط وأصول العلامة |
| `static/` | الملفات العامة ووسائط CMS والأصول التي تنسخ كما هي |
| `static/admin/` | Decap CMS |
| `legacy/` | أرشيف تاريخي ومرجع لفحوص الانحدار؛ ليس مصدر النشر |
| `.github/scripts/` | فحوص وأدوات البناء |
| `.github/workflows/` | البناء والجودة والنشر |
| `tests/` | اختبارات المشروع |
| `docs/` | الأدلة والتوثيق |
| `generate_article_images.py` | توليد أغلفة المقالات قبل بناء Hugo |

## قواعد المسارات

المقالات ليست في `content/blog/articles/`؛ المسارات القديمة محفوظة كـ aliases عند الحاجة. حافظ على الروابط المنشورة عند نقل المحتوى. تولّد Hugo صفحة 404 وsitemap، وتبقى ملفات النطاق وrobots وllms في `static/`.

## الأدلة

- [المحتوى](CONTENT_GUIDELINES.md)
- [الصور](ARTICLE_IMAGE_GUIDELINES.md)
- [التصنيفات](ARTICLE_CATEGORY_MAPPING.md)
- [الكتب](BOOK_AUTHORING_GUIDE.md)
- [صور الأدوات](TOOL_IMAGE_GUIDELINES.md)
- [إعداد الإدارة](ADMIN_SETUP.md)
- [السياق التقني](PROJECT_CONTEXT.md)

راجع README وسير GitHub Actions للتشغيل والبناء، ولا تعتمد على أعداد أو مسارات تاريخية لتحديد البنية الحالية.
