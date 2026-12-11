# سجل العمل — Worklog

**المشروع:** Larache Web Dev  
**المستودع:** `gpldroid/dev-v2`  
**آخر تحديث:** 2026-12-11

يسجل هذا الملف القرارات والتنفيذ والتحقق وما بقي مفتوحاً. التواريخ أدناه هي تواريخ الأحداث المسجلة في GitHub وسياق المشروع.

## 2026-12-07 إلى 2026-12-10 — الموقع والمحتوى

- تنظيم الموقع كتجربة متعددة الصفحات، وتحسين التنقل وتجربة الهاتف.
- إنشاء مكتبة المقالات والأدلة وصفحات الخدمات والمنصات.
- توحيد الهوية البصرية والخط العربي والأغلفة المتجهية للمقالات.
- تحسين canonical وOpen Graph وsitemap وبيانات JSON-LD.
- إضافة فحوص الجودة والروابط وSEO وPWA.
- أرشفة التجارب غير المنشورة في `docs/demos/`.

## 2026-12-11 — ترحيل Hugo (PR #43)

- ترحيل الموقع إلى Hugo.
- الحفاظ على المقالات الـ47 والمسارات القديمة `.html`.
- تحديث وصف المشروع ومسار التحقق ليتوافقا مع البنية الجديدة.
- الحالة: مدمج في `main`.

## 2026-12-11 — إزالة التكامل التشغيلي غير المعتمد

أزيلت ملفات تكامل Worker والنشر والفحوص التشغيلية، ومنها:
- `.github/scripts/check_security_worker.py`
- `cloudflare/deploy-worker.sh`
- `cloudflare/response-header-transform-rule.json`
- `cloudflare/security-headers-worker.js`
- `cloudflare/worker-routes.json`

وأزيلت اختبارات Worker من workflow الجودة. بقيت المقالات والأدلة التي تتناول Cloudflare كمحتوى تحريري مستقل. لا تعتمد على وثائق تاريخية تصف Worker كجزء من التشغيل الحالي.

## 2026-12-11 — بوابة الإدارة وSupabase (PR #45)

أضيفت الملفات الأساسية:
- `static/admin/config.yml`: إعداد Sveltia CMS ومجموعات المحتوى.
- `static/admin/index.html`: نقطة دخول محرر المحتوى.
- `static/admin/portal.html` و`portal.css` و`portal.js`: بوابة الإدارة.
- `static/admin/supabase-config.js`: URL ومفتاح Publishable للواجهة.
- `supabase/migrations/20261211023013_admin_dashboard_setup.sql`: جداول الإدارة وسياسات RLS.
- `docs/ADMIN_SETUP.md`: دليل الإعداد.

قرارات التنفيذ:
- ملفات Markdown في GitHub هي مصدر المحتوى؛ لا توجد مزامنة مقالات إلى Supabase.
- Supabase مسؤول عن هوية أعضاء البوابة وسجل نشاطها.
- Sveltia CMS يستخدم GitHub PAT مستقلاً عن جلسة Supabase.
- لا تحفظ service_role أو GitHub PAT أو كلمة مرور في ملفات المستودع.

تم التحقق من وجود Auth user والعضوية الأولية بدور `owner` وفق سجل العمل. لم يتم اختبار تسجيل الدخول الفعلي بكلمة مرور المستخدم من المتصفح في هذه المراجعة.

## 2026-12-11 — نشر Hugo إلى GitHub Pages (PR #46)

- إضافة `.github/workflows/hugo-build.yml`.
- تثبيت Hugo Extended، بناء `public/`، تشغيل `validate_hugo_output.py`، ثم رفع Pages artifact.
- النشر إلى Pages عند push على `main`.
- الحالة: PR مدمج.

## 2026-12-11 — إصلاح تضمين ملفات الإدارة (PR #47)

