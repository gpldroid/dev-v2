# متابعة العمل — Larache Web Dev

آخر تحديث: 2026-12-20
المستودع: https://github.com/gpldroid/dev-v2
الفرع الأساسي: main
آخر commit منشور: 293ec13ac80ab2f3bda9277864d245acc866b5bc
الموقع: https://larache.xyz/

## الحالة الحالية

- 147 مقالاً على main في ثمانية محاور بعد دمج PR #204.
- Site Quality run 50565917751: نجاح.
- Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse run 50565917628: نجاح.
- Create initial release run 50565917709: نجاح.
- Smoke Tests تحققت من 36 مسار مقال حديث في Sitemap واستجابة صفحات المقالات وعلامة recommended-title.
- Lighthouse: الهاتف median 76 (73/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- فُحصت 27 صفحة من PR #190 وPR #192 وPR #197 إلى PR #203 في Search Console؛ Google لم يتعرف عليها عند آخر فحص.

## Google Search Console

- الخاصية: sc-domain:larache.xyz.
- لا تزال sitemap.php القديمة فقط مسجلة؛ يلزم إرسال https://larache.xyz/sitemap.xml يدوياً.
- آخر أرقام الخريطة القديمة: 233 web submitted و0 indexed، ورابطا صور و0 indexed، و6 warnings و0 errors.
- موصل Search Console للقراءة فقط؛ لا يستطيع إرسال Sitemap أو طلب الفهرسة.

## دفعة المحتوى الحالية

فرع المراجعة: `content/ga4-audiences-seo-crawl-woocommerce-hpos`

1. GA4 Audiences وPredictive Metrics وAudience Triggers.
2. Google Crawl Budget وServer Log Analysis والتحقق من Googlebot.
3. WooCommerce HPOS Migration وCompatibility Mode وWP-CLI.

بعد الدمج يرتفع العدد من 147 إلى 150. يجب انتظار Site Quality وHugo والتصنيف والأرشيف وSEO/JSON-LD وAccessibility وLighthouse قبل الدمج.

## أولويات المحاور على main

- أدوات المطورين: 17 من 20.
- SEO: 17 من 20.
- البنية التحتية: 19 من 20.
- التجارة الإلكترونية: 17 من 20.
- إدارة المحتوى: 18 من 20.
- التحليلات وقياس الأداء: 15 من 20.

## قواعد التنفيذ

1. فرع مستقل لكل دفعة من 3–5 مقالات.
2. لا تعدّل روابط المقالات المنشورة.
3. لكل مقال Front Matter صحيح، مثال عملي، جدول مفيد، ثلاث روابط داخلية ومراجع رسمية.
4. حدّث CHANGELOG وWORKLOG وARTICLE_INVENTORY وARTICLE_CATEGORY_MAPPING وCONTENT_ROADMAP.
5. شغّل Site Quality وHugo build وtaxonomy/archive validator وSEO وJSON-LD وAccessibility وLighthouse.
6. لا تدمج قبل نجاح الفحوص.
7. بعد الدمج، تحقق من النشر الحي وSitemap ومسارات المقالات.
8. لا تخلط بين نجاح HTTP وفهرسة Google.

## مراجع

- [PR #204](https://github.com/gpldroid/dev-v2/pull/204)
- [Hugo build والنشر](https://github.com/gpldroid/dev-v2/actions/runs/50565917628)
- [Site Quality](https://github.com/gpldroid/dev-v2/actions/runs/50565917751)
- [Project Status](PROJECT_STATUS.md)
- [Content Roadmap](CONTENT_ROADMAP.md)
