# إعداد لوحة إدارة Larache Web Dev

## نقطة الدخول الوحيدة

- افتح `https://larache.xyz/admin/`.
- يحوّل `/admin/` و`/admin/index.html` تلقائياً إلى `/admin/portal.html`.
- `/admin/portal.html` هي شاشة تسجيل الدخول الوحيدة وتعتمد Supabase Auth.
- لا ينبغي أن تظهر شاشة تطلب لصق GitHub Access Token عند فتح أي من مسارات الإدارة السابقة؛ أزيل Sveltia CMS من نقطة الدخول العامة لأنه كان ينشئ مسار مصادقة ثانياً مستقلاً.

## إعداد Supabase

المشروع الحالي معرف في `static/admin/supabase-config.js`. تم تطبيق migrations التالية:

- `supabase/migrations/20261211023013_admin_dashboard_setup.sql`
- `supabase/migrations/20261211032739_lock_down_admin_table_grants.sql`
- `supabase/migrations/20261211032755_restrict_rls_event_trigger_function.sql`

الجداول:
- `public.admin_members`: قائمة أعضاء الإدارة والأدوار.
- `public.admin_activity`: سجل نشاط البوابة.

تم التحقق من مشروع Supabase `snkvsoevpqwmoflplhzh` بحالة `ACTIVE_HEALTHY`، ومن تفعيل RLS وسياسات الجداول وصلاحياتها المقيدة. مفتاح Publishable فقط موجود في الواجهة. لا تضع مفتاح `service_role` أو `sb_secret_...` في JavaScript أو HTML.

لإضافة مسؤول:
1. أنشئ المستخدم من Supabase Dashboard > Authentication > Users.
2. انسخ UUID للمستخدم.
3. أضف العضوية من SQL Editor مع أقل دور مناسب:

```sql
insert into public.admin_members (user_id, role)
values ('USER-UUID-HERE', 'admin')
on conflict (user_id) do update set role = excluded.role;
```

الأدوار المدعومة: `owner` و`admin` و`editor` و`viewer`. لا تمنح `owner` إلا عند الضرورة.

## إدارة محتوى الموقع

المحتوى محفوظ في ملفات Markdown داخل GitHub، وليس في Supabase. بعد تسجيل الدخول إلى GitHub، افتح:
<https://github.com/gpldroid/dev-v2/tree/main/content>

يمكن تعديل الملفات عبر واجهة GitHub المعتادة مع الالتزام بمراجعة Pull Request وفحوص البناء قبل الدمج. لا تستخدم محرر Sveltia القديم ولا تلصق GitHub Personal Access Token في لوحة الموقع. إذا أُعيد اعتماد CMS مستقبلاً، فيجب ربطه بتدفق OAuth آمن وموحد قبل نشره، لا إعادة شاشة token كمسار دخول ثانٍ.

## حدود النسخة الحالية

- بوابة Supabase مسؤولة عن مصادقة مسؤول الموقع وعرض سجل النشاط.
- تحرير المحتوى يتم من GitHub مباشرة بعد تسجيل الدخول إلى GitHub.
- إحصاءات المقالات المعروضة في البوابة ثابتة وليست استعلاماً حياً من GitHub.
- لا تُشارك كلمات المرور أو رموز الاستعادة أو GitHub tokens أو مفاتيح Supabase السرية في المحادثة أو المستودع.
- يجب على مالك الحساب تفعيل Leaked Password Protection من Supabase Authentication > Settings > Password Security.