- إضافة خطوة بعد بناء Hugo لنسخ `static/admin/.` إلى `public/admin/`.
- دمج PR #47.
- commit الدمج: `e17f388cc052cd17d8fcbdc95268a0f5657ce8ce`.
- تشغيل workflow رقم 167، ID `48701326707` اكتمل بنجاح.
- نجاح build وvalidation وupload artifact وdeploy.
- فحص artifact رقم `16481082737` والتأكد من وجود `admin/portal.html` و`admin/index.html` وبقية الملفات.

## 2026-12-11 — بلاغ 404 لمسار لوحة الإدارة (تم حله)

أبلغ مالك الموقع أن:
- الصفحة الرئيسية `https://larache.xyz/` تعمل.
- `https://larache.xyz/admin/portal.html` يعرض صفحة 404 المخصصة للموقع باللغة العربية.

الاستنتاج المحدود:
- المشكلة محصورة بحسب البلاغ في مسار لوحة الإدارة وليست عطل الصفحة الرئيسية.
- وجود الملف في الفرع وداخل artifact، ونجاح deployment job، لا يثبتان أن المسار الحي يقدم الملف.
- لم يكن فحص النشر السابق يتضمن اختبار HTTP للمسارات الحية؛ أضيف هذا الاختبار في PR #49 وأكد نجاح المسارات بعد إعادة النشر.
- لم يتم إثبات أن المشكلة من Supabase؛ طلب 404 يعني أن اختبار واجهة المصادقة لم يبدأ بعد.

الخطوة التشخيصية التي طُلبت ولم تسجل نتيجتها بعد:
- حُسمت المشكلة بفحص HTTP بعد النشر؛ المسارات الخمسة تعمل الآن.

## نقاط التسليم وقت بلاغ 404 (سجل تاريخي)

1. ابدأ من أحدث `main`.
2. اختبر `/admin/index.html` و`/admin/` و`/admin/portal.html` كلّاً على حدة، وسجل النتيجة.
3. افحص deployment الحالي وملفات Pages المنشورة قبل تغيير الكود.
4. لا تكرر نسخ ملفات الإدارة إلى `public/admin`؛ هذه الخطوة موجودة بالفعل.
5. لا تغيّر DNS أو إعدادات النطاق دون دليل.
6. أصلح السبب الجذري بفرع مستقل وPR، ثم تحقق من النشر والمسارات الحية.
7. بعد اختفاء 404 اختبر تسجيل دخول Supabase بواسطة مالك الحساب، ثم محرر Sveltia باستخدام GitHub PAT منفصل.
8. حدّث `PROJECT_STATUS.md` و`CHANGELOG.md` بهذا الدليل بعد كل تقدم مؤكد.

## فحوصات التنفيذ

```bash
hugo --minify --destination public
mkdir -p public/admin
cp -a static/admin/. public/admin/
python .github/scripts/validate_hugo_output.py
node --check static/admin/portal.js
node --check static/admin/supabase-config.js
```

ثم تحقق من:
- `public/admin/portal.html`
- `public/admin/index.html`
- `public/admin/portal.css`
- `public/admin/portal.js`
- `public/admin/supabase-config.js`
- نتائج GitHub Actions ونشر Pages
- استجابة الروابط على النطاق الحي

**آخر حالة مؤكدة:** PR #49 مدمج، وفحص HTTP بعد النشر رقم 171 نجح للمسارات الخمسة؛ المتبقي هو اختبار بيانات اعتماد المالك وGitHub PAT من متصفحه.


## 2026-12-11 — إصلاح إتاحة الإدارة والتحقق الحي (PR #49)

