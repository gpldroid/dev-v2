# Larache Web Dev

الموقع الرسمي: https://larache.xyz — المستودع: https://github.com/gpldroid/dev-v2.

موقع عربي ثابت متعدد الصفحات، مبني باستخدام HTML5 وCSS3 وVanilla JavaScript دون إطار عمل أو مدير حزم. الواجهة RTL والهوية البصرية فحمية وبرتقالية محمرة وفضية. GitHub Pages هو أصل الملفات الثابتة، وCloudflare Worker طبقة HTTP أمامية لترويسات الأمان فقط.

## أقسام الموقع

- **الرئيسية:** مدخل إلى الخدمات والمنصات ومركز المعرفة.
- **الخدمات:** ست مجموعات: تطوير المواقع، المتاجر الإلكترونية، إدارة المحتوى، الاستضافة والدومينات، SEO والتحليلات، الأمان والصيانة.
- **المنصات:** WordPress، Blogger، PHP/MySQL، Cloudflare، GitHub Pages، Hosting/DNS، SSL/TLS، Search Console/Analytics.
- **الأدلة:** مكتبة مقالات عملية مرتبطة بالخدمات والمنصات.
- **الصفحات المساندة:** طريقة العمل والأسعار والأسئلة والتواصل والسياسات ودليل العميل.

## البنية

- `docs/demos/`: أرشيف نصي لتجارب واجهات مستقلة غير منشورة ضمن الموقع.

- assets/css/style.css: الأنماط المشتركة ومتغيرات الهوية والتجاوب.
- assets/js/app.js: التنقل والتفاعلات ونموذج التواصل.
- assets/js/consent.js: واجهة تفضيلات ملفات الارتباط.
- ملفات HTML في جذر الموقع.
- sitemap.xml وrobots.txt: ملفات محركات البحث.
- .github/scripts/validate_site.py: فحص HTML والروابط وSEO وPWA وsitemap.
- .github/workflows/site-quality.yml: فحوص GitHub Actions.
- cloudflare/security-headers-worker.js: مصدر طبقة ترويسات الأمان أمام GitHub Pages.
- cloudflare/deploy-worker.sh: نشر Worker عبر Cloudflare API دون Wrangler.
- cloudflare/response-header-transform-rule.json: نسخة قابلة للمراجعة من قاعدة الترويسات الثابتة.

## تشغيل محلي

لا حاجة إلى تثبيت حزم. يتطلب التشغيل Python 3:

```bash
python3 -m http.server 8000
```

ثم افتح http://localhost:8000.

## فحوص ما قبل الدمج

```bash
python3 .github/scripts/validate_site.py
node --check assets/js/app.js
node --check assets/js/consent.js
```

تأكد أيضاً من فتح الصفحات الجديدة على الهاتف والحاسوب، واختبر النماذج وروابط الاتصال وملفات CSS/JS. GitHub Actions يشغل فحوص الجودة عند Pull Request إلى main.

## قواعد المحتوى وSEO

1. صفحة واحدة لكل هدف واضح؛ لا تنشئ صفحات متشابهة لمجرد اختلاف كلمة مفتاحية.
2. اكتب محتوى أصلياً يجيب عن سؤال محدد، مع خطوات وحدود وأمثلة عملية عند توفرها.
3. اربط كل دليل بصفحات الخدمة أو المنصة المناسبة.
4. حافظ على عنوان فريد ووصف موجز وcanonical صحيح لكل صفحة.
5. أضف الصفحات القابلة للفهرسة إلى sitemap.xml وخريطة الموقع المرئية.
6. استخدم البيانات المنظمة فقط عندما تطابق المحتوى الظاهر في الصفحة.
7. لا تَعِد بترتيب بحث أو زيارات أو حماية مطلقة.
8. راجع معلومات الأسعار والتراخيص والخدمات الخارجية قبل نشرها.

## مكتبة المقالات

- `/blog/` مكتبة قابلة للبحث والتصفية حسب 15 تصنيفاً.
- 46 صفحة مقال مستقلة داخل `blog/articles/`، ولكل مقال غلاف SVG أصلي مستقل بنسبة 16:9 ومقاس 1200×675، مع بيانات Article وcanonical وOpen Graph.
- بطاقات الصفحة الرئيسية ومكتبة المقالات تستخدم صورة المقال نفسه، ولا تعتمد على غلاف تصنيفي عام.
- توحيد Header وMobile Menu وFooter وMobile Tab Bar على جميع صفحات الموقع، مع ستة عناصر ثابتة في شريط الهاتف.
- اعتماد خط Tajawal وحده للعربية، مع مقياس أحجام واستطالات سطرية وألوان ومسافات مشتركة في `assets/css/style.css`.
- اسم الكاتب التحريري: عماد لمراني. ينبغي اعتماد المراجعة النهائية للمحتوى من المؤلف قبل اعتبار المقالات مراجعة بشرية نهائية.

## الاكتشاف والظهور في محركات الإجابة

- `llms.txt`: فهرس موجز يعرّف بالموقع ويوجه أنظمة الإجابة إلى الصفحات المرجعية.
- `docs/AI_VISIBILITY_PLAN.md`: خطة تحرير وانتشار وقياس لمدة 90 يوماً؛ لا تعد بظهور أو ترتيب مضمون.
- صفحات الخدمات الأساسية تتضمن بيانات منظمة من نوع `Service` مرتبطة بكيان النشاط في الصفحة الرئيسية.

## سير العمل

استخدم فرعاً مستقلاً لكل مجموعة تغييرات، ثم افتح Pull Request إلى main. لا تدفع مباشرة إلى الفرع الرئيسي. بعد الدمج، تحقق من Site Quality checks ومن GitHub Pages deployment، ثم اختبر النطاق https://larache.xyz.

## النشر والاستضافة

- نشر الملفات الثابتة عبر **GitHub Pages** من الفرع `main`، مع النطاق المخصص `larache.xyz` المحفوظ في `CNAME`.
- يمر مرور HTTP العام عبر Cloudflare DNS Proxy وWorker `larache-security-headers` لإضافة ترويسات الأمان ثم تمرير الطلب إلى GitHub Pages. هذا ليس Cloudflare Pages ولا ينقل ملفات الموقع إلى Cloudflare.
- سجلات الويب فقط (A للنطاق الجذري وCNAME لـ www) مفعّلة عبر Proxy؛ سجلات البريد وDKIM وSPF وDMARC وسجلات التحقق تبقى DNS-only.
- صفحات Cloudflare الموجودة ضمن المنصات والأدلة والمقالات محتوى تعليمي مستقل عن طبقة Proxy.
- بعد كل دمج، راجع `Site quality checks` و`pages build and deployment` في GitHub Actions، ثم اختبر النطاق الحي.

## روابط المشروع

- CHANGELOG.md
- CONTRIBUTING.md
- docs/PROJECT_CONTEXT.md
- docs/SECURITY_HEADERS_DEPLOYMENT.md
- docs/AI_VISIBILITY_PLAN.md

© 2026 Larache Web Dev.
