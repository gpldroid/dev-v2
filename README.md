# Larache Web Dev

موقع **Larache Web Dev** الرسمي: <https://larache.xyz>

مستودع الموقع الثابت المنشور على GitHub Pages. يحتوي على صفحات HTML مستقلة، وملف CSS مشترك، وJavaScript خفيف دون إطار عمل أو مدير حزم.

## نظرة سريعة

- **نوع المشروع:** Static multi-page website.
- **التقنيات:** HTML5، CSS3، JavaScript (Vanilla)، JSON، SVG.
- **اتجاه ولغة الواجهة:** العربية، RTL.
- **الهوية البصرية:** أسود وذهبي وأبيض، مع مظهر داكن ثابت.
- **النشر:** GitHub Pages مع النطاق المخصص `larache.xyz`.
- **لا يوجد حالياً:** `package.json` أو build step أو framework أو dependency manager.

## الصفحات

| الملف | الغرض |
|---|---|
| `index.html` | الصفحة الرئيسية |
| `services.html` | الخدمات |
| `platforms.html` | المنصات والتقنيات |
| `process.html` | طريقة العمل |
| `pricing.html` | الأسعار |
| `faq.html` | الأسئلة الشائعة |
| `contact.html` | التواصل |
| `instructions.html` | دليل العميل |
| `privacy.html` | سياسة الخصوصية |
| `terms.html` | شروط الاستخدام |
| `sitemap.html` | خريطة الموقع المرئية |
| `404.html` | صفحة الخطأ 404 |

## بنية المستودع

```text
.
├── .github/
│   ├── scripts/
│   │   └── validate_site.py
│   └── workflows/
│       ├── site-quality.yml
│       └── create-initial-release.yml
├── assets/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   ├── app.js
│   │   └── consent.js
│   └── LARACHE LOGO.webp
├── index.html
├── services.html
├── platforms.html
├── process.html
├── pricing.html
├── faq.html
├── contact.html
├── instructions.html
├── privacy.html
├── terms.html
├── sitemap.html
├── 404.html
├── favicon.svg
├── manifest.webmanifest
├── robots.txt
├── sitemap.xml
├── ads.txt
├── CNAME
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
└── docs/
    └── PROJECT_CONTEXT.md
```

## تشغيل الموقع محلياً

لا يحتاج المشروع إلى تثبيت dependencies. بعد استنساخ المستودع:

```bash
git clone https://github.com/gpldroid/dev-v2.git
cd dev-v2
python3 -m http.server 8000
```

افتح <http://localhost:8000> في المتصفح. استخدم خادماً محلياً بدلاً من فتح ملفات HTML مباشرة حتى تعمل المسارات وسلوك المتصفح بصورة أقرب إلى بيئة النشر.

## التحقق قبل إرسال التغييرات

المتطلبات المحلية: Python 3 وNode.js. نفّذ:

```bash
python3 .github/scripts/validate_site.py
node --check assets/js/app.js
node --check assets/js/consent.js
```

يتحقق سكربت Python من صفحات HTML والمراجع المحلية ومعرّفات العناصر المكررة وcanonical وJSON-LD وملف PWA manifest وXML sitemap وrobots.txt. ويتحقق Node من syntax ملفات JavaScript.

تعمل هذه الفحوصات آلياً بواسطة GitHub Actions في `.github/workflows/site-quality.yml` عند push إلى الفروع المحددة، وعند فتح Pull Request باتجاه `main`، أو يدوياً.

## قواعد مهمة عند التطوير

1. اجعل `main` مستقراً، ونفّذ كل تغيير في فرع مستقل ثم افتح Pull Request.
2. حافظ على الصفحات باللغة العربية مع `<html lang="ar" dir="rtl">`، وصفحة واحدة رئيسية `<main>` لكل ملف HTML.
3. عند إنشاء صفحة أو تغيير عنوانها، حدّث روابط Header وMobile Navigation وTab Bar وFooter و`sitemap.html` و`sitemap.xml` عند الحاجة.
4. استخدم `assets/css/style.css` للتنسيقات المشتركة وCSS variables الموجودة في `:root` بدلاً من تكرار الألوان والقيم.
5. استخدم JavaScript الأصلي في `assets/js/app.js`، وأبقِ إدارة موافقة ملفات الارتباط في `assets/js/consent.js`.
6. حافظ على canonical وOpen Graph وTwitter metadata وبيانات JSON-LD المناسبة في الصفحات.
7. لا تضف مكتبات أو build tools لمجرد إضافة ميزة بسيطة؛ المشروع حالياً بلا dependencies.
8. اختبر على الهاتف والحاسوب، وتحقق من keyboard navigation وfocus-visible وprefers-reduced-motion.
9. حدّث `CHANGELOG.md` عند كل تغيير مهم، واحتفظ بتعليمات التشغيل والصيانة في هذا README و`docs/PROJECT_CONTEXT.md`.
10. لا تضع أسراراً أو مفاتيح خاصة في المستودع. راجع أي بيانات اتصال أو إعدادات إعلانات قبل تغييرها.

## الإعلانات

حاويات الإعلانات المحلية تستخدم خلفية شفافة وتزيل الزخارف غير الضرورية مثل الحدود والظلال. لا يستطيع CSS الخاص بالموقع فرض تنسيق المحتوى الذي تعرضه Google داخل iframe عابر للنطاقات؛ يمكنه تنسيق عنصر iframe نفسه فقط.

## ملفات التوثيق

- [سجل التغييرات](CHANGELOG.md)
- [دليل المساهمة والتطوير](CONTRIBUTING.md)
- [السياق التقني وخريطة الصيانة](docs/PROJECT_CONTEXT.md)

## النطاق والنشر

- النطاق: <https://larache.xyz>
- المستودع: <https://github.com/gpldroid/dev-v2>
- ملف `CNAME` يحدد النطاق المخصص.
- إعدادات GitHub Pages والنشر تدار من إعدادات المستودع وGitHub Pages؛ تحقق من حالة workflow قبل اعتبار أي إصدار منشوراً.

---

© 2026 Larache Web Dev.