- إضافة تحقق Hugo إلزامي من وجود ملفات `/admin/` الأساسية وفحص روابط البوابة الداخلية.
- إضافة فحص HTTP بعد نشر GitHub Pages، مع query فريد مرتبط بالـcommit لمنع الاعتماد على استجابة مخبأة.
- دمج PR #49 في `main`؛ commit الدمج `7e7034850e155cb764508b53332eb9ef172748db`.
- workflow run #171، ID `48705475068` اكتمل بنجاح.
- نجح فحص النشر الحي لكل من `/admin/portal.html` و`/admin/index.html` و`/admin/portal.css` و`/admin/portal.js` و`/admin/supabase-config.js` على `https://larache.xyz`.
- تم فحص مشروع Supabase `snkvsoevpqwmoflplhzh` وتأكدت حالة `ACTIVE_HEALTHY`، وجود جدولي الإدارة مع RLS، ووجود عضوية واحدة بدور `owner` مرتبطة بمستخدم Auth مؤكد البريد.
- تم التحقق من أن مفتاح Publishable في `static/admin/supabase-config.js` يطابق مفتاح المشروع النشط.
- لم يتم تسجيل دخول فعلي بكلمة مرور المالك، ولم يتم اختبار GitHub PAT داخل Sveltia؛ يجب على المالك إكمالهما من متصفحه دون مشاركة أسرار الدخول.

## نقاط التسليم الحالية

1. افتح `https://larache.xyz/admin/portal.html` وسجل الدخول بحساب Supabase المالك.
2. بعد الدخول، تأكد من ظهور دور `owner` وسجل النشاط.
3. افتح محرر المحتوى من البوابة أو `https://larache.xyz/admin/`.
4. استخدم Fine-grained PAT للمستودع `gpldroid/dev-v2` بصلاحيات Contents وPull requests (Read and write) وMetadata (Read-only).
5. أنشئ مسودة اختبارية فقط، وتحقق من عمل Editorial Workflow دون نشرها قبل المراجعة.


## 2026-12-11 — تشديد صلاحيات Supabase وتوثيق migrations

- روجعت ACLs الفعلية لجداول `admin_members` و`admin_activity`؛ كانت أدوار anon تملك grants افتراضية رغم أن RLS لم تسمح لها بقراءة الصفوف.
- طُبقت migration `20261211032739_lock_down_admin_table_grants`: إزالة جميع صلاحيات anon وPUBLIC، وإعادة منح authenticated الحد الأدنى المطلوب فقط.
- طُبقت migration `20261211032755_restrict_rls_event_trigger_function`: سحب EXECUTE عن دالة `public.rls_auto_enable()` من anon وauthenticated وPUBLIC؛ event trigger `ensure_rls` بقي مفعلاً.
- أُعيد التحقق من ACLs: anon لا يستطيع قراءة أو إدخال بيانات الإدارة؛ authenticated يستطيع قراءة العضوية وقراءة/إدخال النشاط فقط.
- اختفى تحذيرا SECURITY DEFINER المتعلقان بـ `rls_auto_enable` من Supabase Security Advisor. بقي تحذير واحد: Leaked Password Protection غير مفعّل.
- وُحّدت أسماء ملفات migration في المستودع مع الإصدارات الفعلية المسجلة في Supabase.


## 2026-12-11 — دمج تشديد Supabase والتحقق النهائي (PR #51)

- دمج PR #51 في `main`؛ commit الدمج `41f4dd4a4ee52ef6213512b24c25baaf5a65c34e`.
- مزامنة ملفات migrations مع الإصدارات المسجلة فعلياً في مشروع Supabase.
- إعادة نشر GitHub Pages عبر run #177، ID `48706196515`؛ البناء والنشر وفحص HTTP للمسارات الإدارية اكتملت بنجاح.
- artifact `github-pages` رقم `16482879022`.
- بقيت خطوات تتطلب مالك الحساب: اختبار كلمة مرور Supabase، إنشاء/إدخال Fine-grained GitHub PAT في Sveltia، وتفعيل Leaked Password Protection من إعدادات Auth.


## 2026-12-11 — توحيد مسار الدخول وإزالة طلب GitHub Access Token

بلاغ المالك: مساران للدخول إلى الإدارة، حيث كان `/admin/` يفتح Sveltia CMS ويطلب لصق Access Token بدلاً من شاشة دخول Supabase.

