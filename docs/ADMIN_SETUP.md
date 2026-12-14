# إعداد لوحة إدارة Larache Web Dev

## نقطة الدخول الوحيدة

- افتح `https://larache.xyz/admin/`.
- يعرض `/admin` و`/admin/` و`/admin/index.html` صفحة الدخول مباشرة من `static/admin/index.html`.
- `/admin/portal.html` مسار قديم يحوّل تلقائياً إلى `/admin`؛ المسار الرسمي الوحيد هو `/admin` ويعتمد Supabase Auth.
- لا ينبغي أن تظهر شاشة تطلب لصق GitHub Access Token عند فتح أي من مسارات الإدارة السابقة؛ أزيل Sveltia CMS من نقطة الدخول العامة لأنه كان ينشئ مسار مصادقة ثانياً مستقلاً.

## طرق تسجيل الدخول

تدعم البوابة طريقتين مستقلتين للمصادقة عبر Supabase Auth: GitHub OAuth والبريد الإلكتروني مع كلمة المرور. في الحالتين، لا تُمنح صلاحية الإدارة إلا بعد مطابقة UUID المستخدم مع `public.admin_members`.

1. في Supabase Dashboard > Authentication > Sign In / Providers > GitHub: فعّل المزود واحفظ GitHub Client ID وClient Secret.
2. في إعدادات GitHub OAuth App اجعل Homepage URL هو https://larache.xyz، واجعل Authorization callback URL هو https://snkvsoevpqwmoflplhzh.supabase.co/auth/v1/callback (عنوان callback الخاص بـ Supabase، وليس مسار لوحة الإدارة).
3. في Supabase Dashboard > Authentication > URL Configuration أضف العنوانين `https://larache.xyz/admin` و`https://larache.xyz/admin/` إلى Redirect URLs لضمان التوافق مع إعادة توجيه المسار.
4. بعد الموافقة لدى GitHub، تعود الجلسة إلى `/admin`، ثم تتحقق البوابة من UUID المستخدم في public.admin_members. نجاح OAuth وحده لا يمنح صلاحية الإدارة.
5. إذا ظهر تنبيه بأن المستخدم غير مضاف إلى admin_members، فتحقق من UUID حساب GitHub الذي أنشأه Supabase وأضفه يدوياً بالدور المناسب. لا تستبدل فحص UUID بفحص البريد الإلكتروني وحده.

### تسجيل الدخول بالبريد الإلكتروني وكلمة المرور

1. في Supabase Dashboard > Authentication > Sign In / Providers، تأكد من تفعيل مزود Email.
2. أنشئ مستخدم البريد الإلكتروني من Authentication > Users، أو استخدم حساباً موجوداً سبق تعيين كلمة مرور له. شاشة البوابة لا تنشئ حسابات جديدة ولا تغيّر كلمات المرور.
3. إذا كان تأكيد البريد الإلكتروني مفعلاً، أكمل التحقق من عنوان البريد قبل تسجيل الدخول.
4. أضف UUID الخاص بهذا المستخدم إلى `public.admin_members` بالدور المناسب. لا تستخدم عنوان البريد وحده لمنح الصلاحيات.
5. سجّل الدخول من نموذج البريد الإلكتروني في `/admin/`. تستخدم البوابة `signInWithPassword`، ثم تنفذ فحص العضوية نفسه المستخدم بعد GitHub OAuth.

> ملاحظة: حساب البريد الإلكتروني الذي له UUID مختلف عن حساب GitHub لا يرث صلاحية الإدارة تلقائياً، حتى لو كان عنوان البريد متشابهاً. أضف UUID الصحيح إلى قائمة الإدارة بعد التحقق من هوية الحساب.

## إعداد Supabase

المشروع الحالي معرف في `static/admin/supabase-config.js`. ملفات migrations التالية موجودة في المستودع؛ يجب مطابقة حالتها مع قائمة migrations المطبقة في Supabase Dashboard قبل اعتبار قاعدة البيانات متزامنة:

- `supabase/migrations/20261211023013_admin_dashboard_setup.sql`
- `supabase/migrations/20261211032739_lock_down_admin_table_grants.sql`
- `supabase/migrations/20261211032755_restrict_rls_event_trigger_function.sql`
- `supabase/migrations/20261211141751_register_larache_admin_accounts.sql` (تسجيل UUID حسابي الإدارة المعتمدين).

الجداول:
- `public.admin_members`: قائمة أعضاء الإدارة والأدوار.
- `public.admin_activity`: سجل نشاط البوابة.

