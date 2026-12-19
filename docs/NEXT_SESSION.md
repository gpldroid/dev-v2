# متابعة العمل — Larache Web Dev

آخر تحديث: 2026-12-19
المستودع: https://github.com/gpldroid/dev-v2
الفرع الأساسي: main
آخر commit منشور: 63e4d83f4c4e03f03edc86eeceffc6643ca91e5e
الموقع: https://larache.xyz/

## الحالة الحالية

- إجمالي المقالات المنشورة: 117 في ثمانية محاور تحريرية.
- آخر دفعة منشورة عبر PR #190:
  - Source Maps وتصحيح JavaScript في الإنتاج.
  - حوكمة UTM وقياس الحملات في GA4.
  - Webhooks في WooCommerce مع HMAC وIdempotency.
- جرد المقالات وسجل التصنيف محدثان؛ 117 ملفاً و117 مدخلاً في سجل التصنيف.
- Hugo build وSite Quality وAccessibility وSEO وJSON-LD وpost-deploy smoke tests: نجاح.
- Lighthouse على النطاق الحي: الهاتف 86، الحاسوب 98؛ الوصول وأفضل الممارسات وSEO = 100.
- اختبارات النشر تتحقق من وجود المقالات الثلاثة في Sitemap ومن استجابة صفحاتها.

## الإجراء الخارجي المتبقي — Google Search Console

- الخاصية المتاحة: sc-domain:larache.xyz.
- Search Console لا تزال تعرض sitemap.php القديمة فقط؛ آخر تنزيل مسجل 2025-04-01.
- Google لم يتعرف بعد على عناوين المقالات الثلاثة الجديدة عند URL Inspection.
- robots.txt يعلن https://larache.xyz/sitemap.xml، والملف الجديد يحتوي المقالات.
- يجب على مالك الموقع إرسال https://larache.xyz/sitemap.xml يدوياً في Search Console. موصل القراءة لا يستطيع إرسال Sitemap أو طلب الفهرسة.

## الخطوة التحريرية التالية

راجع جرد المقالات وخارطة المحتوى قبل اختيار الدفعة التالية. الأولوية للمحاور الأقل من الهدف دون تكرار نية البحث: أدوات المطورين والتحليلات وقياس الأداء، ثم التجارة الإلكترونية وإدارة المحتوى وSEO والبنية التحتية. اختر 3 موضوعات مستقلة لكل PR، وأضف مصادر رسمية وروابط داخلية حقيقية وجداول وأمثلة عملية.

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

- [PR #190](https://github.com/gpldroid/dev-v2/pull/190)
- [Hugo build & deployment](https://github.com/gpldroid/dev-v2/actions/runs/50554967709)
- [Site Quality](https://github.com/gpldroid/dev-v2/actions/runs/50554967677)
- [Project Status](PROJECT_STATUS.md)
- [Content Roadmap](CONTENT_ROADMAP.md)