التنفيذ على الفرع `fix/admin-single-entry`:
- استبدال `static/admin/index.html` بتحويل فوري (meta refresh + JavaScript) إلى `/admin/portal.html`.
- إزالة تحميل Sveltia CMS من نقطة الدخول العامة.
- إزالة بطاقة CMS التي كانت تعيد المستخدم إلى `/admin/`، واستبدالها برابط إلى مجلد المحتوى في GitHub.
- إزالة معالج نشاط CMS القديم من `portal.js`.
- تحديث فاحص Hugo ليفشل إذا لم يحوّل `admin/index.html` إلى بوابة Supabase أو إذا عاد تحميل Sveltia.
- تحديث فحص النشر للتحقق من أن كلا المسارين `/admin/` و`/admin/index.html` يعرضان التحويل إلى بوابة الدخول الموحدة.
- تحديث README وADMIN_SETUP وPROJECT_STATUS وCHANGELOG.

الهدف النهائي: يفتح كل من `https://larache.xyz/admin/` و`https://larache.xyz/admin/portal.html` شاشة Supabase نفسها، ولا يطلب الموقع لصق GitHub token. إدارة المحتوى مؤقتاً عبر GitHub مباشرة بعد تسجيل الدخول المعتاد إلى GitHub.

**الحالة:** التغييرات محفوظة في فرع إصلاح مستقل؛ يلزم تشغيل الفحوص ثم مراجعة PR ودمجه ونشره قبل اعتبار الإصلاح حياً.


## نتيجة توحيد الدخول — PR #53 (مكتمل)

- دُمج PR #53 في `main`: <https://github.com/gpldroid/dev-v2/pull/53>.
- commit الدمج: `dd82545284f9483351001a8963cc0d23e89db158`.
- GitHub Actions run #181، ID `48787313218`: <https://github.com/gpldroid/dev-v2/actions/runs/48787313218>.
- نجح Hugo build والتحقق من المسارات وSEO.
- نجح نشر GitHub Pages.
- نجح HTTP smoke test بعد النشر لمسارات الإدارة، بما فيها `/admin/` و`/admin/index.html` و`/admin/portal.html` وأصول CSS/JS.
- النتيجة: كلا المسارين القديمين يحوّلان الآن إلى بوابة Supabase الموحدة؛ شاشة لصق GitHub Access Token لم تعد جزءاً من نقطة دخول الإدارة.
- تحرير المحتوى يتم عبر مستودع GitHub مباشرة حتى اعتماد تدفق OAuth آمن إذا أُعيد CMS مستقبلاً.


## 2026-12-11 — مراجعة تشغيلية لإدارة الموقع

- فحص المستودع من آخر commit على `main` ومراجعة ملفات لوحة الإدارة وHugo وGitHub Actions وmigrations.
- إعادة التحقق من مشروع Supabase: الحالة `ACTIVE_HEALTHY`، وجدولا الإدارة مع RLS، وحسابا الإدارة مسجلان بدور `admin`.
- مراجعة سياسات RLS وACL الفعلية؛ لم تكن هناك حاجة إلى migration جديدة أو منح صلاحيات إضافية.
- فحص سجلات Auth خلال آخر 24 ساعة؛ رُصدت عمليات GitHub OAuth ناجحة. لا يعوّض ذلك اختبار المتصفح النهائي.
- رصد عيب واجهة: خطأ استعلام `admin_members` كان يعامل كأنه حساب غير مسجل، ما قد يؤدي إلى تسجيل خروج خاطئ. أُصلح الفصل بين خطأ قاعدة البيانات وغياب العضوية.
- رصد عيب عرض: أعداد المقالات والأقسام كانت مكتوبة يدوياً في HTML. أضيف مولّد إحصاءات من ملفات Markdown وفحص JSON داخل CI.
- إصلاح ترتيب سجل النشاط حتى يتم تسجيل حدث الدخول قبل إعادة تحميل القائمة.
- الحفاظ على Supabase Publishable key وRLS وملفات AdSense وSEO وGitHub Pages دون تغيير بيانات الاعتماد.
- أُنشئ فرع `fix/admin-portal-operational-accuracy` من `main` لإجراء التعديلات وفتح PR بعد اجتياز الفحوص.
- حدود التحقق: لا يمكن تنفيذ إدخال كلمة المرور أو اختبار callback من متصفح المالك داخل بيئة الأدوات؛ ولا يوجد GitHub App authenticator مستقل لإتاحة محرر محتوى مدمج حالياً.


