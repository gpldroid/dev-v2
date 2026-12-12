# متابعة العمل — Larache Web Dev

آخر تحديث: 2026-12-12
المستودع: https://github.com/gpldroid/dev-v2
الفرع الأساسي: `main`
الفرع الذي دُمج: `fix/article-toc-font-navigation`

## نطاق المهمة
تنفيذ إصلاح فهرس المقالات، استقرار الخط، إعادة تنظيم القائمة العلوية، معالجة تحذير مسار الشعار التاريخي، وتحديث توثيق المشروع.

## التغييرات المنفذة على الفرع
- `layouts/_default/single.html`: إظهار حاوية TOC لكل مقال.
- `assets/js/app.js`: بناء الفهرس من H2/H3 الحقيقية مع IDs عربية فريدة وروابط قابلة للنقر.
- `hugo.toml`: تفعيل إعداد Hugo Table of Contents لعناوين Markdown.
- `layouts/partials/head.html`: تحميل Tajawal مباشرة مع `display=optional` ومنع التبديل المتأخر.
- `layouts/partials/header.html`: قائمتا «تصنيف الأدوات» و«الخدمات»، مع توليد روابط الأدوات من `site.RegularPages` وتصنيفاتها.
- صفحات الأدوات الـ17 تستخدم `build.list: always` لتظهر في مجموعة Hugo؛ قالب قائمة `/tools/` يستثني البطاقات العامة لتجنب تكرار البطاقات اليدوية.
- `assets/css/style.css`: تنسيق القوائم المنبثقة للهاتف والحاسوب.
- `.github/scripts/validate_hugo_output.py`: فحوص TOC والخط وروابط القوائم.
- `.github/scripts/validate_site.py`: مطابقة اسم الشعار القديم داخل ملفات legacy مع أصل العلامة الحالي دون تغيير ملف الشعار.
- تحديث README وCHANGELOG وPROJECT_STATUS وPROJECT_CONTEXT وREPOSITORY_STRUCTURE وWORKLOG وCONTRIBUTING.

## ما لم يتم تغييره
- الشعار الحالي `assets/brand/larache-logo-source.png` ونسخة SVG الحالية.
- روابط المقالات وpermalinks.
- AdSense وSearch Console وAnalytics.
- Supabase وRLS والمفاتيح.
- GitHub Pages وDNS وملفات إعداد النشر.

## خطوات الاستكمال الإلزامية
1. مراجعة CI على Pull Request والتعامل مع أي فشل.
2. التحقق من ظهور روابط الأدوات الـ17 في قائمتي الحاسوب والهاتف.
3. التحقق من فهرس المقالات على عينة مقالات تستخدم HTML خاماً وأخرى Markdown.
4. التحقق من عدم وجود تحذيرات خطأ للشعار في Site Quality.
5. مراجعة Lighthouse ونتائج CLS بعد تعديل الخط.
6. الدمج إلى `main` فقط بعد نجاح الفحوص.
7. التحقق من GitHub Pages deployment واختبار الموقع الحي.
8. تحديث هذه الوثيقة بنتيجة الدمج ورقم commit ورقم workflow.

**الحالة الحالية: مكتمل ومنشور.** تم دمج PR #87 إلى `main` باستخدام Squash Merge، commit: `d70c01b21412aa9715f3ee71838c7e0b77bb5973`.

- Pull Request: https://github.com/gpldroid/dev-v2/pull/87
- GitHub Actions: https://github.com/gpldroid/dev-v2/actions/runs/49038762441
- الموقع المنشور: https://larache.xyz/
- Site Quality: نجاح.
- Hugo build وSEO validation: نجاح.
- Deployment smoke tests: نجاح.
- Lighthouse mobile/desktop: نجاح، CLS = 0 في الاختبارين.

## نقطة الانطلاق في الجلسة القادمة

1. مراجعة TOC بصرياً على عدة مقالات طويلة من الهاتف والحاسوب.
2. اختبار فتح وإغلاق القائمتين المنبثقتين باللمس ولوحة المفاتيح.
3. عند إضافة أداة جديدة، استخدم `category` و`weight` واضبط `build.list: always` في front matter؛ القائمة ستلتقطها تلقائياً.
4. راقب Core Web Vitals الفعلية وبيانات Search Console بعد تراكم الزيارات؛ لا توجد تغييرات مطلوبة على الربط الحالي.
5. لا تعدّل مسار الشعار الحالي أو تكاملات AdSense وAnalytics وSupabase دون طلب مستقل.
