# خريطة بنية المستودع

هذا المستودع يشغّل موقع Larache Web Dev باستخدام Hugo. يوضح هذا الملف وظيفة المجلدات لتجنب تكرار الملفات أو وضع ملفات الإنتاج في مسارات غير مستخدمة.

```text
.
├── .github/
│   ├── scripts/             # فحوص Hugo وجودة الموقع وتوليد فيديوهات المقالات
│   └── workflows/           # بناء الموقع وفحوص الجودة ونشر GitHub Pages وتوليد فيديوهات المقالات
├── archetypes/              # قوالب إنشاء محتوى Hugo
├── assets/
│   ├── brand/               # شعارات وأصول الهوية
│   ├── css/                 # CSS المشترك
│   ├── images/              # صور الموقع والمقالات
│   └── js/                  # JavaScript المشترك
├── content/
│   ├── blog/articles/       # المقالات بصيغة Markdown
│   ├── guides/              # الأدلة
│   ├── pages/               # الصفحات العامة والقانونية
│   ├── platforms/           # صفحات المنصات
│   ├── services/            # صفحات الخدمات
│   └── tools/               # صفحات الأدوات المستقلة
├── data/                    # manifest ربط فيديوهات المقالات المنشورة
├── docs/
│   ├── archive/             # ملفات إعداد تاريخية غير نشطة
│   └── demos/               # تجارب وتصاميم غير منشورة
├── layouts/                 # قوالب Hugo، ومنها 404.html والهيكل المشترك
├── legacy/
│   ├── blog/articles/       # نسخ HTML قديمة لاختبار مسارات المقالات
│   ├── root-public/         # نسخ تاريخية من ملفات الجذر العامة
│   └── *.html               # نسخ صفحات الموقع قبل الترحيل
├── static/
│   ├── admin/               # Decap CMS وconfig.yml
│   ├── uploads/             # وسائط المحتوى الجديدة
│   └── ...                  # CNAME وrobots وads وfavicon وmanifest وllms
├── hugo.toml                # إعداد Hugo
├── README.md                # دليل المشروع
├── CHANGELOG.md             # سجل التغييرات
└── CONTRIBUTING.md          # إرشادات التطوير والمساهمة
```

## إنتاج فيديوهات المقالات

- خطة الإنتاج: `docs/ARTICLE_VIDEO_PIPELINE.md`.
- Workflow: `.github/workflows/article-video-batch.yml`.
- مولّد السيناريو والرندر: `.github/scripts/article-video-batch.mjs`.
- Manifest: `data/article_videos.json`؛ لا يحتوي ملفات الفيديو نفسها.
- الأصول الثنائية (MP4 وWebP وVTT والنص) تحفظ في GitHub Releases، ولا تضاف إلى Git أو `static/uploads/`.
- يدرج Hugo المشغل قبل الخلاصة للمقالات التي لها سجل في Manifest.

## صفحة الكتب وقارئ PDF

- بيانات صفحة الكتاب: `content/books/book-01-seo-geo-foundations.md`.
- قالب تفاصيل الكتاب: `layouts/books/single.html`.
- سلوك القارئ: `assets/js/book-reader.js`.
- تنسيقات القارئ: `assets/css/books.css`.
- ملف PDF المنشور: `static/books/pdf/book-01-seo-geo-2027.pdf` ويظهر للمستخدم عبر `/books/pdf/book-01-seo-2027.pdf`.
- القارئ مكوّن داخل صفحة الكتاب وليس أداة مستقلة في `content/tools/`.

## مصادر الحقيقة

| النوع | المصدر المعتمد | ملاحظة |
|---|---|---|
| محتوى الموقع | `content/` | لا تعدّل نسخ HTML داخل `legacy/` بوصفها محتوى الإنتاج. |
| قوالب الصفحات | `layouts/` | تُستخدم أثناء بناء Hugo. |
| CSS وJavaScript والصور | `assets/` | حافظ على المسارات العامة الحالية. |
| الملفات العامة | `static/` | تنسخ إلى جذر مخرجات النشر. |
| لوحة الإدارة | `static/admin/` | Decap CMS مع GitHub Turbo وEditorial Workflow. |
| تحرير المحتوى | `content/` + Decap CMS | تعديلات GitHub تمر عبر Pull Request. |
| اختبارات المسارات | `legacy/` + `.github/scripts/` | HTML القديم مرجع regression وليس موقعاً ثانياً. |
| توثيق التشغيل | `docs/` | الحالة الحالية في `PROJECT_STATUS.md`. |

## قواعد مهمة