## نتيجة دمج تحسينات لوحة الإدارة — PR #59

- دمج PR #59 في `main`: https://github.com/gpldroid/dev-v2/pull/59.
- commit الدمج: `d217136390c35a162d4c3f2050048eb098869656`.
- نجح GitHub Actions run #973 لفحوص الموقع وPython وJavaScript.
- نجح GitHub Actions run #194 لبناء Hugo والتحقق من المخرجات.
- بعد الدمج، نجح Pages run #195، بما في ذلك النشر وفحوص HTTP الحية لمسارات الإدارة وملف `/admin/site-stats.json`.
- لا تزال المصادقة النهائية تحتاج تجربة من متصفح المالك؛ لا يمكن للـCI إدخال كلمة المرور أو تأكيد تجربة المستخدم.


## 2026-12-11 — تنظيم بنية المستودع

- نقل صفحات HTML القديمة ونسخ ملفات الجذر العامة إلى `legacy/` مع الاحتفاظ بمساراتها النسبية داخل الأرشيف.
- أصبح `legacy/` مجموعة مرجعية لاختبارات regression؛ لم تُحذف صفحات أو مقالات.
- نقل ملف `llms.txt` إلى `static/llms.txt` ليكون ضمن Hugo/Pages output.
- أرشفة إعداد Sveltia CMS القديم في `docs/archive/` لأنه لم يعد جزءاً من مسار الإدارة النشط.
- تحديث فاحصي الموقع لقراءة صفحات legacy والتحقق من الملفات العامة من `static/`.
- توثيق الهيكل في `docs/REPOSITORY_STRUCTURE.md` وتحديث `README.md` و`PROJECT_CONTEXT.md` وخطة ترحيل Hugo.
- الحفاظ على `content/` و`layouts/` و`assets/` و`static/admin/` وmigrations وإعدادات النطاق دون تغيير وظيفي.


