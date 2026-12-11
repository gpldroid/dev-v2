# إعداد لوحة إدارة Larache Web Dev

## الحالة الحالية

تتكون الإدارة من واجهتين منفصلتين:

- `/admin/portal.html`: بوابة عربية لتسجيل الدخول عبر Supabase Auth والتحقق من العضوية في `admin_members` وقراءة سجل `admin_activity`.
- `/admin/`: محرر Sveltia CMS لإدارة محتوى Hugo في GitHub.

ملفات الواجهتين موجودة في `static/admin/`، ويقوم workflow بنسخها إلى `public/admin/` بعد بناء Hugo. في 2026-12-11 أضيف فحص بناء وفحص HTTP بعد النشر، ثم نجح النشر رقم 171 على commit `7e7034850e155cb764508b53332eb9ef172748db`. أكد الفحص الحي استجابة بوابة الإدارة ومحرر Sveltia وملفات CSS/JS على `https://larache.xyz`. لذلك تم حل مشكلة 404 لمسارات الإدارة على مستوى النشر. بقي اختبار تسجيل الدخول الفعلي بحساب المالك، واختبار GitHub PAT داخل Sveltia، وهما لا يمكن إكمالهما دون إدخال بيانات اعتماد المالك من متصفحه.

## فصل صلاحيات الدخول

Sveltia CMS لا يستخدم Supabase كـ Git backend أو كموفر تسجيل دخول مباشر. يوجد مساران مستقلان:

1. بوابة الإدارة تستخدم Supabase Auth وتتحقق من قائمة الأعضاء.
2. محرر المحتوى يستخدم GitHub Personal Access Token، ويطلبه داخل واجهة Sveltia.

تسجيل الدخول إلى Supabase لا يمنح صلاحية GitHub تلقائياً، وGitHub token لا يسجل الدخول إلى بوابة Supabase.

لا توجد خدمة Worker أو تكامل Cloudflare مطلوب لتشغيل الموقع أو لوحة الإدارة. مقالات Cloudflare الموجودة في الموقع محتوى تعليمي فقط.

## 1. إعداد Supabase

المشروع الحالي معرف في `static/admin/supabase-config.js`. تم تطبيق migration التالية:

- `supabase/migrations/20261211023013_admin_dashboard_setup.sql`
- `supabase/migrations/20261211032739_lock_down_admin_table_grants.sql`
- `supabase/migrations/20261211032755_restrict_rls_event_trigger_function.sql`

وتنشئ:
- `public.admin_members`: قائمة أعضاء الإدارة والأدوار.
- `public.admin_activity`: سجل نشاط البوابة.
- `private.is_larache_admin()`: دالة مساعدة لسياسات RLS ضمن schema غير مكشوفة.

تم التحقق من مشروع Supabase `cmshugo` بحالة `ACTIVE_HEALTHY`، ومن وجود migration الإدارة والجداول `admin_members` و`admin_activity` مع تفعيل RLS وسياسات القراءة/الإدخال المتوقعة. أُزيلت صلاحيات `anon` و`PUBLIC` على جدولي الإدارة، وأُبقيت لـ`authenticated` صلاحية القراءة على `admin_members` والقراءة/الإدخال على `admin_activity` فقط. كما أزيل تنفيذ دالة `public.rls_auto_enable()` من أدوار API العامة والمصادق عليها، مع بقاء حدث PostgreSQL مفعلاً. يوجد سجل عضوية واحد بدور `owner` مرتبط بمستخدم Auth مؤكد البريد. لم يُنفذ تسجيل دخول بكلمة مرور المالك؛ يجب أن ينفذه المالك من المتصفح دون مشاركة كلمة المرور في المحادثة أو المستودع. ما زال Supabase Security Advisor ينبه إلى أن Leaked Password Protection غير مفعّل؛ يمكن لمالك المشروع تفعيله من Authentication > Settings > Password Security.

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
3. أنشئ GitHub Personal Access Token محدوداً للمستودع `gpldroid/dev-v2` بصلاحية Contents: Read and write وPull requests: Read and write وMetadata: Read-only. صلاحية Pull requests مطلوبة لأن الإعداد يستخدم `publish_mode: editorial_workflow`.
4. ألصق الرمز في شاشة Sveltia فقط؛ لا تحفظه في `config.yml` أو المستودع.
5. الإعداد الحالي في `static/admin/config.yml` يستخدم GitHub backend والمستودع `gpldroid/dev-v2` والفرع `main`.

مرجع الصلاحيات: [Sveltia CMS — GitHub Backend](https://sveltiacms.app/docs/backends/github). لا تستخدم token واسع الصلاحيات إذا أمكن إنشاء Fine-grained PAT خاص بهذا المستودع فقط.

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
- يتضمن workflow الآن فحص HTTP بعد النشر لكل مسارات الإدارة الأساسية؛ يجب إبقاء هذا الاختبار مفعلاً وعدم اعتباره بديلاً عن اختبار المصادقة الفعلي.
- تم تأكيد وصول HTTP الحي إلى ملفات البوابة والمحرر بعد النشر، لكن لم يتم اختبار إدخال كلمة مرور المالك أو GitHub PAT من جلسة متصفح المالك.
- لا تُشارك كلمات المرور أو GitHub PAT أو مفاتيح Supabase السرية مع أي شخص أو في issue/commit.
