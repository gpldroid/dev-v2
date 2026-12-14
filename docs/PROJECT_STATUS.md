# حالة المشروع — Project Status

**آخر تحديث:** 2026-12-14  
**المستودع:** gpldroid/dev-v2  
**الفرع الأساسي:** main  
**النطاق:** https://larache.xyz/

## ملخص الحالة

| المجال | الحالة | التفاصيل |
|---|---|---|
| Hugo والموقع العام | قائم | لا تغييرات مقصودة على القوالب أو المسارات العامة ضمن ترحيل لوحة الإدارة. |
| لوحة إدارة المحتوى | قيد الإعداد | Decap CMS 3.17.0 في /admin/ مع GitHub Turbo backend. |
| المصادقة | تتطلب إعداداً خارج المستودع | إنشاء Site في Decap Turbo وإضافة Admin URL وSite ID. |
| سير عمل المحتوى | مهيأ في الكود | Editorial Workflow وPull Requests قبل النشر. |
| الوسائط | مهيأة | static/uploads/ مع public path /uploads/. |
| Supabase | خارج مسار CMS | لا يستخدم Decap CMS قاعدة بيانات الإدارة القديمة. |
| GitHub Pages | قائم | Hugo وGitHub Actions مسؤولان عن النشر. |

## تنفيذ Decap CMS

- استبدال واجهة الإدارة السابقة بـDecap CMS 3.17.0 على /admin/.
- إعداد GitHub Turbo backend للمستودع gpldroid/dev-v2 والفرع main.
- إعداد مجموعات المقالات والأدلة والخدمات والمنصات والصفحات والأدوات وفهارس الأقسام.
- تفعيل Editorial Workflow لمراجعة التعديلات عبر Pull Requests.
- توجيه الوسائط الجديدة إلى static/uploads/.
- تحديث فحوص Hugo وGitHub Actions لتتحقق من Decap بدلاً من ملفات الدخول والإحصاءات القديمة.
- إزالة ملفات واجهة Supabase القديمة ومولد إحصاءات لوحة الإدارة وملفات migrations المرتبطة باللوحة من فرع التنفيذ.

## شرط التفعيل المتبقي

إنشاء Site في Decap Turbo وربطه بمستودع gpldroid/dev-v2، وإضافة https://larache.xyz/admin/ إلى Admin URLs، ثم إدخال Site ID الحقيقي في static/admin/config.yml. لا يمكن اختبار تسجيل الدخول فعلياً قبل إتمام ذلك.

إزالة ملفات migrations من فرع Git لا تنفذ SQL ولا تحذف جداول أو مستخدمين من مشروع Supabase الحي. لم يتم إجراء أي تغيير على قاعدة البيانات أو RLS.

## الفحوصات

~~~bash
hugo --minify --destination public
python3 .github/scripts/validate_hugo_output.py
python3 .github/scripts/validate_site.py
node --check assets/js/app.js
node --check assets/js/consent.js
node --check assets/js/tools.js
~~~

نجاح بناء Hugo لا يثبت وحده نجاح المصادقة؛ يلزم اختبار Decap Turbo بعد إضافة Site ID وإعداد صلاحيات الموقع.

## مراجع

- [إعداد Decap CMS](ADMIN_SETUP.md)
- [السياق التقني](PROJECT_CONTEXT.md)
- [خريطة المستودع](REPOSITORY_STRUCTURE.md)
- [سجل التغييرات](WORKLOG.md)
