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
- `layouts/`: قوالب Hugo والأجزاء المشتركة.
- `assets/`: CSS وJavaScript والصور والخطوط وأصول العلامة التجارية.
- `static/`: الملفات العامة التي تُنسخ كما هي إلى جذر النشر، وتشمل CNAME وrobots.txt وads.txt وfavicon وmanifest وllms.txt وملفات لوحة الإدارة.
- `legacy/`: لقطات HTML القديمة وملفات الجذر العامة. هذه الملفات ليست مصدر النشر؛ يحتفظ بها المشروع كمرجع تاريخي ومجموعة regression للتحقق من المسارات والمحتوى المحلي.
- `static/admin/`: بوابة الإدارة الموحدة وملفاتها فقط. لا يوجد محرر Sveltia نشط في نقطة الدخول.
- `supabase/migrations/`: migrations الخاصة بهوية أعضاء لوحة الإدارة وسجل نشاطها.
- `.github/scripts/`: فاحص مخرجات Hugo وفاحص جودة مصادر الموقع وتوليد إحصاءات لوحة الإدارة.
- `.github/workflows/`: بناء Hugo والنشر وفحوص الجودة.
- `docs/`: أدلة التشغيل والحالة وسجل العمل وخطط الصيانة.
- `docs/archive/`: إعدادات قديمة محفوظة وغير مستخدمة في الإنتاج.

راجع `docs/REPOSITORY_STRUCTURE.md` للخريطة التفصيلية.

## لوحة الإدارة

- المسار الوحيد لتسجيل الدخول: `/admin/portal.html`.
- `/admin/` و`/admin/index.html` يحوّلان إلى البوابة الموحدة.
- تسجيل الدخول عبر Supabase Auth باستخدام GitHub OAuth أو البريد وكلمة المرور.
- العضوية والصلاحيات في `public.admin_members` وسجل النشاط في `public.admin_activity`.
- إحصاءات المحتوى تُولّد من ملفات Markdown أثناء البناء.
- تحرير المحتوى يتم مباشرة عبر GitHub بعد تسجيل الدخول إلى GitHub؛ لا يُطلب لصق GitHub PAT في واجهة الموقع.
- لا يوجد محرر CMS مدمج نشط حالياً. ملف إعداد Sveltia القديم محفوظ في `docs/archive/` ولا يدخل في Pages artifact.

## قاعدة البيانات والأمان

- migrations في `supabase/migrations/`.
- مفتاح Supabase Publishable فقط موجود في إعداد الواجهة العامة مع سياسات RLS.
- لا تضع GitHub PAT أو كلمة مرور أو Supabase service_role/secret في HTML أو JavaScript أو commits.
- Leaked Password Protection غير متاحة ضمن خطة Supabase المجانية الحالية؛ لا تتطلب ترقية لإكمال بقية العمل.

## البناء والتحقق

```bash
hugo --minify --destination public
mkdir -p public/admin
cp -a static/admin/. public/admin/
python3 .github/scripts/generate_admin_stats.py
python3 .github/scripts/validate_hugo_output.py
python3 .github/scripts/validate_site.py
node --check assets/js/app.js
node --check assets/js/consent.js
node --check static/admin/portal.js
node --check static/admin/supabase-config.js
```

ملفات HTML المرجعية في `legacy/` تُستخدم لمقارنة المسارات القديمة مع مخرجات Hugo. لا تنقلها أو تحذفها دون تحديث الفاحصين وخريطة المسارات معاً.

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
- TOC في `layouts/_default/single.html` يظهر في المقالات، ويُملأ من عناوين H2/H3 الموجودة في `.article-page .content` بواسطة `assets/js/app.js`. هذا ضروري لأن المقالات التاريخية تستخدم HTML خاماً لا يلتقطه Goldmark TOC دائماً.
- معرّفات العناوين تُنشأ من النص Unicode (العربية والإنجليزية) وتُجعل فريدة دون تغيير permalinks المقالات.
- خط Tajawal في `layouts/partials/head.html` stylesheet متزامن مع `display=optional`؛ لا تعِد وضعه في media=print أو تفعيله لاحقاً من JavaScript حتى لا يحدث font swap/layout shift.
- فاحص `.github/scripts/validate_hugo_output.py` يتحقق من وجود حاوية TOC ومولدها وروابط الأدوات في القائمة.
- فاحص `.github/scripts/validate_site.py` يتسامح مع alias اسم الشعار التاريخي في legacy فقط، ويشير إلى `assets/brand/larache-logo-source.png` الحالي دون تغيير ملف العلامة.
