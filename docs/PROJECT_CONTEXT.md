# السياق التقني للمشروع — Project Context

> مرجع تسليم للمطور أو المساعد الذي سيكمل العمل لاحقاً. راجع الفرع `main` والملفات الفعلية قبل أي تعديل لأن هذا الملف وصف تشغيلي وقد يتغير المشروع بعد كتابته.

## تعريف المشروع

- الاسم: Larache Web Dev
- النطاق: https://larache.xyz
- المستودع: https://github.com/gpldroid/dev-v2
- الفرع الأساسي: `main`
- نوع النشر: GitHub Pages مع نطاق مخصص محفوظ في `CNAME`.
- طبيعة التطبيق: موقع ثابت متعدد الصفحات (HTML/CSS/Vanilla JavaScript).
- اللغة والاتجاه: العربية RTL.
- لا يوجد Node build pipeline أو `package.json` أو framework حالياً.

## هيكل الموقع

- `docs/demos/*.html.txt`: أرشيف نصي لتجارب HTML مستقلة غير منشورة؛ لا تُعامل هذه الملفات كصفحات للموقع ولا تُدرج في sitemap.

### صفحات المحتوى

| الملف | المسؤولية |
|---|---|
| `index.html` | الصفحة الرئيسية والتعريف بالمشروع |
| `services.html` | عرض الخدمات |
| `platforms.html` | المنصات والتقنيات |
| `process.html` | خطوات وطريقة العمل |
| `pricing.html` | معلومات الأسعار |
| `faq.html` | الأسئلة الشائعة |
| `contact.html` | معلومات ونموذج التواصل |
| `instructions.html` | دليل العميل |
| `privacy.html` | سياسة الخصوصية |
| `terms.html` | شروط الاستخدام |
| `sitemap.html` | خريطة صفحات HTML |
| `404.html` | صفحة غير موجود |

### الأصول والتهيئة

- `assets/css/style.css`: CSS المشترك، المتغيرات، layout، المكونات، الاستجابة، الحركة، وشريط الهاتف.
- `assets/js/app.js`: قائمة الهاتف، إغلاق القائمة بـ Escape والنقر خارجها، FAQ، نموذج التواصل إلى WhatsApp، شريط تقدم التمرير وأزراره، السنة الحالية، وتحديد الرابط النشط.
- `assets/js/consent.js`: إدارة واجهة موافقة ملفات الارتباط والتفضيلات.
- `assets/LARACHE LOGO.webp`: نسخة شعار ضمن assets.
- `LARACHE LOGO .png`: ملف الشعار الأصلي في جذر المستودع.
- `favicon.svg`: أيقونة الموقع، تحتوي على صورة الشعار.
- `manifest.webmanifest`: إعدادات PWA والأيقونة واللون.
- `robots.txt`: قواعد الزحف وإشارة sitemap.
- `sitemap.xml`: عناوين الصفحات الأساسية لمحركات البحث.
- `ads.txt`: ملف تصريح الناشر للإعلانات.
- `CNAME`: النطاق `larache.xyz`.

## الهوية والتصميم

الهوية المعتمدة داكنة وثابتة:
- خلفية الصفحة: `#050505`.
- خلفية البطاقة: `#101010`.
- خلفية بديلة: `#181818`.
- النص الأساسي: أبيض.
- النص الثانوي: أبيض مائل للرمادي.
- الذهبي الأساسي: `#d4af37`.
- ذهبي hover: `#f0cf65`.

توجد CSS custom properties في بداية `assets/css/style.css`. استخدمها بدلاً من إضافة ألوان عشوائية أو تكرار القيم. التصميم يتضمن بطاقات وظلالاً وتأثيرات 3D، Header sticky، قائمة هاتف، وTab Bar سفلي يظهر في الشاشات الأصغر من 900px تقريباً. توجد قواعد `prefers-reduced-motion` و`:focus-visible`.

## التنقل والروابط

التنقل الأساسي يربط الصفحات المستقلة. شريط الهاتف السفلي يحتوي خمس وجهات رئيسية: الرئيسية، الخدمات، المنصات، الأسعار، والتواصل. يحدد `app.js` الصفحة الحالية باستخدام `data-page` على روابط Tab Bar. عند إضافة صفحة:
1. أضف ملف HTML مع metadata وcanonical وmain واحد.
2. أضف الرابط إلى Header وMobile Navigation وFooter عند ملاءمته.
3. قرر إن كانت الصفحة ضمن Tab Bar؛ لا تزدحم الوجهات الخمس دون سبب.
4. حدّث `sitemap.html` و`sitemap.xml`.
5. افحص كل الروابط المحلية.

