# السياق التقني للمشروع — Project Context

> المرجع الحالي للمطور. ابدأ دائماً من أحدث `main`، وراجع `docs/PROJECT_STATUS.md` و`docs/WORKLOG.md` قبل أي تعديل.

## تعريف المشروع

- الاسم: Larache Web Dev
- النطاق: https://larache.xyz/
- المستودع: https://github.com/gpldroid/dev-v2
- الفرع الأساسي: `main`
- التقنية: Hugo للموقع الثابت، مع HTML/CSS/JavaScript للواجهات.
- اللغة: العربية RTL.
- النشر: GitHub Pages عبر GitHub Actions في `.github/workflows/hugo-build.yml`.
- لا يوجد تكامل Cloudflare تشغيلي في مسار البناء أو النشر الحالي؛ ذكر Cloudflare في المقالات محتوى تحريري فقط.

## البنية المعتمدة

- `hugo.toml`: إعداد Hugo وbaseURL.
- `content/`: المصدر التحريري الحالي بصيغة Markdown:
  - `blog/articles/`: المقالات.
  - `guides/`: الأدلة.
  - `services/`: صفحات الخدمات.
  - `platforms/`: صفحات المنصات.
  - `pages/`: الصفحات العامة والقانونية.
- `layouts/`: قوالب Hugo والأجزاء المشتركة، بما فيها `layouts/404.html` الذي يرث `baseof.html`.
- `assets/`: CSS وJavaScript والصور والخطوط وأصول العلامة التجارية.
- `static/`: الملفات العامة التي تُنسخ كما هي إلى جذر النشر، وتشمل CNAME وrobots.txt وads.txt وfavicon وmanifest وllms.txt وملفات لوحة الإدارة. لا تضع صفحة 404 هنا؛ تُولّد من قالب Hugo.
- `legacy/`: لقطات HTML القديمة وملفات الجذر العامة. هذه الملفات ليست مصدر النشر؛ يحتفظ بها المشروع كمرجع تاريخي ومجموعة regression للتحقق من المسارات والمحتوى المحلي.
- `static/admin/`: واجهة Decap CMS وملف config.yml.
- `static/uploads/`: وسائط المحتوى الجديدة.
- `.github/scripts/`: فاحص مخرجات Hugo وفاحص جودة مصادر الموقع.
- `.github/workflows/`: بناء Hugo والنشر وفحوص الجودة.
- `docs/`: أدلة التشغيل والحالة وسجل العمل وخطط الصيانة.
- مجلدات الأرشيف التاريخية لا تدخل ضمن مخرجات الموقع؛ راجع وجودها واستخدامها قبل حذفها.

راجع `docs/REPOSITORY_STRUCTURE.md` للخريطة التفصيلية.

## تصنيفات المقالات

- تضم content/blog/articles/ عدد 114 مقالاً، يستخدم كل منها تصنيفاً رئيسياً واحداً من ثمانية محاور تحريرية موحدة. أضيفت دفعة تشخيصية مستقلة لأداء المتصفح وDNS وتشخيص سلسلة TLS.
- صفحات الأرشيف لها مسارات إنجليزية ثابتة تحت /categories/ مع عناوين وأوصاف عربية.
- أرشيفات التصنيفات القديمة لها تحويلات؛ رابط المقال نفسه (url) لا يتغير عند تعديل التصنيف.
- سجل التعيين الفردي: docs/ARTICLE_CATEGORY_MAPPING.md، والجرد الحالي: docs/ARTICLE_INVENTORY.md.
- فحص المصدر والمخرجات: .github/scripts/validate_article_taxonomy.py.

## قالب صفحة 404

- `layouts/404.html` هو مصدر صفحة الخطأ.
- يرث القالب `layouts/_default/baseof.html` وبالتالي يستخدم Header وFooter والتنقل والموارد المشتركة.
- `layouts/partials/seo.html` يضبط `noindex,nofollow` ويمنع canonical لهذه الصفحة.
- يمنع فاحص البناء وجود `static/404.html` ويتحقق من علامات الهيكل المشترك في المخرجات.

## إدارة المحتوى عبر Decap CMS

- المسار الرسمي: /admin/ ويقدّم Decap CMS 3.20.0.
- الإعداد: static/admin/config.yml، والbackend هو turbo-github.
- Site ID مضبوط: `5fba1a34-4fef-4a7b-9dc7-ea08c5adb632`؛ Config path في Turbo هو `static/admin/config.yml`، والمستودع `gpldroid/dev-v2` والفرع `main`.
- أكد مالك الموقع نجاح تسجيل الدخول وتعديل مقال وحفظه؛ راجع `docs/ADMIN_SETUP.md`.
- Editorial Workflow يمرر التعديلات عبر Pull Requests للمراجعة.
- المجموعات تغطي المقالات والأدلة والخدمات والمنصات والصفحات والأدوات وفهارس الأقسام.
- الوسائط الجديدة في static/uploads/ وتُعرض عبر /uploads/.
- CMS لا يعتمد على Supabase Auth أو جداول الإدارة القديمة.

## صفحة الكتب وقارئ PDF

