# السياق التقني الحالي للمشروع

## التعريف

- Larache Web Dev — https://larache.xyz/
- المستودع: https://github.com/gpldroid/dev-v2، والفرع الأساسي `main`.
- موقع عربي RTL مبني باستخدام Hugo Extended، ومحتواه Markdown وقوالبه في `layouts/`.
- النشر عبر GitHub Actions وGitHub Pages. لا يعتمد مسار النشر الحالي على Cloudflare.
- لوحة Decap CMS في `static/admin/` وتستخدم Turbo GitHub وEditorial Workflow.

## المحتوى

المقالات في أقسام Hugo الأصلية: `content/web-development/` و`content/artificial-intelligence/` و`content/digital-marketing/` و`content/productivity/`. تجمع صفحة المدونة المقالات، ولا يعني بقاء مسار `/blog/articles/` في aliases أن الملفات التحريرية موجودة فيه.

تُراجع التصنيفات وفق `docs/ARTICLE_CATEGORY_MAPPING.md` والمحتوى الفعلي. لا تثبّت أعداد المقالات في تعليمات التشغيل؛ استخدم الجرد والفاحصين عند الحاجة.

المعيار التحريري: [دليل المحتوى](CONTENT_GUIDELINES.md). الغلاف والصور التعليمية: [دليل الصور](ARTICLE_IMAGE_GUIDELINES.md). الكتب: [دليل الكتب](BOOK_AUTHORING_GUIDE.md).

## الأصول والبناء

- `assets/` للأصول التي يعالجها Hugo وأصول العلامة والخطوط.
- `static/` للملفات العامة؛ وسائط CMS الجديدة في `static/uploads/`.
- يولّد `generate_article_images.py` أغلفة المقالات قبل Hugo وفق سير النشر. راجع دليل الصور للتفاصيل.
- `legacy/` أرشيف مرجعي تستخدمه بعض فحوص الانحدار، وليس مصدر النشر. لا تحذف ملفاته قبل مراجعة الفحوص والمسارات.
- إعدادات البناء الفعلية في `.github/workflows/hugo-build.yml` و`.github/workflows/site-quality.yml`؛ متطلبات التشغيل في README.

## سير العمل

ابدأ من أحدث main، وأنشئ فرعاً مستقلاً. حدّث CHANGELOG مع التغييرات التحريرية، وافتح PR وراجع الفحوص قبل الدمج. تحقق من النشر الفعلي بعد الدمج. نجاح CI لا يثبت وحده سلامة وظائف CMS أو العرض البصري.

حافظ على الروابط العامة وaliases وcanonical وبيانات SEO عند تعديل المحتوى. لا تضف فهرس محتويات المقالات دون طلب صريح؛ راجع القوالب والفحوص الفعلية عند تعديل سلوك العرض.
