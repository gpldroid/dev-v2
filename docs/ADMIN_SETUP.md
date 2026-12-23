# إعداد واستخدام Decap CMS — Larache Web Dev

## الإعداد المعتمد

| الإعداد | القيمة |
|---|---|
| عنوان لوحة الإدارة | https://larache.xyz/admin/ |
| إصدار Decap CMS | 3.20.0 |
| Backend | `turbo-github` |
| Site ID | `5fba1a34-4fef-4a7b-9dc7-ea08c5adb632` |
| المستودع | `gpldroid/dev-v2` |
| الفرع | `main` |
| Config path في Turbo | `static/admin/config.yml` |
| مصدر المحتوى | ملفات Hugo Markdown داخل `content/` |
| سير التحرير | Editorial Workflow |
| مجلد الوسائط | `static/uploads/` |
| المسار العام للوسائط | `/uploads/` |

## حالة التفعيل

أكد مالك الموقع نجاح تسجيل الدخول إلى Decap Turbo وظهور الواجهة، كما أكد نجاح تجربة تعديل مقال وحفظه. لا حاجة لإعادة إنشاء Site أو تغيير Site ID ما دامت الإعدادات الحالية تعمل.

## إعداد Decap Turbo

عند الحاجة إلى مراجعة الإعدادات أو إعادة ربط المستودع:
1. تأكد أن GitHub App متصل.
2. تأكد أن نطاق المستودعات المسموح به يتضمن `gpldroid/dev-v2`.
3. تأكد أن Site مربوط بالمستودع `gpldroid/dev-v2` والفرع `main`.
4. اجعل Config path هو `static/admin/config.yml`؛ لأن Hugo ينشر محتويات `static/` في جذر الموقع.
5. تأكد من تسجيل Admin URL: `https://larache.xyz/admin/`.
6. يجب أن تطابق قيمة Site ID في Turbo القيمة الموجودة في `static/admin/config.yml`.

Site ID معرف للموقع وليس رمز وصول. لا تشارك GitHub tokens أو أسرار OAuth.

## مجموعات المحتوى

| المجموعة | مسار المصدر |
|---|---|
| مقالات المدونة | `content/blog/articles/` |
| الأدلة التقنية | `content/guides/` |
| الخدمات | `content/services/` |
| المنصات | `content/platforms/` |
| الصفحات | `content/pages/` |
| أدوات الويب | `content/tools/` |
| الصفحة الرئيسية وفهارس الأقسام | ملفات `_index.md` المحددة في config.yml |

حافظ على حقول Front Matter الحالية، خصوصاً `url` و`legacyHTML` و`structuredData`. لا تغيّر رابط صفحة منشورة دون إعداد تحويل مناسب، وخصوصاً المقالات ذات الامتداد `.html`.

## الصور والوسائط

- ترفع الوسائط الجديدة إلى `static/uploads/`.
- تظهر الملفات المنشورة تحت `/uploads/`.
- لا تنقل الصور الموجودة في `assets/` أو `static/` دون تحديث مراجعها.
- استخدم أسماء ملفات واضحة واضغط الصور قبل رفعها.
- أضف نصاً بديلاً وصفياً للصور المهمة.

## سير عمل التحرير والنشر

1. افتح `https://larache.xyz/admin/` وسجّل الدخول.
2. اختر مجموعة المحتوى وأنشئ أو عدّل المحتوى.
3. استخدم المسودة أو أرسل التغيير للمراجعة وفق خيارات Editorial Workflow.
4. راجع Pull Request الذي ينشئه Decap في GitHub.
5. تحقق من Front Matter والمسار والصور والروابط.
6. انتظر نجاح Hugo build وفحوص الجودة.
7. ادمج Pull Request بعد المراجعة.
8. تحقق من GitHub Pages deployment وافتح الصفحة المنشورة.

ظهور التغيير على الموقع العام مرتبط بإكمال مسار Git والمراجعة والنشر، وليس بمجرد تحرير الحقول داخل CMS.

## التشغيل المحلي

```bash
hugo server
```

يمكن نسخ ملفات الإدارة إلى مخرجات البناء المحلي عند الحاجة:

```bash
hugo --minify --destination public
mkdir -p public/admin
cp -a static/admin/. public/admin/
```

لاحظ أن Turbo يتصل بالمستودع البعيد والفرع المحدد في إعداد CMS حتى عند تشغيل الواجهة محلياً.

## الأمان والحدود

- Decap CMS لا يعتمد على Supabase Auth أو قاعدة بيانات CMS مستقلة.
- لا تحفظ GitHub PAT أو OAuth secrets أو مفاتيح خاصة في HTML أو JavaScript أو config.yml.
- صلاحيات المحررين وإتاحة المستودع تدار من Decap Turbo وGitHub App.
- لا تحذف مشروع Supabase أو مستخدميه أو جداول أخرى؛ خروج CMS من مسار Supabase لا يعني أن موارد المشروع غير مستخدمة من أجزاء أخرى.
- GitHub Pages هو نظام الاستضافة والنشر المعتمد.
- لا توجد حاجة إلى Cloudflare في مسار بناء Hugo أو نشر GitHub Pages الحالي.