- اكتمل تنظيم المستودع عبر PR #62، ودمج في `main` بالالتزام `9ee429660833d56f5d113f256dae210b7c580114`.
- نجح فحص الجودة بعد الدمج (run #1005)، ونجح بناء Hugo والتحقق من المخرجات ونشر GitHub Pages (run #208، ID `48882808541`).
- نجح فحص HTTP بعد النشر لمسارات لوحة الإدارة؛ وضمن فاحص Hugo وجود `llms.txt` في المخرجات المنشورة.


## 2026-12-11 — روابط التواصل والتنقل وتحميل المقالات

- إضافة رابط Facebook إلى التذييل مع أيقونة Font Awesome بلون Facebook الأزرق الأصلي ورابط الملف الشخصي الذي حدده المستخدم.
- إضافة زري تنقل عائمين للانتقال إلى أعلى الصفحة وأسفلها، مع تسميات وصول ودعم reduced motion ومسافات آمنة على الهاتف.
- تفعيل Hugo pagination لمكتبة المقالات بواقع 8 مقالات في الصفحة.
- إضافة زر «تحميل المزيد» لتحميل الصفحة التالية وإلحاق المقالات دون إعادة تحميل الصفحة، مع رابط تنقل بديل عند تعطيل JavaScript.
- استخراج بطاقة المقال إلى partial مشترك لتوحيد عرض القوائم.
- فحوص الجودة وبناء Hugo نجحت في PR #63، ثم دُمجت التغييرات في main.


## 2026-12-11 — إصلاح ألوان أيقونات التواصل في Footer

- تحديد السبب الجذري: قواعد CSS العامة للتذييل وحالات hover وتأثيرات التوهج الذهبية كانت تتغلب على ألوان العلامات التجارية.
- إضافة فئات مستقلة لروابط Facebook وWhatsApp وGitHub والبريد الإلكتروني.
- فرض ألوان العلامات التجارية في الحالة العادية وHover وFocus مع إزالة التوهج والظل الذهبي عن الأيقونات فقط.
- الحفاظ على خلفية التذييل والحدود والهوية الذهبية العامة دون تغيير.
- التحقق المطلوب: بناء Hugo وفحوص CSS/HTML ثم اختبار حالات الأيقونات بعد النشر.


## 2026-12-11 — ضبط موضع أزرار التمرير وألوان أيقونات التذييل

- نقل مجموعة Scroll to Top/Bottom إلى الجهة اليمنى، مقابل زر WhatsApp العائم الموجود يسار الشاشة، مع ضبط موضعها على الشاشات الصغيرة.
- إزالة رابط WhatsApp من أيقونات التواصل داخل Footer مع الإبقاء على زر WhatsApp العائم.
- تشديد ألوان أيقونات Facebook وGitHub والبريد في Footer على مستوى الرابط ورمز Font Awesome نفسه، بما في ذلك `-webkit-text-fill-color` لمنع تأثيرات النص الذهبية الموروثة.
- الإبقاء على ألوان وروابط التواصل الأخرى وعدم تغيير هوية الموقع العامة.


## 2026-12-11 — مركز أدوات الويب (PR #66)

- إنشاء قسم Hugo مستقل على `/tools/` مع بحث فوري وفلاتر SEO والمطورين وBlogger.
- إضافة 12 صفحة أدوات عملية: Meta Generator، SERP Preview، Robots.txt، Sitemap XML، Schema JSON-LD، JSON Formatter، HTML Formatter، CSS Formatter، JavaScript Minifier، Word Counter، SEO Slug، وBlogger HTML Cleaner.
- المعالجة محلية في المتصفح ولا يتم إرسال مدخلات المستخدم إلى خادم خارجي.
- إضافة رابط مركز الأدوات إلى القائمة الرئيسية وقائمة الهاتف.
- تصحيح Hover أيقونة Facebook: أزرق في الحالة العادية وذهبي عند المرور أو التركيز.
- لم يتم تعديل إعدادات AdSense أو Search Console أو Analytics أو Supabase أو روابط المقالات الحالية.


## 2026-12-11 — تحسين مركز الأدوات وتبسيط الصفحة الرئيسية

- تم التحقق من أن PR #66 مدمج بالفعل في `main` وأن نشر Pages بعده نجح (run ID `48892051612`)، مع نجاح فحوص الجودة (run ID `48892051492`).
- أُنشئ فرع `feat/tools-quality-and-homepage-refresh` من أحدث `main` لتفادي قاعدة PR #67 القديمة والتعارضات مع تغييرات مركز الأدوات.
- إزالة شريط مؤشرات الخطوات الأربعة وقسم «طريقة العمل» وكتلة «لديك مشروع أو مشكلة تقنية؟» من الصفحة الرئيسية فقط؛ لم تُحذف الصفحات المستقلة أو مساحة AdSense أو بقية أقسام الصفحة.
- استبدال تصغير JavaScript القائم على Regex بمحرك Terser 5، واعتماد Prettier 3 لتنسيق HTML/CSS/JavaScript.
- إضافة تنزيل النتائج وإحصاء الحجم والحروف ورسائل حالة واضحة، وتحسين لوحة الأدوات وإمكانية الوصول والاستجابة للشاشات الصغيرة.
- لا تُرسل المدخلات إلى خدمة معالجة؛ مكتبات التنسيق تُحمّل من jsDelivr عند الاستخدام، ويحتاج تحميلها الأول إلى اتصال إنترنت.
- تحديث README وCHANGELOG وPROJECT_STATUS وخريطة بنية المستودع.
- الحالة عند كتابة هذا السجل: التغييرات على فرع مراجعة، وليست منشورة بعد. يلزم نجاح CI والدمج وفحص النشر الحي قبل اعتمادها.
