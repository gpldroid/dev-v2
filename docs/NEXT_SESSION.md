# متابعة العمل — Larache Web Dev

آخر تحديث: 2026-12-20
المستودع: https://github.com/gpldroid/dev-v2
الفرع الأساسي: main
آخر commit منشور: 3dbe00d7f092afe2a22500568c76a2541de8e13a
الموقع: https://larache.xyz/

## الحالة الحالية

- 153 مقالاً على main في ثمانية محاور بعد دمج PR #206.
- Site Quality run 50567721062: نجاح.
- Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse run 50567721027: نجاح.
- Create initial release run 50567721026: نجاح.
- Cloudflare Workers Builds: نجاح.
- Smoke Tests تحققت من 42 مسار مقال حديث في Sitemap واستجابة صفحات المقالات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 76 (77/76/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- Lighthouse في PR #206: الهاتف median 76 (77/76/76)، الحاسوب 98؛ كل فئات Accessibility وBest Practices وSEO = 100.

## Google Search Console

- الخاصية: sc-domain:larache.xyz.
- لا تزال sitemap.php القديمة فقط مسجلة؛ يلزم إرسال https://larache.xyz/sitemap.xml يدوياً.
- آخر أرقام الخريطة القديمة: 233 web submitted و0 indexed، ورابطا صور و0 indexed، و6 warnings و0 errors.
- موصل Search Console للقراءة فقط؛ لا يستطيع إرسال Sitemap أو طلب الفهرسة.

## دفعة المحتوى الحالية

فرع المراجعة: `content/ga4-channel-groups-gsc-regex-woocommerce-cart-fragments`

1. GA4 Custom Channel Groups وتصنيف مصادر الزيارات.
2. Search Console Regex Filters باستخدام RE2 لتحليل Queries وPages.
3. WooCommerce Cart Fragments وMini Cart Performance.

بعد الدمج يرتفع العدد من 153 إلى 156. يجب انتظار Site Quality وHugo والتصنيف والأرشيف وSEO/JSON-LD وAccessibility وLighthouse قبل الدمج.

## أولويات المحاور على main

- أدوات المطورين: 18 من 20.
- SEO: 18 من 20.
- البنية التحتية: 20 من 20.
- التجارة الإلكترونية: 19 من 20.
- إدارة المحتوى: 19 من 20.
- التحليلات وقياس الأداء: 17 من 20.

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

- [PR #206](https://github.com/gpldroid/dev-v2/pull/206)
- [Hugo build والنشر](https://github.com/gpldroid/dev-v2/actions/runs/50567721027)
- [Site Quality](https://github.com/gpldroid/dev-v2/actions/runs/50567721062)
- [Project Status](PROJECT_STATUS.md)
- [Content Roadmap](CONTENT_ROADMAP.md)
