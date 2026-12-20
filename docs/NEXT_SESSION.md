# متابعة العمل — Larache Web Dev

آخر تحديث: 2026-12-20
المستودع: https://github.com/gpldroid/dev-v2
الفرع الأساسي: main
آخر commit منشور: f15891a35e9cdcf0a349fd227e31a9cdb27f9107
الموقع: https://larache.xyz/

## الحالة الحالية

- 150 مقالاً على main في ثمانية محاور بعد دمج PR #205.
- Site Quality run 50566426470: نجاح.
- Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse run 50566671720: نجاح.
- Create initial release run 50566671693: نجاح.
- Cloudflare Workers Builds: نجاح.
- Smoke Tests تحققت من 39 مسار مقال حديث في Sitemap واستجابة صفحات المقالات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 76 (76/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- Lighthouse في PR #205: الهاتف median 76 (64/76/77)، الحاسوب 98؛ كل فئات Accessibility وBest Practices وSEO = 100.

## Google Search Console

- الخاصية: sc-domain:larache.xyz.
- لا تزال sitemap.php القديمة فقط مسجلة؛ يلزم إرسال https://larache.xyz/sitemap.xml يدوياً.
- آخر أرقام الخريطة القديمة: 233 web submitted و0 indexed، ورابطا صور و0 indexed، و6 warnings و0 errors.
- موصل Search Console للقراءة فقط؛ لا يستطيع إرسال Sitemap أو طلب الفهرسة.

## دفعة المحتوى الحالية

فرع المراجعة: `content/devtools-rendering-http3-wp-cron`

1. Chrome DevTools Rendering panel: Paint Flashing وLayout Shift Regions وLayer Borders وFrame Rendering Stats.
2. HTTP/3 وQUIC: Alt-Svc وUDP 443 وTLS 1.3 وتحقق curl/Chrome/Cloudflare.
3. WordPress WP-Cron: Scheduling وIdempotency وWP-CLI وSystem Cron.

بعد الدمج يرتفع العدد من 150 إلى 153. يجب انتظار Site Quality وHugo والتصنيف والأرشيف وSEO/JSON-LD وAccessibility وLighthouse قبل الدمج.

## أولويات المحاور على main

- أدوات المطورين: 17 من 20.
- SEO: 18 من 20.
- البنية التحتية: 19 من 20.
- التجارة الإلكترونية: 18 من 20.
- إدارة المحتوى: 18 من 20.
- التحليلات وقياس الأداء: 16 من 20.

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

- [PR #205](https://github.com/gpldroid/dev-v2/pull/205)
- [Hugo build والنشر](https://github.com/gpldroid/dev-v2/actions/runs/50566671720)
- [Site Quality](https://github.com/gpldroid/dev-v2/actions/runs/50566426470)
- [Project Status](PROJECT_STATUS.md)
- [Content Roadmap](CONTENT_ROADMAP.md)
