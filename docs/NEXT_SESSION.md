# متابعة العمل — Larache Web Dev

آخر تحديث: 2026-12-20
المستودع: https://github.com/gpldroid/dev-v2
الفرع الأساسي: main
آخر commit منشور: fe25cf9e998b2451fa1809661bf2e6071d636a5e
الموقع: https://larache.xyz/

## الحالة الحالية

- 138 مقالاً على main في ثمانية محاور بعد دمج PR #198.
- Site Quality run 50559216389 نجح.
- Hugo build وtaxonomy وSEO وJSON-LD وAccessibility وGitHub Pages deployment وSmoke Tests وLighthouse run 50559216424 نجحت.
- Lighthouse الحي: الهاتف أداء 91، الحاسوب 99؛ الوصول وأفضل الممارسات وSEO = 100. الهاتف LCP 3.4s وTBT 40ms، الحاسوب LCP 1.0s وTBT 0ms.
- PR #198 وPR #199 وسّع smoke tests لتشمل المقالات الحديثة من PR #197 وPR #198 وPR #199.
- فُحصت 21 صفحة من PR #190 وPR #192 وPR #197 وPR #198 وPR #199 وPR #200 وPR #201 في Search Console؛ Google لم يتعرف عليها بعد.

## Google Search Console

- الخاصية: sc-domain:larache.xyz.
- لا تزال sitemap.php القديمة فقط مسجلة؛ يلزم إرسال https://larache.xyz/sitemap.xml يدوياً.
- آخر أرقام الخريطة القديمة: 233 web submitted و0 indexed، ورابطا صور و0 indexed، و6 warnings و0 errors.
- موصل Search Console للقراءة فقط؛ لا يستطيع إرسال Sitemap أو طلب الفهرسة.

## دفعة المحتوى الحالية

فرع المراجعة: `content/devtools-memory-ga4-consent-woocommerce-emails`

1. Chrome DevTools Heap Snapshots وتشخيص Memory Leaks.
2. GA4 Consent Mode v2 والتحقق من إشارات الموافقة.
3. WooCommerce Order Emails وتشخيص التسليم.

بعد الدمج يرتفع العدد من 138 إلى 141. يجب انتظار Site Quality وHugo والتصنيف والأرشيف وSEO/JSON-LD وAccessibility وLighthouse قبل الدمج.

## أولويات المحاور على main

- أدوات المطورين: 13 من 20.
- SEO: 15 من 20.
- البنية التحتية: 17 من 20.
- التجارة الإلكترونية: 14 من 20.
- إدارة المحتوى: 15 من 20.
- التحليلات وقياس الأداء: 11 من 20.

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

- [PR #198](https://github.com/gpldroid/dev-v2/pull/198)
- [Site Quality بعد الدمج](https://github.com/gpldroid/dev-v2/actions/runs/50559216389)
- [Hugo build والنشر بعد الدمج](https://github.com/gpldroid/dev-v2/actions/runs/50559216424)
- [Project Status](PROJECT_STATUS.md)
- [Content Roadmap](CONTENT_ROADMAP.md)
