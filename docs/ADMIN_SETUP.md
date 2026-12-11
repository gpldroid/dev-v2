# إعداد لوحة إدارة Larache Web Dev

## نقطة الدخول الوحيدة

- افتح `https://larache.xyz/admin/`.
- يحوّل `/admin/` و`/admin/index.html` تلقائياً إلى `/admin/portal.html`.
- `/admin/portal.html` هي شاشة تسجيل الدخول الوحيدة وتعتمد Supabase Auth.
- لا ينبغي أن تظهر شاشة تطلب لصق GitHub Access Token عند فتح أي من مسارات الإدارة السابقة؛ أزيل Sveltia CMS من نقطة الدخول العامة لأنه كان ينشئ مسار مصادقة ثانياً مستقلاً.

## طرق تسجيل الدخول

تدعم البوابة طريقتين مستقلتين للمصادقة عبر Supabase Auth: GitHub OAuth والبريد الإلكتروني مع كلمة المرور. في الحالتين، لا تُمنح صلاحية الإدارة إلا بعد مطابقة UUID المستخدم مع `public.admin_members`.

1. في Supabase Dashboard > Authentication > Sign In / Providers > GitHub: فعّل المزود واحفظ GitHub Client ID وClient Secret.
2. في إعدادات GitHub OAuth App اجعل Homepage URL هو https://larache.xyz، واجعل Authorization callback URL هو https://snkvsoevpqwmoflplhzh.supabase.co/auth/v1/callback (عنوان callback الخاص بـ Supabase، وليس صفحة /admin/portal.html).
3. في Supabase Dashboard > Authentication > URL Configuration أضف https://larache.xyz/admin/portal.html إلى Redirect URLs.
4. بعد الموافقة لدى GitHub، تعود الجلسة إلى /admin/portal.html، ثم تتحقق البوابة من UUID المستخدم في public.admin_members. نجاح OAuth وحده لا يمنح صلاحية الإدارة.
5. إذا ظهر تنبيه بأن المستخدم غير مضاف إلى admin_members، فتحقق من UUID حساب GitHub الذي أنشأه Supabase وأضفه يدوياً بالدور المناسب. لا تستبدل فحص UUID بفحص البريد الإلكتروني وحده.

### تسجيل الدخول بالبريد الإلكتروني وكلمة المرور

1. في Supabase Dashboard > Authentication > Sign In / Providers، تأكد من تفعيل مزود Email.
2. أنشئ مستخدم البريد الإلكتروني من Authentication > Users، أو استخدم حساباً موجوداً سبق تعيين كلمة مرور له. شاشة البوابة لا تنشئ حسابات جديدة ولا تغيّر كلمات المرور.
3. إذا كان تأكيد البريد الإلكتروني مفعلاً، أكمل التحقق من عنوان البريد قبل تسجيل الدخول.
4. أضف UUID الخاص بهذا المستخدم إلى `public.admin_members` بالدور المناسب. لا تستخدم عنوان البريد وحده لمنح الصلاحيات.
5. سجّل الدخول من نموذج البريد الإلكتروني في `/admin/portal.html`. تستخدم البوابة `signInWithPassword`، ثم تنفذ فحص العضوية نفسه المستخدم بعد GitHub OAuth.

> ملاحظة: حساب البريد الإلكتروني الذي له UUID مختلف عن حساب GitHub لا يرث صلاحية الإدارة تلقائياً، حتى لو كان عنوان البريد متشابهاً. أضف UUID الصحيح إلى قائمة الإدارة بعد التحقق من هوية الحساب.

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
