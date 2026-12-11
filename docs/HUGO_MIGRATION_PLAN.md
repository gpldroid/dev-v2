# ترحيل Hugo — الحالة النهائية ومرجع الصيانة

**الحالة:** الترحيل مكتمل ومستخدم في الإنتاج على `main`.  
**النطاق:** https://larache.xyz/  
**النشر:** GitHub Pages عبر `.github/workflows/hugo-build.yml`.

## البنية الحالية

- `content/`: جميع المقالات والصفحات بصيغة Markdown وfront matter.
- `layouts/`: قوالب Hugo والأجزاء المشتركة.
- `assets/`: CSS وJavaScript والصور والخطوط.
- `static/`: ملفات النشر العامة، بما فيها ملفات الإدارة و`llms.txt`.
- `legacy/`: نسخة HTML مرجعية من الموقع السابق، محفوظة للاختبار والمقارنة وليست مصدر النشر.
- `supabase/migrations/`: بنية قاعدة بيانات لوحة الإدارة.
- `.github/scripts/` و`.github/workflows/`: فحوص البناء والجودة والنشر.

## ما اكتمل

1. نقل الصفحة الرئيسية والمقالات الـ47 وصفحات الأدلة والخدمات والمنصات والصفحات العامة إلى Hugo.
2. الحفاظ على المسارات القديمة، ومنها مسارات المقالات المنتهية بـ `.html`.
3. إنشاء قوالب مشتركة وبيانات SEO وcanonical وOpen Graph وJSON-LD وsitemap.
4. بناء workflow للتحقق من مخرجات Hugo ورفع GitHub Pages artifact ونشره.
5. إضافة فحوص regression تقارن المخرجات مع HTML المرجعي داخل `legacy/`.
6. توحيد نقطة دخول لوحة الإدارة إلى `/admin/portal.html` والتحقق من ملفاتها بعد النشر.
7. فصل ملفات إعداد CMS القديم عن ملفات الإنتاج وحفظها في `docs/archive/`.

## قواعد المسارات

- الصفحة الرئيسية: `/` من `content/_index.md`.
- مدونة الموقع: `/blog/`.
- المقالات: `/blog/articles/{slug}.html`.
- صفحات الأدلة والخدمات والمنصات والصفحات العامة تحافظ على `url` المحدد في front matter.
- `/404.html` من `static/404.html`.
- `/sitemap.xml` يُنشأ بواسطة Hugo.
- `/llms.txt` مصدره `static/llms.txt`.
- الملفات العامة مثل `robots.txt` و`ads.txt` و`CNAME` و`favicon.svg` و`manifest.webmanifest` مصدرها `static/`.

لا تُغيّر permalink أو front matter دون تحديث خريطة المسارات وفحوص regression والروابط الداخلية وcanonical وsitemap معاً.

## فحوص ما قبل الدمج

```bash
hugo --minify --destination public
mkdir -p public/admin
cp -a static/admin/. public/admin/
python3 .github/scripts/generate_admin_stats.py
python3 .github/scripts/validate_hugo_output.py
python3 .github/scripts/validate_site.py
node --check assets/js/app.js
node --check assets/js/consent.js
node --check static/admin/portal.js
node --check static/admin/supabase-config.js
```

## حدود التحقق

نجاح البناء وفحوص HTML لا يغني عن:
- اختبار بصري responsive للصفحات الأساسية على الهاتف والحاسوب.
- اختبار نماذج الموقع والتفاعلات في متصفح حقيقي.
- اختبار تسجيل الدخول الفعلي بحساب المالك.
- فحص الأداء وCore Web Vitals ميدانياً.

لا تنشر تغييرات إنتاجية مباشرة من فرع الصيانة. استخدم Pull Request إلى `main` وانتظر نجاح الفحوص.
