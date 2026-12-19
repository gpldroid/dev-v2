# حالة المشروع — Project Status

**آخر تحديث:** 2026-12-19 — commit `6fbf3ba4b408d0605a5001abecd0461005630ad1` منشور ومتحقق  
**المستودع:** gpldroid/dev-v2  
**الفرع الأساسي:** main  
**النطاق:** https://larache.xyz/

## ملخص الحالة الحالية

| المجال | الحالة | التفاصيل |
|---|---|---|
| الموقع العام | قائم | Hugo مع صفحات ثابتة منشورة عبر GitHub Pages. |
| صفحة 404 | موحدة بالقالب المشترك | `layouts/404.html` يرث `baseof.html` ويستخدم Header وFooter المشتركين؛ فحص CI يمنع تكرار صفحة ثابتة في `static/`. |
| مصدر المحتوى | مستقر | ملفات Markdown وFront Matter داخل `content/`. |
| لوحة الإدارة | تعمل ومختبرة يدوياً | Decap CMS 3.19.0 على `/admin/` مع Decap Turbo GitHub backend. |
| المصادقة | تم التحقق | أكد مالك الموقع نجاح تسجيل الدخول عبر Decap Turbo. |
| تحرير المحتوى | تم التحقق | أكد مالك الموقع نجاح تعديل مقال وحفظ التغيير. |
| سير العمل | مهيأ | Editorial Workflow وتغييرات Git عبر Pull Requests. |
| الوسائط | مهيأة | `static/uploads/` مع المسار العام `/uploads/`. |
| النشر | ناجح ومتحقق | آخر نشر على `main` اجتاز البناء والنشر وفحوص المسارات وLighthouse. |
| Supabase | خارج مسار CMS | Decap لا يعتمد على Supabase Auth أو جداول لوحة الإدارة القديمة. |
| Cloudflare | خارج مسار البناء والنشر | لا يعتمد المشروع عليه في بناء Hugo أو نشر Pages. |

## تصنيفات المقالات

- تضم المكتبة 120 مقالاً منشوراً في ثمانية محاور تحريرية، لكل مقال تصنيف رئيسي واحد. آخر دفعتين أضافتا أدلة Source Maps وGA4 UTM وWooCommerce Webhooks، ثم hreflang وHTTP Cache وWordPress Responsive Images عبر PR #190 وPR #192.
- صفحات المحاور تستخدم مسارات إنجليزية ثابتة، وأرشيفات التصنيفات القديمة تحول إلى المحاور الجديدة أو إلى صفحة التصنيفات العامة.
- لم تتغير روابط المقالات الدائمة أو أسماء ملفاتها.
- مدقق .github/scripts/validate_article_taxonomy.py يتحقق من مطابقة Front Matter لسجل mapping ومن صفحات الأرشيف والتحويلات بعد بناء Hugo.

## صفحة الكتب وقارئ PDF — الحالة الحالية

- الصفحة المعتمدة: `/books/seo-geo-foundations/`؛ لا تستخدم أو تعدّل `/tools/pdf-viewer/` لهذا الغرض.
- قالب الصفحة: `layouts/books/single.html`.
- مصدر ملف الكتاب: `content/books/book-01-seo-geo-foundations.md`، وملف PDF: `/books/pdf/book-01-seo-geo-2027.pdf`.
- السلوك: القارئ مخفي افتراضياً، ولا يُحمّل PDF.js أو ملف PDF حتى يضغط المستخدم «اقرأ الكتاب».
- أزرار الصفحة: زر «تنزيل PDF» واحد في رأس الكتاب وفق `allow_download`، وزر «اقرأ الكتاب» لفتح القارئ. لا توجد روابط تنزيل مكررة داخل القارئ أو fallback.
- الملفات المنفذة: `layouts/books/single.html`، `assets/js/book-reader.js`، `assets/css/books.css`.
- الدمج: PR #136، commit `b5b02bbbcba008f0581f9a26c63dff413d1e6f5e`.

### نتيجة التحقق بعد الدمج

| الفحص | النتيجة |
|---|---|
| PR checks | ناجحة |
| Site Quality بعد الدمج | ناجح |
| Hugo build والتحقق من المخرجات | ناجح |
| رفع GitHub Pages artifact | ناجح |
| خطوة Publish site | ناجحة |
| Smoke-test published admin routes | نجاح في آخر تشغيل |
| اكتمال workflow 966 | فشل تاريخي، تجاوزه نشر أحدث ناجح |

