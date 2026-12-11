# إعداد لوحة إدارة Larache Web Dev

## الحالة الحالية

تتكون الإدارة من واجهتين منفصلتين منشورتين ضمن ملفات الموقع:

- `/admin/portal.html`: بوابة عربية لتسجيل الدخول عبر Supabase Auth والتحقق من العضوية في `admin_members) وقراءة سجل `admin_activity`.
- `/admin/`: محرر Sveltia CMS لإدارة محتوى Hugo في GitHub.

ملفات الواجهتين موجودة في `static/admin/`، ويقوم workflow بنسخها إلى `public/admin/` بعد بناء Hugo. آخر artifact موثق احتوى ملفات الإدارة، ونجحت مهمة النشر، لكن الرابط الحي `https://larache.xyz/admin/portal.html` أبلغ عنه أنه يعرض صفحة 404 المخصصة للموقع. لذلك افصل بين وجود الملفات في المستودع/الحزمة وبين إتاحة المسار فعلياً على النطاق. راجع `docs/PROJECT_STATUS.md` قبل اعتبار الإدارة جاهزة.

## فصل صلاحيات الدخول

Sveltia CMS لا يستخدم Supabase كـ Git backend أو كموفر تسجيل دخول مباشر. يوجد مساران مستقلان:

1. بوابة الإدارة تستخدم Supabase Auth وتتحقق من قائمة الأعضاء.
2. محرر المحتوى يستخدم GitHub Personal Access Token، ويطلبه داخل واجهة Sveltia.

تسجيل الدخول إلى Supabase لا يمنح صلاحية GitHub تلقائياً، وGitHub token لا يسجل الدخول إلى بوابة Supabase.

لا توجد خدمة Worker أو تكامل Cloudflare مطلوب لتشغيل الموقع أو لوحة الإدارة. مقالات Cloudflare الموجودة في الموقع محتوى تعليمي فقط.

## 1. إعداد Supabase

المشروع الحالي معرف في `static/admin/supabase-config.js`. تم تطبيق migration التالية:

`supabase/migrations/202612110001_admin_dashboard.sql`

وتنشئ:
- `public.admin_members`: قائمة أعضاء الإدارة والأدوار.
- `public.admin_activity`: سجل نشاط البوابة.
- `private.is_larache_admin()`: دالة مساعدة لسياسات RLS ضمن schema غير مكشوفة.

تمت إضافة عضوية المالك الأولية للحساب الذي زود مالك المشروع UUID الخاص به. لم يُختبر تسجيل الدخول بكلمة مرور الحساب من خلال جلسة المستخدم؛ يجب أن ينفذ مالك الحساب الاختبار بنفسه دون مشاركة كلمة المرور في المحادثات أو المستودع.

لإضافة مسؤول آخر:

1. أنشئ المستخدم من Supabase Dashboard > Authentication > Users.
2. انسخ UUID للمستخدم.
3. أضف العضوية من SQL Editor مع اختيار أقل دور مناسب:

```sql
insert into public.admin_members (user_id, role)
values ('USER-UUID-HERE', 'editor')
on conflict (user_id) do update set role = excluded.role;
```

الأدوار: `owner` و`admin` و`editor` و`viewer`. لا تمنح `owner` إلا عند الضرورة. لا تفعّل التسجيل العام لمجرد إضافة أعضاء الفريق.

مفتاح Publishable الموجود في ملف الإعداد مصمم للاستخدام في المتصفح مع RLS. لا تضع أبداً مفتاح `sb_secret_...` أو `service_role` في JavaScript أو HTML أو مستودع عام.

## 2. إعداد محرر Hugo

1. افتح `/admin/` بعد التأكد من أن المسار متاح على النطاق.
2. اختر Sign in with Token في Sveltia.
3. أنشئ GitHub Personal Access Token محدوداً للمستودع `gpldroid/dev-v2` بصلاحية Contents: Read and write وMetadata: Read-only.
4. ألصق الرمز في شاشة Sveltia فقط؛ لا تحفظه في `config.yml` أو المستودع.
5. الإعداد الحالي في `static/admin/config.yml` يستخدم GitHub backend والمستودع `gpldroid/dev-v2` والفرع `main`.

## 3. سير العمل التحريري

1. افتح محرر Sveltia بعد نجاح الوصول إليه.
2. استخدم GitHub token داخل واجهة المحرر عند الطلب.
3. حرر المقالات أو الأدلة أو الخدمات أو المنصات أو الصفحات.
4. حافظ على قيمة `url` للمسارات المنشورة الحالية، خصوصاً المسارات القديمة المنتهية بـ `.html`.
5. لا تنشر مساراً مكرراً ولا تحذف ملفاً منشوراً دون مراجعة الروابط وsitemap.
6. راجع التغيير في GitHub ونتائج Actions قبل اعتماده.

## 4. حدود النسخة الحالية

- بوابة Supabase تسجل الدخول وتقرأ سجل النشاط، لكنها لا تتحكم في جلسة GitHub داخل Sveltia.
- محتوى الموقع يبقى في ملفات Markdown داخل GitHub؛ Supabase مخصص لهوية مشرفي البوابة وسجل نشاطها.
- أرقام المقالات المعروضة في البوابة ثابتة وليست استعلاماً حياً من GitHub.
- لا تعتبر نجاح CI أو وجود ملفات الإدارة في artifact دليلاً كافياً على عمل الروابط الحية.
- لم يتم تأكيد اختبار تسجيل الدخول الفعلي من المتصفح في هذه المراجعة.
- لا تُشارك كلمات المرور أو GitHub PAT أو مفاتيح Supabase السرية مع أي شخص أو في issue/commit.
