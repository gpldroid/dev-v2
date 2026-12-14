# حالة المشروع — Project Status

**آخر تحديث:** 2026-12-14  
**المستودع:** gpldroid/dev-v2  
**الفرع الأساسي:** main  
**النطاق:** https://larache.xyz/

## ملخص الحالة الحالية

| المجال | الحالة | التفاصيل |
|---|---|---|
| الموقع العام | قائم | Hugo مع صفحات ثابتة منشورة عبر GitHub Pages. |\n| صفحة 404 | موحدة بالقالب المشترك | `layouts/404.html` يرث `baseof.html` ويستخدم Header وFooter المشتركين؛ فحص CI يمنع تكرار صفحة ثابتة في `static/`. |
| مصدر المحتوى | مستقر | ملفات Markdown وFront Matter داخل `content/`. |
| لوحة الإدارة | تعمل ومختبرة يدوياً | Decap CMS 3.19.0 على `/admin/` مع Decap Turbo GitHub backend. |
| المصادقة | تم التحقق | أكد مالك الموقع نجاح تسجيل الدخول عبر Decap Turbo. |
| تحرير المحتوى | تم التحقق | أكد مالك الموقع نجاح تعديل مقال وحفظ التغيير. |
| سير العمل | مهيأ | Editorial Workflow وتغييرات Git عبر Pull Requests. |
| الوسائط | مهيأة | `static/uploads/` مع المسار العام `/uploads/`. |
| النشر | قائم | GitHub Actions يبني Hugo وينشر GitHub Pages من `main`. |
| Supabase | خارج مسار CMS | Decap لا يعتمد على Supabase Auth أو جداول لوحة الإدارة القديمة. |
| Cloudflare | خارج مسار البناء والنشر | لا يعتمد المشروع عليه في بناء Hugo أو نشر Pages. |

## صفحة 404 والهيكل المشترك\n\n- المصدر: `layouts/404.html`.\n- الهيكل العام: `layouts/_default/baseof.html`.\n- Header: `layouts/partials/header.html`.\n- Footer والتنقل السفلي: `layouts/partials/footer.html`.\n- لا تنشئ `static/404.html`؛ الملفات الثابتة تتقدم على القوالب وتعيد المشكلة السابقة.\n- الصفحة تحمل `noindex,nofollow` ولا تُصدر canonical.\n\n## إعداد Decap CMS

- الواجهة: `static/admin/index.html`.
- الإعداد: `static/admin/config.yml`.
- إصدار Decap CMS: `3.19.0`.
- Backend: `turbo-github`.
- Site ID: `5fba1a34-4fef-4a7b-9dc7-ea08c5adb632`.
- المستودع: `gpldroid/dev-v2`.
- الفرع: `main`.
- Config path في Decap Turbo: `static/admin/config.yml`.
- Admin URL: `https://larache.xyz/admin/`.

## نتيجة الاختبار اليدوي

أكد مالك الموقع اختفاء خطأ قراءة الإعداد بعد تصحيح Config path، ونجاح تسجيل الدخول، وظهور واجهة Decap CMS، ونجاح تعديل مقال وحفظه. هذه نتيجة اختبار يدوي وليست استنتاجاً من نجاح CI وحده. أعد اختبار الدخول والحفظ عند تغيير إعدادات Turbo أو صلاحيات GitHub App أو config.yml.

## مجموعات المحتوى والوسائط

المجموعات المعرفة في config تشمل المقالات والأدلة والخدمات والمنصات والصفحات والأدوات وفهارس الأقسام. تحفظ ملفات المحتوى في `content/`، والوسائط الجديدة في `static/uploads/` وتعرض من `/uploads/`.

حافظ على Front Matter الحالي، خصوصاً `url` و`legacyHTML` و`structuredData`. لا تغيّر روابط منشورة دون إعداد تحويل مناسب، وخصوصاً المقالات المنتهية بـ `.html`.

## سير التحرير والنشر

1. التحرير من `https://larache.xyz/admin/`.
2. مراجعة تغييرات Git وPull Request الذي ينشئه Editorial Workflow.
3. التحقق من Hugo build وفحوص الجودة.
4. الدمج إلى `main` بعد المراجعة.
5. التحقق من نشر GitHub Pages واختبار الصفحة المتأثرة.

## أوامر التحقق المحلي

```bash
hugo --minify --destination public
mkdir -p public/admin
cp -a static/admin/. public/admin/
python3 .github/scripts/validate_hugo_output.py
python3 .github/scripts/validate_site.py
node --check assets/js/app.js
node --check assets/js/consent.js
node --check assets/js/tools.js
```

## حدود الأمان والتشغيل

- لا تضف GitHub PAT أو OAuth secrets أو مفاتيح خاصة إلى المستودع.
- صلاحيات المحررين وإتاحة المستودع تدار عبر Decap Turbo وGitHub App.
- لا تحذف موارد Supabase؛ عدم استخدام CMS لها لا يثبت عدم استخدام أجزاء أخرى منها.
- GitHub Pages هو مسار الاستضافة والنشر المعتمد.
- إزالة ملفات Cloudflare من Git لا تحذف موارد منشورة أو تغيّر DNS.
- نجاح CI لا يغني عن اختبار تسجيل الدخول والحفظ من المتصفح.

## المراجع

- [إعداد Decap CMS](ADMIN_SETUP.md)
- [السياق التقني](PROJECT_CONTEXT.md)
- [خريطة المستودع](REPOSITORY_STRUCTURE.md)
- [سجل العمل](WORKLOG.md)
- [سجل التغييرات](../CHANGELOG.md)
