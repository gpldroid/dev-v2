# متابعة العمل — Larache Web Dev

آخر تحديث: 2026-12-20
المستودع: https://github.com/gpldroid/dev-v2
الفرع الأساسي: main
آخر commit منشور: 271dd77f3bbfb121463b8d3a4eebe1d2e7a07925
الموقع: https://larache.xyz/

## الحالة الحالية

- 126 مقالاً على main في ثمانية محاور بعد دمج PR #197.
- Site Quality run 50558354304 نجح.
- Hugo build وtaxonomy وSEO وJSON-LD وAccessibility وGitHub Pages deployment وSmoke Tests وLighthouse run 50558354355 نجحت.
- Lighthouse الحي: الهاتف أداء 87، الحاسوب 99؛ الوصول وأفضل الممارسات وSEO = 100. الهاتف LCP 3.9s وTBT 0ms، الحاسوب LCP 1.0s وTBT 0ms.
- PR #196 أصلح خطأ Shell في smoke tests؛ جميع اختبارات المسارات الحية نجحت بعد الإصلاح.
- آخر PR مدمج للمحتوى: #197 (GA4 DebugView، WooCommerce Shipping Zones، WordPress Roles).

## Google Search Console

- الخاصية: sc-domain:larache.xyz.
- آخر حالة معروفة: sitemap.php القديمة فقط؛ يلزم إرسال https://larache.xyz/sitemap.xml يدوياً.
- فُحصت تسعة عناوين من PR #190 وPR #192 وPR #197؛ Google لم يتعرف عليها بعد عند URL Inspection.
- لا تدّعِ الفهرسة قبل أن تؤكدها Search Console.

## دفعة المحتوى الحالية

فرع المراجعة: `content/devtools-coverage-ga4-custom-definitions-woocommerce-coupons`

1. Chrome DevTools Coverage وتحليل JavaScript/CSS غير المستخدم.
2. GA4 Custom Dimensions وCustom Metrics واختيار Event/User/Item Scope.
3. WooCommerce Coupon Restrictions وUsage Limits.

بعد الدمج يرتفع العدد من 126 إلى 129. يجب انتظار Site Quality وHugo والتصنيف والأرشيف وSEO/JSON-LD وAccessibility وLighthouse قبل الدمج.

## أولويات المحاور على main

- أدوات المطورين: 12 من 20.
- SEO: 15 من 20.
- البنية التحتية: 17 من 20.
- التجارة الإلكترونية: 13 من 20.
- إدارة المحتوى: 15 من 20.
- التحليلات وقياس الأداء: 10 من 20.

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

- [PR #197](https://github.com/gpldroid/dev-v2/pull/197)
- [Site Quality بعد الدمج](https://github.com/gpldroid/dev-v2/actions/runs/50558354304)
- [Hugo build والنشر بعد الدمج](https://github.com/gpldroid/dev-v2/actions/runs/50558354355)
- [Project Status](PROJECT_STATUS.md)
- [Content Roadmap](CONTENT_ROADMAP.md)
