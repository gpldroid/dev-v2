# حالة المشروع — Project Status

**آخر تحديث:** 2026-12-11 — PR #53 مدمج ونشر Pages run #181 ناجح  
**المستودع:** `gpldroid/dev-v2`  
**الفرع الأساسي:** `main`  
**النطاق:** <https://larache.xyz/>

هذا الملف هو المرجع التشغيلي للحالة الراهنة. تم التحقق من مخرجات البناء والاستجابة الحية بعد النشر، مع فصل ذلك عن اختبار بيانات اعتماد المستخدم.

## ملخص الحالة

| المجال | الحالة | التفاصيل |
|---|---|---|
| ترحيل الموقع إلى Hugo | مكتمل | PR #43 مدمج، مع الحفاظ على 47 مقالاً والمسارات القديمة. |
| بوابة الإدارة وSupabase | **نقطة دخول موحدة ومنشورة** | `/admin/` يحوّل إلى بوابة Supabase؛ الجداول وRLS والعضوية مؤكدة. اختبار كلمة المرور من متصفح المالك ما زال مطلوباً. |
| بناء ونشر GitHub Pages | **ناجح** | PR #49 وPR #51 مدمجان؛ run #177 نجح مع فحص HTTP حي للمسارات. |
| تضمين ملفات الإدارة في artifact | **تحقق + اختبار حي** | PR #47 وPR #49 مدمجان؛ ملفات الإدارة موجودة وتم التحقق من الاستجابة الحية. |
| الوصول الحي إلى بوابة الإدارة | **تم التحقق** | اختبار HTTP بعد النشر نجح للمسارات الخمسة: البوابة، CMS، CSS، JavaScript، وإعداد Supabase. |
| إدارة المحتوى | **GitHub مباشرة** | أزيلت شاشة Sveltia التي تطلب لصق PAT؛ يفتح رابط إدارة المحتوى مستودع GitHub بعد تسجيل الدخول المعتاد. |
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

### أولوية 1 — توحيد نقطة دخول الإدارة (تم التنفيذ على فرع إصلاح؛ ينتظر الدمج)
- [x] فحص ملفات الإدارة داخل Pages artifact.
- [x] إضافة تحقق بناء إلزامي لملفات البوابة والمحرر وملفات CSS/JS.
- [x] إضافة فحص HTTP بعد النشر مع cache-busting query.
- [x] التحقق الحي من ملفات الإدارة قبل التغيير.
- [x] جعل `/admin/` و`/admin/index.html` يحوّلان إلى `/admin/portal.html`.
- [x] إزالة واجهة Sveltia التي كانت تطلب GitHub Access Token من مسار الإدارة.
- [x] إضافة فحص build وHTTP للتحقق من التحويل الموحد.
- [x] دمج PR #53 في main.
- [x] نجاح GitHub Pages run #181 وفحوص المسارين `/admin/` و`/admin/index.html`.
- [x] دمج PR #49 ونشره بنجاح.
- [x] دمج PR #51 ونشر تحديثات migrations وصلاحيات Supabase؛ أعيد فحص المسارات بعد النشر في run #177.

لم تعد هناك حاجة لتغيير DNS أو إعدادات النطاق بناءً على الأدلة الحالية؛ فالمسارات الحية تستجيب الآن.

### أولوية 2 — اختبار المصادقة والأمان
- [x] التحقق من وجود مستخدم Auth مؤكد مرتبط بدور `owner`.
- [x] إزالة صلاحيات anon وPUBLIC عن جدولي الإدارة، وحصر صلاحيات authenticated في SELECT/INSERT اللازمة.
- [x] سحب EXECUTE من anon وauthenticated وPUBLIC عن دالة `public.rls_auto_enable()` مع بقاء event trigger فعالاً.
- [ ] تفعيل Leaked Password Protection من إعدادات Supabase Auth (تنبيه أمني متبقٍ).
- [ ] اختبار تسجيل الدخول بكلمة مرور المالك من المتصفح بنفسه.
- [ ] التأكد من ظهور صلاحية `owner` وسجل النشاط بعد الدخول.
- [ ] عدم إرسال كلمة المرور أو مفاتيح سرية في المحادثة أو GitHub.

### أولوية 3 — اختبار محرر المحتوى
- [ ] فتح Sveltia CMS.
- [ ] اختبار GitHub Fine-grained PAT محدود للمستودع بصلاحيات Contents read/write وPull requests read/write وMetadata read-only.
- [ ] اختبار إنشاء مسودة فقط ثم مراجعة الملفات التي أنشأها المحرر.
- [ ] التأكد من Editorial Workflow ومن عدم كسر المسارات القديمة أو sitemap.
- [ ] عدم نشر تعديل محتوى تجريبي إلى الموقع العام دون مراجعة.

### أولوية 4 — تحسينات لاحقة
- [x] إضافة اختبار آلي صريح يتحقق من وجود `public/admin/portal.html` وملفات الإدارة الأساسية ضمن build.
- [x] إضافة اختبار روابط/ملفات الإدارة إلى `validate_hugo_output.py` حتى يفشل CI إذا غابت.
- [x] تحديث صفحات الحالة والتوثيق بنتيجة فحص النشر الحي.
- [ ] إجراء اختبار يدوي responsive للوحة على الهاتف والحاسوب.
- [ ] مراجعة قابلية تحديث إحصاءات المقالات الثابتة في واجهة البوابة مستقبلاً.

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
