# متابعة العمل — Larache Web Dev

آخر تحديث: 2026-12-20
المستودع: https://github.com/gpldroid/dev-v2
الفرع الأساسي: main
آخر commit منشور: 9f35a9defa3ddcda6c895710d027822fbd70d855
الموقع: https://larache.xyz/

## الحالة الحالية

- 156 مقالاً على main في ثمانية محاور بعد دمج PR #207.
- Site Quality run 50568426161: نجاح.
- Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse run 50568426126: نجاح.
- Create initial release run 50568426244: نجاح.
- Cloudflare Workers Builds: نجاح.
- Smoke Tests تحققت من 45 مسار مقال حديث في Sitemap واستجابة صفحات المقالات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 76 (68/76/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- Lighthouse في PR #207: الهاتف median 76 (77/76/76)، الحاسوب 98؛ كل فئات Accessibility وBest Practices وSEO = 100.

## Google Search Console

- الخاصية: sc-domain:larache.xyz.
- لا تزال sitemap.php القديمة فقط مسجلة؛ يلزم إرسال https://larache.xyz/sitemap.xml يدوياً.
- آخر أرقام الخريطة القديمة: 233 web submitted و0 indexed، ورابطا صور و0 indexed، و6 warnings و0 errors.
- موصل Search Console للقراءة فقط؛ لا يستطيع إرسال Sitemap أو طلب الفهرسة.

## دفعة المحتوى الحالية

فرع المراجعة: `content/devtools-application-wp-child-themes-ga4-data-api`

1. Chrome DevTools Application panel: Manifest وService Workers وCookies وStorage.
2. WordPress Child Themes وTemplate Hierarchy وtheme.json.
3. GA4 Data API Quotas وrunReport وPropertyQuota وPagination.

بعد الدمج يرتفع العدد من 156 إلى 159. يجب انتظار Site Quality وHugo والتصنيف والأرشيف وSEO/JSON-LD وAccessibility وLighthouse قبل الدمج.

## أولويات المحاور على main

- أدوات المطورين: 18 من 20.
- SEO: 19 من 20.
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

- [PR #207](https://github.com/gpldroid/dev-v2/pull/207)
- [Hugo build والنشر](https://github.com/gpldroid/dev-v2/actions/runs/50568426126)
- [Site Quality](https://github.com/gpldroid/dev-v2/actions/runs/50568426161)
- [Project Status](PROJECT_STATUS.md)
- [Content Roadmap](CONTENT_ROADMAP.md)