- Workflow: [run 966](https://github.com/gpldroid/dev-v2/actions/runs/49707359769).
- هذه نتيجة تاريخية لتشغيل سابق، ولا تمثل الحالة الحالية. جرى تجاوزها بتشغيل النشر الأحدث الموضح أدناه، والذي اكتمل بنجاح.

## آخر فحص بناء ونشر — 2026-12-19

**النسخة المنشورة:** commit `6fbf3ba4b408d0605a5001abecd0461005630ad1` على `main`، بعد دمج PR #192.

| الفحص | Run | النتيجة |
|---|---:|---|
| Hugo build + GitHub Pages deployment + post-deploy smoke tests + Lighthouse على النطاق الحي | [50556107435](https://github.com/gpldroid/dev-v2/actions/runs/50556107435) | نجاح |
| Site Quality (HTML/SEO/PWA/JavaScript/Python) | [50556107387](https://github.com/gpldroid/dev-v2/actions/runs/50556107387) | نجاح |
| إنشاء الإصدار | [50556107384](https://github.com/gpldroid/dev-v2/actions/runs/50556107384) | نجاح |

### دفعتا المحتوى PR #190 وPR #192

- PR #190 أضاف Source Maps وGA4 UTM وWooCommerce Webhooks.
- PR #192 أضاف hreflang للمواقع متعددة اللغات، وHTTP Cache-Control وETag، وتحسين صور WordPress عبر srcset وsizes وWebP/AVIF.
- إجمالي المقالات: 120؛ سجل التصنيف يحتوي 120 مدخلاً مطابقاً لملفات Markdown.
- Hugo تحقق من صفحات الأرشيف والتصنيفات والروابط وSEO وJSON-LD وAccessibility.
- اختبارات النشر السابقة كانت تتحقق من روابط مقالات PR #190؛ أضيف في PR #193 فحص حي للمقالات الثلاثة الجديدة من PR #192 داخل Sitemap واستجابة الصفحات وعلامة recommended-title.

### نتائج Lighthouse على النطاق الحي

| الفئة | الهاتف | الحاسوب |
|---|---:|---:|
| الأداء | 80 | 98 |
| سهولة الوصول | 100 | 100 |
| أفضل الممارسات | 100 | 100 |
| SEO | 100 | 100 |

- الهاتف: FCP ‏2.0s، LCP ‏4.1s، TBT ‏240ms، CLS ‏0، Speed Index ‏2.7s.
- الحاسوب: FCP ‏0.5s، LCP ‏1.1s، TBT ‏0ms، CLS ‏0، Speed Index ‏0.7s.
- اجتازت جميع الحدود المطلوبة في Lighthouse على النطاق الحي.

### حالة Google Search Console والإجراء المتبقي

- الخاصية: `sc-domain:larache.xyz`.
- لا تزال Search Console تعرض `https://larache.xyz/sitemap.php` فقط؛ آخر إرسال 2025-07-07 وآخر تنزيل 2025-04-01.
- الخريطة القديمة تعرض 233 رابط web مرسلاً و0 مفهرس، ورابطَي صور و0 مفهرس، و6 تحذيرات و0 أخطاء.
- فُحصت المقالات الست الجديدة من PR #190 وPR #192؛ نتيجة URL Inspection لكل منها: Google لم يتعرف على عنوان URL حتى وقت الفحص.
- `robots.txt` يعلن `https://larache.xyz/sitemap.xml`، وبناء Hugo والنشر يثبتان وجود الروابط في Sitemap.
- **الإجراء المطلوب من مالك الموقع:** إرسال `https://larache.xyz/sitemap.xml` يدوياً من Search Console. موصل القراءة لا يدعم إرسال Sitemap أو طلب الفهرسة.
- نجاح HTTP أو ظهور الرابط في Sitemap لا يعني أن Google اكتشفه أو فهرسه.

### إصلاحات الوصول وتحسين الأداء السابقة

- PR #183 أصلح 29 checkbox غير معنونة في أربع مقالات، وPR #184 أصلح 15 أخرى في مقالتين؛ الإجمالي 44 في ست مقالات دون تعطيل فحوص الوصول.
- PR #186 حسّن شريط تقدم التمرير باستخدام `requestAnimationFrame` و`transform: scaleX()`.
- PR #188 ثبّت فحص Lighthouse للهاتف باستخدام وسيط ثلاث قياسات دون خفض الحدود.

## صفحة 404 والهيكل المشترك

- المصدر: `layouts/404.html`.
- الهيكل العام: `layouts/_default/baseof.html`.
- Header: `layouts/partials/header.html`.
- Footer والتنقل السفلي: `layouts/partials/footer.html`.
- لا تنشئ `static/404.html`؛ الملفات الثابتة تتقدم على القوالب وتعيد المشكلة السابقة.
- الصفحة تحمل `noindex,nofollow` ولا تُصدر canonical.

## إعداد Decap CMS

- الواجهة: `static/admin/index.html`.
- الإعداد: `static/admin/config.yml`.
- إصدار Decap CMS: `3.19.0`.
- Backend: `turbo-github`.
- Site ID: `5fba1a34-4fef-4a7b-9dc7-ea08c5adb632`.
- المستودع: `gpldroid/dev-v2`.
- الفرع: `main`.
- Config path في Decap Turbo: `static/admin/config.yml`.
- Admin URL: `https://larache.xyz/admin/`.

## نتيجة الاختبار اليدوي

أكد مالك الموقع اختفاء خطأ قراءة الإعداد بعد تصحيح Config path، ونجاح تسجيل الدخول، وظهور واجهة Decap CMS، ونجاح تعديل مقال وحفظه. هذه نتيجة اختبار يدوي وليست استنتاجاً من نجاح CI وحده. أعد اختبار الدخول والحفظ عند تغيير إعدادات Turbo أو صلاحيات GitHub App أو config.yml.

## مجموعات المحتوى والوسائط

المجموعات المعرفة في config تشمل المقالات والأدلة والخدمات والمنصات والصفحات والأدوات وفهارس الأقسام. تحفظ ملفات المحتوى في `content/`، والوسائط الجديدة في `static/uploads/` وتعرض من `/uploads/`.

حافظ على Front Matter الحالي، خصوصاً `url` و`legacyHTML` و`structuredData`. لا تغيّر روابط منشورة دون إعداد تحويل مناسب، وخصوصاً المقالات المنتهية بـ `.html`.

## سير التحرير والنشر

1. التحرير من `https://larache.xyz/admin/`.
2. مراجعة تغييرات Git وPull Request الذي ينشئه Editorial Workflow.
3. التحقق من Hugo build وفحوص الجودة.
4. الدمج إلى `main` بعد المراجعة.
5. التحقق من نشر GitHub Pages واختبار الصفحة المتأثرة.

## أوامر التحقق المحلي

```bash
hugo --minify --destination public
mkdir -p public/admin
cp -a static/admin/. public/admin/
python3 .github/scripts/validate_hugo_output.py
python3 .github/scripts/validate_site.py
node --check assets/js/app.js
node --check assets/js/consent.js
node --check assets/js/tools.js
```

## حدود الأمان والتشغيل

- لا تضف GitHub PAT أو OAuth secrets أو مفاتيح خاصة إلى المستودع.
- صلاحيات المحررين وإتاحة المستودع تدار عبر Decap Turbo وGitHub App.
- لا تحذف موارد Supabase؛ عدم استخدام CMS لها لا يثبت عدم استخدام أجزاء أخرى منها.
- GitHub Pages هو مسار الاستضافة والنشر المعتمد.
- إزالة ملفات Cloudflare من Git لا تحذف موارد منشورة أو تغيّر DNS.
- نجاح CI لا يغني عن اختبار تسجيل الدخول والحفظ من المتصفح.

## المراجع

- [إعداد Decap CMS](ADMIN_SETUP.md)
- [السياق التقني](PROJECT_CONTEXT.md)
- [خريطة المستودع](REPOSITORY_STRUCTURE.md)
- [سجل العمل](WORKLOG.md)
- [سجل التغييرات](../CHANGELOG.md)


## إجراء إنشاء الكتب الرقمية

- **الحالة:** موثق ومعتمد كإجراء قابل لإعادة الاستخدام.
- الدليل الرئيسي: `docs/BOOK_AUTHORING_GUIDE.md`.
- قالب بيانات الكتاب: `archetypes/books.md`.
- قالب الفصل: `archetypes/book-chapters.md`.
- صفحة كل كتاب: `content/books/<book-id>.md`.
- فصول الكتاب: `content/book-chapters/<book-id>/`.
- الغلاف وملف PDF: `static/books/covers/` و`static/books/pdf/`.
- إضافة كتاب جديد لا تتطلب تعديل قارئ PDF أو قوالب المكتبة؛ تتم إضافته من خلال ملفات المحتوى وبيانات Front Matter.
- يجب مراجعة حقوق النشر ومصدر الترخيص، والتحقق من PDF وروابط الفصول، واجتياز Hugo وSite Quality، ثم اختبار الصفحة والملف على النطاق الحي.
- يظل القارئ مخفياً افتراضياً ولا يبدأ تحميل PDF.js أو PDF قبل ضغط «اقرأ الكتاب». يظهر زر تنزيل واحد وفق `allow_download` ويظهر زر القراءة وفق `allow_embed`.