## سلوك JavaScript

- `app.js` ملف IIFE مع strict mode ويعمل على صفحات متعددة؛ معظم العناصر اختيارية لذلك يجب الحفاظ على safe guards.
- قائمة الهاتف تتعامل مع click وEscape والنقر خارج القائمة.
- FAQ يبدل class `.open` و`aria-expanded`.
- نموذج التواصل يمنع الإرسال الافتراضي ويفتح رسالة WhatsApp بعد التحقق من الاسم والرسالة.
- شريط التمرير يعتمد على وجود `#progress` ويضيف أزرار التمرير ديناميكياً.
- `consent.js` مستقل عن `app.js`؛ لا تنقل منطق الموافقة بين الملفين دون داعٍ.

## الإعلانات

توجد قواعد CSS في نهاية `style.css` تستهدف:
- `.ad-container` والعناصر الزائفة الخاصة بها.
- `.adsbygoogle` و`ins.adsbygoogle`.
- عنصر `iframe` داخل حاوية الإعلان.

تزيل هذه القواعد الخلفيات والحدود والإطارات والظلال، كما تزيل الحشو والزوايا المستديرة عن الحاوية وتحد عرض عناصر الإعلان إلى 100%. **قيد مهم:** إعلان Google داخل iframe عابر للنطاقات؛ لا يستطيع CSS الخاص بالموقع تغيير DOM أو الخلفية الداخلية للمحتوى الإعلاني. لا تضع `display:none` أو أبعاداً ثابتة عشوائية على وحدات AdSense لأن ذلك قد يمنع ظهور الإعلان أو يخالف متطلبات التخطيط.

## التحقق والجودة

### تحقق محلي

```bash
python3 .github/scripts/validate_site.py
node --check assets/js/app.js
node --check assets/js/consent.js
python3 -m http.server 8000
```

### سكربت التحقق

` .github/scripts/validate_site.py ` (المسار الفعلي دون المسافات) يقوم بـ:
- قراءة ملفات HTML في جذر المشروع.
- كشف IDs المكررة.
- التحقق من وجود عنصر `<main>` واحد.
- التحقق من `lang="ar"` و`dir="rtl"`.
- التحقق من canonical لكل صفحة باستثناء 404.
- فحص المراجع المحلية وروابط anchors.
- التحقق من JSON-LD.
- قراءة manifest والتحقق من وجود الأيقونات.
- تحليل sitemap.xml والتحقق من النطاق.
- التأكد من وجود sitemap declaration في robots.txt.

### GitHub Actions

- `.github/workflows/site-quality.yml`: يشغّل validator و`node --check` عند push إلى `main` والفروع ذات البادئات المحددة، وعند Pull Request إلى `main`، وكذلك يدوياً.
- `.github/workflows/create-initial-release.yml`: ينشئ release `v1.0.0` إذا لم يكن موجوداً بعد push إلى main.
- GitHub Pages build/deployment يدار عبر تكامل Pages في إعدادات المستودع؛ لا تفترض أن نجاح فحص الجودة يعني أن النشر الحي اكتمل. راجع صفحة Actions وDeployments.

## التشغيل المحلي

لا حاجة إلى تثبيت حزم. استخدم:

```bash
git clone https://github.com/gpldroid/dev-v2.git
cd dev-v2
python3 -m http.server 8000
```

ثم افتح `http://localhost:8000`.

## سجل تاريخي مختصر

- PR #7: إصلاح SEO وcanonical وروابط الموقع وإضافة فحوص الجودة وCI.
- PR #8: الهوية الفحمية والذهبية وإبقاء المظهر الداكن.
- PR #9: حذف زر تبديل المظهر وتحديث favicon وPWA theme color.
- PR #10: تحويل الموقع إلى تجربة متعددة الصفحات، إضافة صفحات المحتوى والتنقل السفلي للهاتف وتحسين CSS.
- PR #11: تحسين شفافية حاويات الإعلانات وإزالة الزخارف وتحسين الاستجابة.
- PR #12: إصلاح روابط sitemap.html لتتوافق مع الصفحات المستقلة.

## آخر حالة موثقة عند تحديث هذا الملف