- لا تنقل أو تحذف ملفات `legacy/` دون تحديث `validate_hugo_output.py` و`validate_site.py`.
- لا تضع ملفات النشر في جذر المستودع؛ ضع الملفات العامة في `static/` كي تظهر في Pages artifact.
- صفحة 404 ليست ملفاً ثابتاً: مصدرها `layouts/404.html`، ويجب عدم إنشاء `static/404.html` لأنه سيتجاوز القالب الموحد.
- `sitemap.xml` يُولّد بواسطة Hugo؛ ملف sitemap التاريخي محفوظ للمقارنة فقط.
- ملف `llms.txt` النشط موجود في `static/llms.txt`.
- لا توجد ملفات CMS قديمة أو إعدادات مصادقة Supabase ضمن ملفات الإنتاج؛ واجهة الإدارة النشطة هي Decap CMS في `static/admin/`.
- لا تغيّر المسارات القديمة أو إعدادات النطاق أو إعدادات Supabase ضمن عملية تنظيم الملفات دون سبب واختبارات منفصلة.

## مركز الأدوات

- صفحات الأدوات ومركزها: `content/tools/`.
- واجهة التنسيق والتفاعل: `assets/css/tools.css` و`assets/js/tools.js`.
- فحوص المسارات والأصول المنشورة: `.github/scripts/validate_hugo_output.py` وworkflow `site-quality.yml`.
- مكتبات التنسيق: Prettier وTerser تُخدّمان محلياً من `/vendor/js/` بعد تنزيلهما أثناء بناء Hugo، وتُحمّلان عند الحاجة فقط؛ لا تُرسل مدخلات المستخدم إلى خادم معالجة.


## تحسينات المقالات والأدوات

- `layouts/_default/single.html`: غلاف الأداة وأقسام توصية المقالات.
- `layouts/partials/article-recommendation-card.html`: بطاقة المقال المقترح.
- `assets/images/tools/`: 17 غلاف SVG مستقل للأدوات، كل ملف باسم slug الأداة.
- `content/_index.md`: سحابة تصنيفات المقالات على الصفحة الرئيسية.
- `assets/js/app.js` و`assets/css/style.css`: فلترة التصنيفات، التحميل التدريجي، والتنسيق المتجاوب.
- `hugo.toml`: أوزان Hugo Related Content للتصنيفات والكلمات المفتاحية والسنة.


## نتيجة PR #76

- أضيفت سحابة تصنيفات المقالات في `content/_index.md`.
- أضيفت أقسام المقالات في `layouts/_default/single.html` وبطاقة موحدة في `layouts/partials/article-recommendation-card.html`.
- أضيفت 17 صورة SVG في `assets/images/tools/`، ويُعرض كل غلاف حسب اسم ملف الأداة.
- أضيفت سلوكيات الفلترة والتحميل التدريجي في `assets/js/app.js` والتنسيقات في `assets/css/style.css`.
- التحقق الآلي في `.github/scripts/validate_hugo_output.py` و`.github/workflows/hugo-build.yml`.


## مكونات التنقل وفهرس المقالات — 2026-12-12

- `layouts/partials/header.html`: مصدر التنقل الرئيسي وقوائم الأدوات والخدمات. قائمة الأدوات تُبنى من صفحات Hugo في `content/tools/` ولا تعتمد قائمة ثابتة.
- `layouts/_default/single.html`: يطبع حاوية فهرس المقالات لكل مقال.
- `assets/js/app.js`: يبني روابط TOC من عناوين H2/H3 المعروضة فعلياً، بما فيها العناوين المكتوبة بصيغة HTML.
- `assets/css/style.css`: تنسيق القوائم المنبثقة واستجابة الهاتف وفهرس المقالات.
- `layouts/partials/head.html`: تحميل Tajawal باستخدام display=optional لمنع تبديل الخط المتأخر.
- `.github/scripts/validate_hugo_output.py`: فحوص TOC والخط وروابط الأدوات في القوائم.


## نظام إنشاء الكتب الرقمية

- الدليل التشغيلي: `docs/BOOK_AUTHORING_GUIDE.md`.
- Archetype صفحة الكتاب: `archetypes/books.md`.
- Archetype فصل الكتاب: `archetypes/book-chapters.md`.
- بيانات الكتب: `content/books/<book-id>.md`.
- الفصول: `content/book-chapters/<book-id>/`.
- الأغلفة: `static/books/covers/`.
- ملفات PDF النهائية: `static/books/pdf/`.
- المخططات والرسوم: `static/books/diagrams/`.
- لا تنشئ ملفات HTML يدوية لبطاقات المكتبة؛ `layouts/books/list.html` يولّدها من صفحات الكتب المنشورة غير المسودة.
- لا تنشئ قارئ PDF منفصلاً لكل كتاب؛ القالب `layouts/books/single.html` يستخدم قارئاً مشتركاً.