يوثق سجل المشروع السابق أن حالة المشروع كانت `ACTIVE_HEALTHY` وأن RLS والسياسات والصلاحيات المقيدة كانت مفعلة وقت آخر تحقق. هذه ليست قراءة مباشرة للحالة الحالية؛ يجب إعادة فحص حالة المشروع وRLS والسياسات وAuth Redirect URLs من لوحة Supabase. لا تضع مفتاح `service_role` أو `sb_secret_...` في JavaScript أو HTML.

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

### حسابات الإدارة المسجلة حالياً

تُدار الصلاحيات بواسطة UUID فقط، ولا يعتمد النظام على عنوان البريد لمنح دور إداري:

| الحساب | UUID | الدور |
|---|---|---|
| حساب البريد الإلكتروني وكلمة المرور | `51f1ab05-b090-43ff-ae47-24bc8fc58abc` | `admin` |
| حساب GitHub OAuth | `f75ce1fa-c409-42b6-ad4a-9e494ee82c32` | `admin` |

تم حفظ هذين الحسابين في migration مستقلة قابلة لإعادة التنفيذ بأمان عبر `ON CONFLICT`. يجب إنشاء حساب Auth أولاً؛ الـ migration لا تنشئ كلمات مرور ولا تغيّر بيانات تسجيل الدخول. حساب البريد الإلكتروني مؤكد وله بيانات اعتماد كلمة مرور في Auth، بينما حساب GitHub OAuth يعتمد على مزود GitHub ولا يملك كلمة مرور بريدية محلية وفق حالة Auth الحالية.

## إدارة محتوى الموقع

المحتوى محفوظ في ملفات Markdown داخل GitHub، وليس في Supabase. بعد تسجيل الدخول إلى GitHub، افتح:
<https://github.com/gpldroid/dev-v2/tree/main/content>

يمكن تعديل الملفات عبر واجهة GitHub المعتادة مع الالتزام بمراجعة Pull Request وفحوص البناء قبل الدمج. لا تستخدم محرر Sveltia القديم ولا تلصق GitHub Personal Access Token في لوحة الموقع. إذا أُعيد اعتماد CMS مستقبلاً، فيجب ربطه بتدفق OAuth آمن وموحد قبل نشره، لا إعادة شاشة token كمسار دخول ثانٍ.

## حدود النسخة الحالية

- بوابة Supabase مسؤولة عن مصادقة مسؤول الموقع وعرض سجل النشاط.
- تحرير المحتوى يتم من GitHub مباشرة بعد تسجيل الدخول إلى GitHub.
- إحصاءات المقالات وأقسام المحتوى تُولّد آلياً من ملفات Markdown في كل عملية بناء، ولا تُعرض كأرقام ثابتة في JavaScript.
- عند فشل قراءة عضوية المستخدم بسبب مشكلة شبكة/قاعدة بيانات، تعرض البوابة خطأ تحقق ولا تسجّل خروجه على أنه غير معتمد.
- لا تُشارك كلمات المرور أو رموز الاستعادة أو GitHub tokens أو مفاتيح Supabase السرية في المحادثة أو المستودع.
- Leaked Password Protection غير متاحة ضمن خطة Supabase المجانية الحالية وفق إعداد الحساب؛ لا تمنع تشغيل بقية مسارات المصادقة، ولا يلزم إجراء ترقية لإكمال هذه المراحل.


## تشخيص تعذر إرسال تسجيل الدخول بالبريد

تتعامل البوابة مع `AuthRetryableFetchError` و`Failed to fetch` كأخطاء اتصال، لا كبيانات دخول خاطئة. وتنفذ فحصاً فعلياً إلى `/auth/v1/health` حتى عندما يعيد `signInWithPassword` كائن `error` بدلاً من رمي استثناء.

- إذا نجح فحص health وفشل تسجيل الدخول، افحص طلب `/auth/v1/token?grant_type=password` في Network؛ الاحتمالات تشمل حظر POST أو CORS preflight أو VPN/مانع الإعلانات/الشبكة.
- إذا فشل health أيضاً، تحقق من DNS والاتصال بالنطاق `*.supabase.co` ومفتاح Publishable.
- إذا أعادت Auth حالة 5xx، راجع سجلات Auth وإعداد Authentication → Sessions؛ لا تغيّر كلمة المرور أو عضوية `admin_members` لمعالجة خطأ شبكة.
- لا تُرسل البريد أو كلمة المرور إلى سجلات التطبيق أو تقارير الأعطال.
