# متابعة العمل — Larache Web Dev

آخر تحديث: 2026-12-20
المستودع: https://github.com/gpldroid/dev-v2
الفرع الأساسي: main
آخر commit منشور: 4e37bbbc7422729242af2adf417f262e8941a7f5
الموقع: https://larache.xyz/

## الحالة الحالية

- 141 مقالاً على main في ثمانية محاور بعد دمج PR #202.
- Hugo build وGitHub Pages deployment وSmoke Tests run 50562109682 نجحت.
- Site Quality run 50562109937 نجح.
- Create release run 50562109751 نجح.
- Lighthouse الحي: الهاتف أداء 86، الحاسوب 98؛ الوصول وأفضل الممارسات وSEO = 100.
- فحوص النشر تحققت من 30 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- فُحصت 24 صفحة من PR #190 وPR #192 وPR #197 إلى PR #202 في Search Console؛ Google لم يتعرف عليها بعد.

## Google Search Console

- الخاصية: sc-domain:larache.xyz.
- لا تزال sitemap.php القديمة فقط مسجلة؛ يلزم إرسال https://larache.xyz/sitemap.xml يدوياً.
- آخر أرقام الخريطة القديمة: 233 web submitted و0 indexed، ورابطا صور و0 indexed، و6 warnings و0 errors.
- موصل Search Console للقراءة فقط؛ لا يستطيع إرسال Sitemap أو طلب الفهرسة.

## دفعة المحتوى الحالية

فرع المراجعة: `content/devtools-performance-monitor-ga4-cross-domain-woocommerce-reviews`

1. Chrome DevTools Performance Monitor ومؤشرات CPU/DOM/JS heap.
2. GA4 Cross-Domain Measurement وUnwanted Referrals.
3. WooCommerce Product Reviews وVerified Owner.

بعد الدمج يرتفع العدد من 141 إلى 144. يجب انتظار Site Quality وHugo والتصنيف والأرشيف وSEO/JSON-LD وAccessibility وLighthouse قبل الدمج.

## أولويات المحاور على main

- أدوات المطورين: 16 من 20.
- SEO: 17 من 20.
- البنية التحتية: 19 من 20.
- التجارة الإلكترونية: 17 من 20.
- إدارة المحتوى: 17 من 20.
- التحليلات وقياس الأداء: 14 من 20.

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

- [PR #202](https://github.com/gpldroid/dev-v2/pull/202)
- [Hugo build والنشر](https://github.com/gpldroid/dev-v2/actions/runs/50562109682)
- [Site Quality](https://github.com/gpldroid/dev-v2/actions/runs/50562109937)
- [Project Status](PROJECT_STATUS.md)
- [Content Roadmap](CONTENT_ROADMAP.md)
