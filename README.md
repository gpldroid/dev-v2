# Larache Web Dev

الموقع الرسمي: https://larache.xyz — المستودع: https://github.com/gpldroid/dev-v2.

موقع عربي ثابت متعدد الصفحات، مبني باستخدام HTML5 وCSS3 وVanilla JavaScript دون إطار عمل أو مدير حزم. الواجهة RTL والهوية البصرية سوداء وذهبية، والنشر عبر GitHub Pages مع النطاق المخصص.

## أقسام الموقع

- **الرئيسية:** مدخل إلى الخدمات والمنصات ومركز المعرفة.
- **الخدمات:** ست مجموعات: تطوير المواقع، المتاجر الإلكترونية، إدارة المحتوى، الاستضافة والدومينات، SEO والتحليلات، الأمان والصيانة.
- **المنصات:** WordPress، Blogger، PHP/MySQL، Cloudflare، GitHub Pages، Hosting/DNS، SSL/TLS، Search Console/Analytics.
- **الأدلة:** مكتبة مقالات عملية مرتبطة بالخدمات والمنصات.
- **الصفحات المساندة:** طريقة العمل والأسعار والأسئلة والتواصل والسياسات ودليل العميل.

## البنية

- assets/css/style.css: الأنماط المشتركة ومتغيرات الهوية والتجاوب.
- assets/js/app.js: التنقل والتفاعلات ونموذج التواصل.
- assets/js/consent.js: واجهة تفضيلات ملفات الارتباط.
- ملفات HTML في جذر الموقع.
- sitemap.xml وrobots.txt: ملفات محركات البحث.
- .github/scripts/validate_site.py: فحص HTML والروابط وSEO وPWA وsitemap.
- .github/workflows/site-quality.yml: فحوص GitHub Actions.

## تشغيل محلي

لا حاجة إلى تثبيت حزم. يتطلب التشغيل Python 3:

```bash
python3 -m http.server 8000
```

ثم افتح http://localhost:8000.

## فحوص ما قبل الدمج

```bash
python3 .github/scripts/validate_site.py
node --check assets/js/app.js
node --check assets/js/consent.js
```

تأكد أيضاً من فتح الصفحات الجديدة على الهاتف والحاسوب، واختبر النماذج وروابط الاتصال وملفات CSS/JS. GitHub Actions يشغل فحوص الجودة عند Pull Request إلى main.

## قواعد المحتوى وSEO

1. صفحة واحدة لكل هدف واضح؛ لا تنشئ صفحات متشابهة لمجرد اختلاف كلمة مفتاحية.
2. اكتب محتوى أصلياً يجيب عن سؤال محدد، مع خطوات وحدود وأمثلة عملية عند توفرها.
3. اربط كل دليل بصفحات الخدمة أو المنصة المناسبة.
4. حافظ على عنوان فريد ووصف موجز وcanonical صحيح لكل صفحة.
5. أضف الصفحات القابلة للفهرسة إلى sitemap.xml وخريطة الموقع المرئية.
6. استخدم البيانات المنظمة فقط عندما تطابق المحتوى الظاهر في الصفحة.
7. لا تَعِد بترتيب بحث أو زيارات أو حماية مطلقة.
8. راجع معلومات الأسعار والتراخيص والخدمات الخارجية قبل نشرها.

## سير العمل

استخدم فرعاً مستقلاً لكل مجموعة تغييرات، ثم افتح Pull Request إلى main. لا تدفع مباشرة إلى الفرع الرئيسي. بعد الدمج، تحقق من Site Quality checks ومن GitHub Pages deployment، ثم اختبر النطاق https://larache.xyz.

## روابط المشروع

- CHANGELOG.md
- CONTRIBUTING.md
- docs/PROJECT_CONTEXT.md

© 2026 Larache Web Dev.
