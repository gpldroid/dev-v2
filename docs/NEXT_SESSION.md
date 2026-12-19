# متابعة العمل — Larache Web Dev

آخر تحديث: 2026-12-19
المستودع: https://github.com/gpldroid/dev-v2
الفرع الأساسي: main
آخر commit منشور: 6fbf3ba4b408d0605a5001abecd0461005630ad1
الموقع: https://larache.xyz/

## الحالة الحالية

- 120 مقالاً منشوراً في ثمانية محاور.
- آخر دفعة عبر PR #192: hreflang، HTTP Cache-Control/ETag، وصور WordPress المتجاوبة.
- Site Quality وHugo وSEO وJSON-LD وAccessibility وGitHub Pages deployment وLighthouse: نجاح.
- Lighthouse الحي: الهاتف أداء 80، الحاسوب 98؛ الوصول وأفضل الممارسات وSEO = 100.
- تم تحديث اختبار ما بعد النشر في PR #193 للتحقق من صفحات المقالات الثلاثة الجديدة ووجودها في Sitemap.

## Google Search Console

- الخاصية: sc-domain:larache.xyz.
- ما زالت sitemap.php القديمة هي الوحيدة المسجلة، بآخر تنزيل 2025-04-01.
- فحص المقالات الست المنشورة في PR #190 وPR #192 يعيد أن Google لم يتعرف على عناوين URL.
- robots.txt يعلن https://larache.xyz/sitemap.xml والملف يحتوي المقالات.
- يجب على مالك الموقع إرسال sitemap.xml يدوياً من Search Console؛ موصل القراءة لا يدعم الإرسال أو طلب الفهرسة.

## الخطوة التحريرية التالية

راجع جرد 120 مقالاً وخارطة المحتوى قبل اختيار الدفعة التالية. الأولوية للمحاور الأقل من الهدف دون تكرار نية البحث: أدوات المطورين والتحليلات وقياس الأداء، ثم التجارة الإلكترونية وإدارة المحتوى وSEO والبنية التحتية. اختر 3 موضوعات مستقلة لكل PR، وأضف مصادر رسمية وروابط داخلية حقيقية وجداول وأمثلة عملية.

## قواعد التنفيذ

1. فرع مستقل لكل دفعة من 3–5 مقالات.
2. حافظ على Front Matter وpermalinks ولا تعدّل روابط المقالات المنشورة.
3. حد أقصى 7 عناوين H2 للمقال، مع جدول مفيد وثلاثة روابط داخلية متى توفرت ومصدرين موثوقين على الأقل.
4. حدّث CHANGELOG وWORKLOG وARTICLE_INVENTORY وARTICLE_CATEGORY_MAPPING وCONTENT_ROADMAP.
5. شغّل Site Quality وHugo build وtaxonomy/archive validator وSEO وJSON-LD وAccessibility وLighthouse.
6. لا تدمج قبل نجاح جميع الفحوص.
7. بعد الدمج، تحقق من GitHub Pages deployment وSitemap وروابط المقالات الحية.
8. لا تدّعِ فهرسة Google بناءً على نجاح HTTP؛ تحقق عبر Search Console.

## مراجع

- [PR #192](https://github.com/gpldroid/dev-v2/pull/192)
- [Hugo build & deployment](https://github.com/gpldroid/dev-v2/actions/runs/50556107435)
- [Site Quality](https://github.com/gpldroid/dev-v2/actions/runs/50556107387)
- [Project Status](PROJECT_STATUS.md)
- [Content Roadmap](CONTENT_ROADMAP.md)
