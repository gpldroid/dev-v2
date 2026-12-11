# إعداد لوحة إدارة Larache Web Dev

## مكونات لوحة الإدارة

- `/admin/`: محرر Sveltia CMS لإدارة محتوى Hugo في GitHub. تُدار مجموعات المقالات والأدلة والخدمات والمنصات والصفحات من `static/admin/config.yml`.
- `/admin/portal.html`: بوابة عربية لتسجيل الدخول عبر Supabase Auth، والتحقق من العضوية في `admin_members`، وقراءة سجل النشاط من `admin_activity`.
- `supabase/migrations/202612110001_admin_dashboard.sql`: تعريف الجداول وسياسات RLS.
- ملفات المحتوى تبقى Markdown في GitHub؛ لا نخزن المقالات في Supabase حتى لا يصبح للمحتوى مصدران متعارضان.

## فصل صلاحيات الدخول

Sveltia CMS لا يستخدم Supabase كـ Git backend أو كموفر تسجيل دخول مباشر. لذلك يوجد مساران مستقلان:

1. بوابة الإدارة تستخدم Supabase Auth وتتحقق من قائمة الأعضاء.
2. محرر المحتوى يستخدم GitHub token، ويطلبه من المسؤول داخل واجهة Sveltia. تسجيل الدخول إلى Supabase لا يمنح صلاحية GitHub تلقائياً.

لا توجد خدمة Cloudflare أو Worker مطلوبة لتشغيل المشروع أو لوحة الإدارة. لا تضع GitHub PAT أو أي مفتاح سري داخل ملفات الموقع أو المستودع.

## 1. إعداد Supabase

تم ربط البوابة بالمشروع الحالي عبر `static/admin/supabase-config.js`، كما تم تطبيق migration وإنشاء عضوية المالك الأولية. لا تستبدل بيانات الاتصال ما دامت تشير إلى مشروع Supabase المقصود.

لإضافة مسؤول آخر:

1. أنشئ المستخدم من Supabase Dashboard > Authentication > Users.
2. انسخ UUID للمستخدم.
3. أضف العضوية من SQL Editor مع اختيار أقل دور مناسب:

```sql
insert into public.admin_members (user_id, role)
values ('USER-UUID-HERE', 'editor')
on conflict (user_id) do update set role = excluded.role;
```

الأدوار المتاحة: `owner` و`admin` و`editor` و`viewer`. لا تمنح دور `owner` إلا عند الحاجة. لا تفعّل التسجيل العام لمجرد إضافة أعضاء الفريق.

مفتاح Publishable الموجود في ملف الإعداد مصمم للاستخدام في المتصفح مع RLS. **لا تضع أبداً** مفتاح `sb_secret_...` أو `service_role` في JavaScript أو HTML أو مستودع عام.

## 2. إعداد محرر Hugo

1. افتح `/admin/` بعد نشر الموقع.
2. اختر Sign in with Token في Sveltia.
3. أنشئ GitHub Personal Access Token محدوداً للمستودع `gpldroid/dev-v2` بصلاحية Contents: Read and write، وMetadata: Read-only.
4. ألصق الرمز في شاشة Sveltia فقط؛ لا تحفظه في `config.yml` أو المستودع.
5. الإعداد الحالي يكتب إلى فرع `refactor/hugo-foundation` حتى اعتماد ترحيل Hugo. بعد دمج الترحيل إلى `main`، حدّث `backend.branch` إلى `main` في تغيير مستقل.

## 3. سير العمل

1. سجّل الدخول إلى `/admin/portal.html` عبر Supabase.
2. افتح محرر Hugo من بطاقة Content Studio؛ سيطلب GitHub token بشكل منفصل.
3. أنشئ أو عدّل المحتوى من المجموعات. حافظ على حقل `url` للصفحات المنشورة، خصوصاً المسارات المنتهية بـ `.html`.
4. استخدم Editorial Workflow لمراجعة التغييرات.
5. تحقق من GitHub Actions ونتيجة بناء Hugo قبل دمج أي تغيير.

## 4. حدود النسخة الحالية

- بوابة Supabase تسجل الدخول وتقرأ سجل النشاط، لكنها لا تتحكم في جلسة GitHub داخل Sveltia.
- محتوى الموقع يبقى في ملفات Markdown داخل GitHub؛ Supabase مخصص لهوية مشرفي البوابة وسجل نشاطها.
- أرقام المقالات المعروضة في البوابة أرقام ثابتة من مرحلة الترحيل، وليست استعلاماً حياً من GitHub.
- لا تصبح مسارات الإدارة متاحة على النطاق العام إلا بعد نشر نسخة Hugo.
