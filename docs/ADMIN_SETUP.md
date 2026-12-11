# إعداد لوحة إدارة Larache Web Dev

## ما الذي تمت إضافته؟

- `/admin/`: محرر Sveltia CMS لإدارة محتوى Hugo في GitHub. يحمل أحدث إصدار منشور من حزمة Sveltia CMS عبر CDN، وتُدار مجموعات المقالات والأدلة والخدمات والمنصات والصفحات من `static/admin/config.yml`.
- `/admin/portal.html`: بوابة إدارة عربية بواجهة داكنة، تسجيل دخول Supabase Auth، والتحقق من عضوية المستخدم في `admin_members`، وعرض سجل النشاط من `admin_activity`.
- `supabase/migrations/202612110001_admin_dashboard.sql`: جداول وصلاحيات وسياسات RLS.
- محرر Sveltia يحفظ ملفات Hugo في GitHub، ثم يقوم Hugo ببناء الموقع منها. لا تُخزّن المقالات في Supabase، لتجنب وجود مصدرين متعارضين للمحتوى.

## ملاحظة مهمة حول تسجيل الدخول

Sveltia CMS لا يدعم Supabase كـ Git backend أو كموفر تسجيل دخول مباشر. يدعم GitHub وGitLab وGitea/Forgejo. لذلك يوجد مساران منفصلان عمداً:

1. بوابة الإدارة تستخدم Supabase Auth وتتحقق من قائمة الأعضاء.
2. محرر المحتوى يستخدم GitHub token في هذه النسخة. لا يمنح تسجيل الدخول إلى Supabase صلاحية الكتابة في GitHub تلقائياً.

يمكن استبدال تسجيل الدخول بالرمز الشخصي لاحقاً بتدفق OAuth عبر GitHub App وSveltia CMS Authenticator على Cloudflare Workers. لا تضع GitHub PAT أو GitHub App secret في ملفات الموقع.

## 1. إعداد Supabase

1. أنشئ مشروعاً في [Supabase](https://supabase.com/dashboard) أو اختر المشروع الحالي.
2. افتح SQL Editor ونفّذ محتوى الملف `supabase/migrations/202612110001_admin_dashboard.sql`.
3. من Authentication > Users أنشئ مستخدم الإدارة الأول يدوياً. لا تفعّل التسجيل العام للمستخدمين.
4. انسخ UUID الخاص بالمستخدم من جدول المستخدمين، ثم نفّذ في SQL Editor (استبدل UUID بالقيمة الفعلية):

```sql
insert into public.admin_members (user_id, role)
values ('00000000-0000-0000-0000-000000000000', 'owner')
on conflict (user_id) do update set role = excluded.role;
```

5. أضف المستخدمين الآخرين من Authentication > Users ثم أدرج UUID لكل مستخدم في `admin_members` بدور `admin` أو `editor` أو `viewer`. لا تمنح دور owner إلا لمن يحتاج صلاحية مالك.
6. من Project Settings > API Keys انسخ Project URL ومفتاح Publishable (أو anon key القديم).
7. افتح `static/admin/supabase-config.js` واستبدل القيمتين:
   - `url`: رابط المشروع مثل `https://your-project-ref.supabase.co`
   - `publishableKey`: مفتاح `sb_publishable_...` أو مفتاح `anon` القديم.

مفتاح Publishable/anon مصمم للاستخدام في المتصفح بشرط تفعيل RLS. **لا تضع أبداً** مفتاح `sb_secret_...` أو `service_role` في ملف JavaScript أو HTML أو مستودع عام.

## 2. إعداد محرر Hugo

1. افتح `/admin/` بعد نشر فرع Hugo.
2. في صفحة تسجيل Sveltia اختر Sign in with Token.
3. أنشئ GitHub Personal Access Token محدوداً للمستودع `gpldroid/dev-v2` بصلاحية Contents: Read and write، مع Metadata: Read-only. لا تمنح صلاحيات أوسع من المطلوب.
4. ألصق الرمز في شاشة Sveltia؛ لا تحفظه في `config.yml` ولا في المستودع.
5. يعمل الإعداد الحالي على فرع `refactor/hugo-foundation` حتى تبقى التعديلات منفصلة عن الإنتاج. بعد اعتماد نقل Hugo إلى `main`، غيّر `backend.branch` في `static/admin/config.yml` إلى `main` في إصدار منفصل ومراجع.

### OAuth لاحقاً (اختياري)

لإدارة فريق لا يملك أفراده وصول GitHub، يمكن نشر [Sveltia CMS Authenticator](https://github.com/sveltia/sveltia-cms-auth) على Cloudflare Workers باستخدام GitHub App. يتطلب ذلك إنشاء GitHub App وإعداد أسرار Worker؛ هذه البيانات غير موجودة في المستودع ولا يمكن اختلاقها. بعد النشر يُضبط `base_url` في إعداد Sveltia وتُقيّد طرق الدخول على OAuth.

## 3. سير العمل

1. سجّل الدخول إلى `/admin/portal.html` عبر Supabase.
2. افتح محرر Hugo من بطاقة Content Studio. سيطلب GitHub token بشكل منفصل.
3. أنشئ أو عدّل المحتوى من المجموعات. احرص على إبقاء حقل `url` كما هو في الصفحات المنشورة، خصوصاً المسارات المنتهية بـ `.html`.
4. استخدم Editorial Workflow لمراجعة التغييرات قبل نشرها.
5. راجع GitHub Actions ونتيجة بناء Hugo قبل دمج التغييرات.

## 4. حدود النسخة الحالية

- بوابة Supabase تسجل الدخول وتقرأ سجل النشاط. لا تتحكم في جلسة GitHub داخل Sveltia ولا تستبدلها.
- محتوى الموقع يظل في ملفات Markdown داخل GitHub؛ Supabase مخصص لهوية مشرفي البوابة وسجل نشاطها في هذه المرحلة.
- أرقام المقالات المعروضة في البوابة تشير إلى ملفات الترحيل الحالية، وليست استعلاماً حياً من GitHub.
- يجب إكمال إعداد بيانات Supabase وإنشاء أول مستخدم قبل أن يصبح تسجيل الدخول فعالاً.
- يجب نشر فرع Hugo قبل أن تصبح مسارات الإدارة متاحة على النطاق العام.