- صفحة الكتاب المستهدفة: `/books/seo-geo-foundations/`.
- مصدر بيانات الكتاب: `content/books/book-01-seo-geo-foundations.md`.
- ملف PDF المحلي: `/books/pdf/book-01-seo-geo-2027.pdf`.
- قالب العرض: `layouts/books/single.html`، ومنطق القارئ: `assets/js/book-reader.js`، والتنسيقات: `assets/css/books.css`.
- القارئ مخفي افتراضياً؛ يجب ألا يبدأ تحميل PDF.js أو PDF قبل ضغط «اقرأ الكتاب». زر تنزيل PDF واحد في رأس صفحة الكتاب، ولا روابط تنزيل مكررة داخل القارئ أو رسائل fallback.
- PR #136 مدمج بالالتزام `b5b02bbbcba008f0581f9a26c63dff413d1e6f5e`.
- ملاحظة مهمة: آخر سجل نشر معروف يتضمن نجاح خطوة نشر Pages مع إخفاق فحوص ما بعد النشر (Smoke test وLighthouse). لا تعتبر النشر متحققاً بالكامل حتى تنجح جميع فحوص ما بعد النشر.

## دورة إنتاج المقالات والفيديوهات

- خطة إنتاج الفيديو العربي جزء من دورة المحتوى التحريرية، ومرجعها التشغيلي `docs/ARTICLE_VIDEO_PIPELINE.md`.
- المقال يمر بالتخطيط والبحث والتحرير والمراجعة ثم النشر؛ بعد ذلك يكتشفه سير الفيديو إذا كان منشوراً ومؤهلاً في أحد الأقسام المدعومة.
- التشغيل في `.github/workflows/article-video-batch.yml`: عند تغيّر محتوى الأقسام الأربعة، وجدولة يومية عند 02:35 UTC، وتشغيل يدوي بحد دفعة قابل للضبط.
- السعة القياسية ثلاثة مقالات في التشغيل. يستخدم المولد hash للمصدر لتخطي المقالات غير المتغيرة وإعادة توليد الفيديو للمقال المعدّل.
- الملفات: `.github/scripts/article-video-batch.mjs`، `data/article_videos.json`، `layouts/partials/article-video.html`.
- لا تعدّل Markdown أو Front Matter أو حقول Decap CMS للفيديو. لا تحفظ ملفات الفيديو الثنائية في Git أو `static/uploads/`; ترفع إلى GitHub Releases.
- التتبع التحليلي لأحداث الفيديو موثق في `docs/GA4_GTM_SETUP.md`، ويظل تفعيل وسوم GA4 داخل GTM خطوة إعداد منفصلة.

## البناء والتحقق

~~~bash
hugo --minify --destination public
python3 .github/scripts/validate_hugo_output.py
python3 .github/scripts/validate_site.py
node --check assets/js/app.js
node --check assets/js/consent.js
node --check assets/js/tools.js
~~~

## الحفاظ على المسارات وSEO

- حافظ على المسارات العامة الحالية، خصوصاً المقالات المنتهية بـ `.html`.
- راجع canonical وOpen Graph وJSON-LD والروابط الداخلية وsitemap عند تعديل أي permalink.
- لا تحذف أو تغيّر مساراً عاماً دون تحويل مناسب واختبار مخرجات Hugo والنطاق المنشور.
- `static/llms.txt` هو مصدر ملف `/llms.txt` المنشور.
- sitemap.xml يُنشأ بواسطة Hugo؛ لا تستخدم لقطة sitemap التاريخية في `legacy/root-public/` بوصفها sitemap إنتاجية.

## سير العمل

1. ابدأ من أحدث `main`.
2. أنشئ فرعاً مستقلاً باسم واضح.
3. نفّذ تغييراً محدوداً واختبر الفاحصين والبناء.
4. حدّث README وCHANGELOG وملفات الحالة عند تغير البنية أو التشغيل.
5. افتح Pull Request إلى `main`.
6. راجع GitHub Actions ثم تحقق من مسارات النشر المتأثرة.
7. اختبر وظائف تسجيل الدخول يدوياً من متصفح المالك؛ نجاح CI لا يثبت صحة بيانات الاعتماد.

## مراجع

- `README.md`
- `docs/REPOSITORY_STRUCTURE.md`
- `docs/ADMIN_SETUP.md`
- `docs/PROJECT_STATUS.md`
- `docs/WORKLOG.md`


## سلوك التنقل والمقالات والخط — 2026-12-12

- القائمة العلوية في `layouts/partials/header.html` تعرض قائمة أدوات ديناميكية من `site.AllPages` مع تصنيفات `seo` و`developer` و`blogger`. لا تضف روابط الأدوات يدوياً في القالب.
- قائمة «الخدمات» تجمع `/services.html` و`/platforms.html` و`/process.html` و`/pricing.html`؛ الأسعار وطريقة العمل ليستا روابط مستقلة في المستوى الأعلى.
- فهرس «محتويات المقال» أزيل بطلب المستخدم بتاريخ 2026-12-13؛ لا تضف TOC إلى قوالب المقالات أو JavaScript/CSS ما لم يطلب المستخدم ذلك صراحة.
- خط Tajawal في `layouts/partials/head.html` stylesheet متزامن مع `display=optional`؛ لا تعِد وضعه في media=print أو تفعيله لاحقاً من JavaScript حتى لا يحدث font swap/layout shift.
- فاحص `.github/scripts/validate_hugo_output.py` يتحقق من غياب TOC من صفحات المقالات ومن ملف JavaScript، إضافة إلى روابط الأدوات في القائمة.
- فاحص `.github/scripts/validate_site.py` يتسامح مع alias اسم الشعار التاريخي في legacy فقط، ويشير إلى `assets/brand/larache-logo-source.png` الحالي دون تغيير ملف العلامة.