- التاريخ: 2026-12-07.
- آخر commit موثق على main عند إعداد التوثيق: `e39cfbaab1d6a7963fbb08fe4c63681fd0bb2eb5`.
- فحوص Site quality checks لذلك التغيير ظهرت ناجحة.
- كان GitHub Pages build لا يزال قيد التنفيذ وقت آخر متابعة؛ تحقق من أحدث حالة في Actions قبل تأكيد النشر.
- راجع آخر commit على main قبل الاعتماد على هذا الـ SHA، لأن تحديثات التوثيق الحالية ستضيف commits جديدة.

## إرشادات للمهمة التالية

1. اسحب آخر `main` ولا تبدأ من SHA قديم.
2. حدد الملفات المتأثرة فقط، مع مراجعة الصفحات الأخرى التي تشارك CSS/JS.
3. نفذ التعديل في فرع مستقل.
4. حدّث sitemap والتنقل وSEO عند إضافة أو تغيير صفحة.
5. نفذ جميع فحوص الجودة وافحص الموقع يدوياً على الهاتف والحاسوب.
6. حدّث `CHANGELOG.md` وREADME وهذا الملف إذا تغيرت البنية أو طريقة التشغيل.
7. افتح Pull Request، وبعد الدمج تحقق من CI ثم من GitHub Pages deployment.


## خريطة المحتوى الحالية — 2026-12

### مجموعات الخدمات

- تطوير المواقع والواجهات: service-web-development.html.
- المتاجر الإلكترونية: service-ecommerce.html.
- إدارة المحتوى والمدونات: service-content-management.html.
- الاستضافة والدومينات وDNS: service-hosting-domains.html.
- SEO والتحليلات: service-seo-analytics.html.
- الأمان والصيانة: service-security-maintenance.html.

### صفحات المنصات والتقنيات

platform-wordpress.html, platform-woocommerce.html, platform-blogger.html, platform-php-mysql.html, platform-cloudflare.html, platform-github-pages.html, platform-hosting-dns.html, platform-ssl-tls.html, platform-seo-analytics.html.

### مركز الأدلة

مركز المعرفة: guides.html.
الأدلة: guide-business-website.html, guide-connect-domain-dns.html, guide-wordpress-performance.html, guide-wordpress-security.html, guide-blogger-domain.html, guide-blogger-seo.html, guide-woocommerce-store.html, guide-technical-seo.html, guide-sitemap-robots.html, guide-github-pages-domain.html, guide-cloudflare-cache.html.

جميع الصفحات الجديدة محفوظة في جذر الموقع للحفاظ على توافق المسارات المطلقة الحالية وفاحص HTML. يجب تحديث sitemap.xml وsitemap.html عند إضافة صفحة قابلة للفهرسة أو حذفها. لا تضف منصات جديدة إلا بعد التأكد من وجود خدمة فعلية ومحتوى متخصص حولها.

### نظام التصميم الموحد

- مصدر الخط العربي الوحيد هو Tajawal، ويُحمّل بالأوزان 400 و500 و600 و700 و800.
- لوحة الألوان المعتمدة: خلفيات فحمية، برتقالي محمر `#FF4B1F` للعناصر البارزة، فضي كرومي `#CBD1DA` للتفاصيل، ونص فاتح عالي التباين.
- ملف `assets/css/style.css` هو مصدر التصميم العام؛ لا تُنشأ أنظمة خطوط أو ألوان متنافسة داخل صفحات المقالات.
- الرأس والتذييل وقائمة الهاتف وشريط التنقل السفلي تستخدم بنية موحدة، وستة عناصر ثابتة لشريط الهاتف.
- أغلفة المقالات مستقلة داخل `assets/images/blog/articles/` بنسبة 16:9، وتستخدم في صفحة المقال والبطاقات وبيانات المشاركة.

### معايير التحرير

- صفحة واحدة لكل نية بحث متميزة، دون صفحات متطابقة تستهدف اختلافات لفظية فقط.
- توضيح ما تتضمنه الخدمة وما لا تتضمنه، ومتطلبات العميل والقيود العملية.
- ربط الأدلة بصفحات الخدمات والمنصات ذات الصلة، مع نصوص روابط وصفية.
- تجنب وعود ترتيب Google أو ضمان الزيارات أو الحماية المطلقة.
- لكل صفحة عنوان ووصف وcanonical وبيانات مشاركة ومحتوى ظاهر.
- فاحص الجودة يتحقق من العنوان والوصف وcanonical والروابط وJSON-LD وPWA، ويقارن صفحات HTML القابلة للفهرسة مع sitemap.
