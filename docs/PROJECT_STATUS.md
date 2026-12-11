# حالة المشروع — Project Status

**آخر تحديث:** 2026-12-11 — مركز الأدوات وتحسينات الواجهة والصفحة الرئيسية مدمجة ومنشورة؛ GitHub Pages run `48893493132` وجميع اختبارات النشر الحي نجحت.  
**المستودع:** `gpldroid/dev-v2`  
**الفرع الأساسي:** `main`  
**النطاق:** <https://larache.xyz/>

هذا الملف هو المرجع التشغيلي للحالة الراهنة. تم التحقق من مخرجات البناء والاستجابة الحية بعد النشر، مع فصل ذلك عن اختبار بيانات اعتماد المستخدم.

## ملخص الحالة

| المجال | الحالة | التفاصيل |
|---|---|---|
| ترحيل الموقع إلى Hugo | مكتمل | PR #43 مدمج، مع الحفاظ على 47 مقالاً والمسارات القديمة. |
| بوابة الإدارة وSupabase | **منشورة ومحدثة** | معالجة أخطاء العضوية والجلسات محسّنة، وسجل النشاط يُحدّث بعد التسجيل، وإحصاءات المحتوى تُولّد من ملفات Markdown. PR #59 مدمج. |
| بناء ونشر GitHub Pages | **ناجح** | آخر نشر بعد تنظيم المستودع، run #208، اكتمل بنجاح مع فحوص البناء والنشر. |
| تضمين ملفات الإدارة في artifact | **تحقق + اختبار حي** | PR #47 وPR #49 مدمجان؛ ملفات الإدارة موجودة وتم التحقق من الاستجابة الحية. |
| الوصول الحي إلى بوابة الإدارة | **تم التحقق** | اختبار HTTP بعد النشر نجح للبوابة ونقطة التحويل وملفات CSS/JS وإعداد Supabase؛ إحصاءات المحتوى ضمن artifact. |
| إدارة المحتوى | **GitHub مباشرة** | لا يوجد محرر داخل اللوحة حالياً. أي محرر متكامل يتطلب GitHub App/OAuth موثوقاً وصلاحيات مستودع محددة؛ لم يُعد PAT إلى الواجهة. |
| Cloudflare ضمن التشغيل | غير مستخدم | تكامل Worker والنشر والفحوص التشغيلية أزيلت؛ مقالات Cloudflare محتوى فقط. |

## ما أُنجز

### ترحيل Hugo — PR #43
- نقل الموقع إلى Hugo.
- الحفاظ على المقالات الـ47 والمسارات العامة القديمة المنتهية بـ `.html`.
- إضافة فاحص مخرجات Hugo للمسارات وcanonical والروابط وsitemap.

### بوابة الإدارة — PR #45
- إنشاء بوابة `/admin/portal.html`.
- إضافة Sveltia CMS لإدارة ملفات Markdown عبر GitHub.
- إعداد Supabase Auth وجدولي `admin_members` و`admin_activity` وسياسات RLS.
- فصل اعتماد Supabase عن GitHub PAT الخاص بمحرر المحتوى.

### نشر GitHub Pages — PR #46
- إضافة workflow لبناء Hugo ورفع artifact ونشر Pages عند push إلى `main`.

### إصلاح تضمين ملفات الإدارة — PR #47
- إضافة خطوة نسخ `static/admin/.` إلى `public/admin/` بعد بناء Hugo.
- دمج التغيير في commit:
  `e17f388cc052cd17d8fcbdc95268a0f5657ce8ce`.

## سجل تحقق النشر الأخير

- PR #59 — تحسين موثوقية لوحة الإدارة والإحصاءات الحية: https://github.com/gpldroid/dev-v2/pull/59.
- Commit الدمج: `d217136390c35a162d4c3f2050048eb098869656`.
- GitHub Actions run #195، ID `48876452304`: https://github.com/gpldroid/dev-v2/actions/runs/48876452304 — Hugo build وvalidator ورفع artifact ونشر Pages واختبارات HTTP الحية اكتملت بنجاح.
- GitHub Actions run #974، ID `48876452251`: https://github.com/gpldroid/dev-v2/actions/runs/48876452251 — فحوص HTML/SEO وPython وJavaScript نجحت.
- أضيف `/admin/site-stats.json` إلى artifact، ونجح فحص HTTP بعد النشر لعلامة `articleCount`.
- لم تتغير migrations أو سياسات RLS أو مفاتيح Supabase أو إعدادات AdSense/SEO/Analytics في هذا الإصلاح.

- PR #53 — توحيد نقطة دخول الإدارة: <https://github.com/gpldroid/dev-v2/pull/53>.
- Commit الدمج: `dd82545284f9483351001a8963cc0d23e89db158`.
- GitHub Actions run #181، ID `48787313218`: <https://github.com/gpldroid/dev-v2/actions/runs/48787313218> — build وdeploy وHTTP smoke tests كلها نجحت.
- فحص النشر يؤكد أن `/admin/` و`/admin/index.html` يعرضان التحويل إلى `/admin/portal.html`، وأن بوابة الدخول وأصولها الأساسية متاحة.

- Workflow run ID: `48706196515` (run #177) بعد دمج PR #51.
- الرابط: <https://github.com/gpldroid/dev-v2/actions/runs/48706196515>
- الحالة: completed / success.
- نجحت مهام Build and validate وDeploy to GitHub Pages.
- artifact باسم `github-pages`، artifact ID `16482879022`.
- تم فحص الأرشيف ووجدت الملفات، ثم نجح فحص HTTP الحي بعلامات محتوى مميزة لهذه المسارات:
  - `admin/portal.html`
  - `admin/index.html`
  - `admin/config.yml`
  - `admin/portal.js`
  - `admin/portal.css`
  - `admin/supabase-config.js`

**نتيجة الفحص الحي:** استجاب كل من `/admin/portal.html` و`/admin/index.html` و`/admin/portal.css` و`/admin/portal.js` و`/admin/supabase-config.js` بنجاح من `https://larache.xyz` باستخدام query فريد للـdeployment. لذلك أُغلقت مشكلة 404. لا يثبت هذا الفحص نجاح إدخال كلمة مرور المستخدم أو GitHub PAT.

## العمل غير المنجز / المتبقي

### أولوية 1 — توحيد نقطة الدخول وتحسين تشغيل لوحة الإدارة (مكتمل عبر PR #53 وPR #59)
- [x] فحص ملفات الإدارة داخل Pages artifact.
- [x] إضافة تحقق بناء إلزامي لملفات البوابة والمحرر وملفات CSS/JS.
- [x] إضافة فحص HTTP بعد النشر مع cache-busting query.
- [x] التحقق الحي من ملفات الإدارة قبل التغيير.
- [x] جعل `/admin/` و`/admin/index.html` يحوّلان إلى `/admin/portal.html`.
- [x] إزالة واجهة Sveltia التي كانت تطلب GitHub Access Token من مسار الإدارة.
- [x] إضافة فحص build وHTTP للتحقق من التحويل الموحد.
- [x] دمج PR #53 في main.
- [x] نجاح GitHub Pages run #181 وفحوص المسارين `/admin/` و`/admin/index.html`.
- [x] دمج PR #59 وإصلاح التعامل مع أخطاء استعلام العضوية واستعادة الجلسة.
- [x] توليد أرقام المقالات وأقسام المحتوى آلياً والتحقق من endpoint بعد النشر.
- [x] نجاح Pages run #195 وفحوص HTTP بعد النشر.
- [x] دمج PR #49 ونشره بنجاح.
- [x] دمج PR #51 ونشر تحديثات migrations وصلاحيات Supabase؛ أعيد فحص المسارات بعد النشر في run #177.

لم تعد هناك حاجة لتغيير DNS أو إعدادات النطاق بناءً على الأدلة الحالية؛ فالمسارات الحية تستجيب الآن.

### أولوية 2 — اختبار المصادقة والأمان
- [x] التحقق من وجود حسابَي Auth المعتمدين وتسجيل عضويتهما بدور `admin`.
- [x] فحص سجلات Supabase؛ سجل Auth يحتوي على عمليات OAuth ناجحة خلال آخر 24 ساعة، لكن ذلك لا يعوّض اختبار المتصفح النهائي.
- [x] إصلاح سلوك الواجهة بحيث لا تعتبر فشل استعلام العضوية بسبب الشبكة/قاعدة البيانات دليلاً على أن المستخدم غير معتمد.
- [x] جعل سجل النشاط يُحدّث بعد تسجيل الدخول بدلاً من تحميله قبل إضافة حدث الدخول.
- [x] إزالة صلاحيات anon وPUBLIC عن جدولي الإدارة، وحصر صلاحيات authenticated في SELECT/INSERT اللازمة.
- [x] سحب EXECUTE من anon وauthenticated وPUBLIC عن دالة `public.rls_auto_enable()` مع بقاء event trigger فعالاً.
- [—] Leaked Password Protection غير متاحة ضمن الخطة المجانية الحالية؛ لا تُعد مانعاً لبقية العمل.
- [ ] اختبار تسجيل الدخول بكلمة مرور المالك من المتصفح بنفسه.
- [ ] التأكد من ظهور صلاحية `owner` وسجل النشاط بعد الدخول.
- [ ] عدم إرسال كلمة المرور أو مفاتيح سرية في المحادثة أو GitHub.

### أولوية 3 — إدارة المحتوى
- [x] إزالة Sveltia من نقطة الدخول العامة التي كانت تطلب لصق GitHub Access Token.
- [x] إبقاء إدارة ملفات Markdown في GitHub دون تخزين PAT في المتصفح أو Supabase.
- [ ] اعتماد GitHub App/OAuth authenticator مستقل إذا كان المطلوب محرراً مدمجاً داخل لوحة الموقع؛ يتطلب إعداد تطبيق GitHub وبيانات Client/Secret وredirect callback لدى مالك الحساب. لا يمكن إكمال هذا الربط بأمان دون هذه البيانات والإعدادات.

### أولوية 4 — تحسينات لاحقة
- [x] إضافة اختبار آلي صريح يتحقق من وجود `public/admin/portal.html` وملفات الإدارة الأساسية ضمن build.
- [x] إضافة اختبار روابط/ملفات الإدارة إلى `validate_hugo_output.py` حتى يفشل CI إذا غابت.
- [x] تحديث صفحات الحالة والتوثيق بنتيجة فحص النشر الحي.
- [ ] إجراء اختبار يدوي responsive للوحة على الهاتف والحاسوب.
- [x] إزالة الأرقام الثابتة وتوليد إحصاءات المقالات والأقسام من ملفات Markdown في كل بناء.
- [x] التحقق من JSON الإحصاءات ضمن فاحص مخرجات Hugo.
- [ ] اختبار واجهة الدخول وسجل النشاط يدوياً من متصفح المالك على الهاتف والحاسوب.

## طريقة استئناف العمل

1. ابدأ بآخر `main` ولا تعتمد على فرع توثيق قديم.
2. اقرأ هذا الملف ثم `docs/WORKLOG.md` و`docs/ADMIN_SETUP.md`.
3. اجمع أدلة الاستجابة الحية للمسارات قبل أي تعديل.
4. نفّذ إصلاحاً محدد السبب على فرع مستقل.
5. شغّل `hugo --minify --destination public`، وانسخ `static/admin/.` إلى `public/admin/`، ثم شغّل validator وفحوص JavaScript.
6. افتح PR وراجع Actions ثم اختبر المسارات الحية.
7. حدّث هذا الملف و`WORKLOG.md` و`CHANGELOG.md` بعد كل نتيجة مؤكدة.

## مراجع

- [PR #43 — Hugo migration](https://github.com/gpldroid/dev-v2/pull/43)
- [PR #45 — Supabase admin portal](https://github.com/gpldroid/dev-v2/pull/45)
- [PR #46 — GitHub Pages deployment](https://github.com/gpldroid/dev-v2/pull/46)
- [PR #47 — Admin files in Pages output](https://github.com/gpldroid/dev-v2/pull/47)
- [PR #49 — Admin route smoke tests](https://github.com/gpldroid/dev-v2/pull/49)
- [PR #50 — Admin verification docs](https://github.com/gpldroid/dev-v2/pull/50)
- [PR #51 — Supabase least-privilege grants and migration sync](https://github.com/gpldroid/dev-v2/pull/51)
- [آخر تشغيل موثق للنشر](https://github.com/gpldroid/dev-v2/actions/runs/48701326707)


## تنظيم المستودع — 2026-12-11

- [x] تجميع HTML التاريخي تحت `legacy/` مع الاحتفاظ بالملفات لاستخدامها في فحوص المسارات.
- [x] نقل ملفات الجذر العامة التاريخية إلى `legacy/root-public/`؛ ملفات الإنتاج الفعلية مصدرها `static/` أو مولد Hugo.
- [x] وضع `llms.txt` في `static/llms.txt` ليظهر في Pages artifact.
- [x] أرشفة إعداد Sveltia CMS غير النشط خارج `static/admin/`.
- [x] تحديث فاحصي الجودة والبناء وخريطة البنية.
- [x] نجاح فحوص Pull Request للبناء والجودة؛ تضمين `llms.txt` في مخرجات Hugo، ونجاح فحص HTTP الحي لمسارات الإدارة بعد النشر.
- [ ] يبقى اختبار تسجيل الدخول الفعلي بحساب المالك واختبار الواجهة responsive يدوياً مطلوباً؛ لا يُعد نجاح CI بديلاً عنهما. لم يُجرِ هذا التغيير اختباراً مستقلاً لطلب HTTP على `/llms.txt`.


## مركز الأدوات والواجهة الرئيسية — تحديث 2026-12-11

- [x] دمج مركز الأدوات `/tools/` عبر PR #66 (12 أداة) في `main`.
- [x] نجاح GitHub Actions: Site quality run `48892051492` وHugo/Pages deployment run `48892051612` بعد الدمج.
- [x] إنشاء فرع تحسين من أحدث `main` لمعالجة محركات تنسيق الأكواد وتجربة الاستخدام وإزالة الأقسام المحددة من الصفحة الرئيسية.
- [ ] اجتياز CI للفرع الجديد ومراجعة PR ثم دمجه.
- [ ] فحص مسارات `/tools/` والأدوات الاثنتي عشرة والصفحة الرئيسية بعد النشر الحي.

### معمارية الأدوات

- تنسيق HTML/CSS/JavaScript عبر Prettier 3، مع تحميل المحرك عند الحاجة.
- تصغير JavaScript عبر Terser بدلاً من Regex غير الآمن.
- نسخ وتنزيل النتائج، عداد أحرف/بايت، ورسائل حالة واضحة.
- المدخلات لا تغادر المتصفح؛ مكتبات التنسيق تُحمّل من jsDelivr عند الحاجة، لذلك يتطلب أول استخدام اتصالاً بالإنترنت.
- لا تغييرات على إعدادات Supabase أو RLS أو مفاتيحها أو AdSense أو Search Console أو Analytics أو روابط المقالات.

### الصفحة الرئيسية

أزيلت من `content/_index.md` فقط: مؤشرات الخطوات الأربعة، قسم «طريقة العمل»، وكتلة «لديك مشروع أو مشكلة تقنية؟». بقيت صفحة `/process.html` و`/pricing.html` و`/contact.html` وبقية أقسام الموقع ومساحة AdSense.


## نتيجة التنفيذ والنشر — PR #69 إلى #72

- [x] دمج PR #69: محركات Prettier/Terser، تحسينات UX، وتنظيف الصفحة الرئيسية.
- [x] دمج PR #70 و#71 و#72: اختبارات النشر الحي لمركز الأدوات والصفحة الرئيسية، مع تصحيح علامات الاختبار لتتوافق مع HTML minification وروابط التنقل المشتركة.
- [x] فحوص الجودة والبناء: نجاح Hugo، التحقق من المسارات وSEO، وفحص JavaScript.
- [x] نشر GitHub Pages: run `48893493132` اكتمل بنجاح.
- [x] اختبار HTTP بعد النشر: نجاح فحص الصفحة الرئيسية ووجود علامة AdSense ومكتبة المقالات، غياب أقسام الخطوات/طريقة العمل/CTA المحذوفة، عمل `/tools/`، وتوفر صفحات الأدوات الاثنتي عشرة.
- [x] الحفاظ على صفحات `/process.html` و`/pricing.html` و`/contact.html`، وروابط المقالات، وإعدادات AdSense وSearch Console وAnalytics وSupabase.

**Commit النشر الأخير:** `809bb02a2a86dd59a471f4d96e1297aaff4dcb9d`.


## توسيع مركز الأدوات — 2026-12-11 (مكتمل ومنشور)

- [x] إضافة خمس أدوات جديدة إلى المصدر: Open Graph/Twitter Cards، `.htaccess`، JSON ↔ CSV، FAQ Schema، وكثافة الكلمات المفتاحية.
- [x] رفع عدد الأدوات في صفحة المركز من 12 إلى 17 وتحديث البحث والتصنيفات.
- [x] توسيع Hugo output validator ليتحقق من 17 بطاقة و17 مساراً مستقلاً.
- [x] إضافة اختبارات نشر حي للمسارات الخمسة الجديدة.
- [x] اجتياز CI ودمج PR #74.
- [x] نجاح نشر GitHub Pages وفحوص HTTP الحية للمسارات الخمسة الجديدة؛ run `48893942344`.


**النتيجة النهائية:** مركز الأدوات يضم 17 أداة منشورة. آخر commit `72d28e3062d8241313c5db54d0d8a2ad86d5110c`، ونشر Pages وفحوص المسارات الحية اكتملت بنجاح في run `48893942344`.
