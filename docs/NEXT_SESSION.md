# متابعة العمل — Larache Web Dev

آخر تحديث: 2026-12-20
المستودع: https://github.com/gpldroid/dev-v2
الفرع الأساسي: main
آخر commit منشور: 8aaf6d610d0fc978e9fde8409e4eec90d2435e9e
الموقع: https://larache.xyz/

## الحالة الحالية

- 159 مقالاً على main في ثمانية محاور بعد دمج PR #208.
- Site Quality run 50569517972: نجاح.
- Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse run 50569517945: نجاح.
- Create initial release run 50569517923: نجاح.
- Cloudflare Workers Builds: نجاح.
- Smoke Tests تحققت من 48 مسار مقال حديث في Sitemap واستجابة صفحات المقالات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 77 (77/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- Lighthouse في PR #208: الهاتف median 76 (76/77/76)، الحاسوب 98؛ كل فئات Accessibility وBest Practices وSEO = 100.

## Google Search Console

- الخاصية: sc-domain:larache.xyz.
- لا تزال sitemap.php القديمة فقط مسجلة؛ يلزم إرسال https://larache.xyz/sitemap.xml يدوياً.
- آخر أرقام الخريطة القديمة: 233 web submitted و0 indexed، ورابطا صور و0 indexed، و6 warnings و0 errors.
- موصل Search Console للقراءة فقط؛ لا يستطيع إرسال Sitemap أو طلب الفهرسة.

## دفعة المحتوى الحالية

فرع المراجعة: `content/ga4-reporting-identity-gsc-clicks-vs-sessions-woocommerce-stock`

1. GA4 Reporting Identity: Blended وObserved وDevice-Based وData Thresholds.
2. Search Console Clicks vs GA4 Sessions: التوقيت والنطاق وCanonical وConsent.
3. WooCommerce Stock Management وHold Stock وBackorders وOverselling.

بعد الدمج يرتفع العدد من 159 إلى 162. يجب انتظار Site Quality وHugo والتصنيف والأرشيف وSEO/JSON-LD وAccessibility وLighthouse قبل الدمج.

## أولويات المحاور على main

- أدوات المطورين: 19 من 20.
- SEO: 19 من 20.
- البنية التحتية: 20 من 20.
- التجارة الإلكترونية: 19 من 20.
- إدارة المحتوى: 20 من 20.
- التحليلات وقياس الأداء: 18 من 20.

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

- [PR #208](https://github.com/gpldroid/dev-v2/pull/208)
- [Hugo build والنشر](https://github.com/gpldroid/dev-v2/actions/runs/50569517945)
- [Site Quality](https://github.com/gpldroid/dev-v2/actions/runs/50569517972)
- [Project Status](PROJECT_STATUS.md)
- [Content Roadmap](CONTENT_ROADMAP.md)


## متابعة PR #210 بعد إعادة التسوية

- PR #210 اجتاز Site Quality وHugo build وtaxonomy/archive validation وSEO/JSON-LD وAccessibility وLighthouse على commit `13cce01f7a8210dfba2bb18047c1a79232d9ed90`.
- تعذر دمجه مباشرة لأن فرعه متباعد عن main ولأن موضوع GA4 Measurement Protocol موجود بالفعل على main.
- فرع بديل موحد: `content/pr210-rebased-consolidated`؛ يحتفظ بمقال Lighthouse CI، ويضيف alias لمسار GA4 المقترح إلى المقال الأساسي، ويحدث الجرد وسجلات المشروع إلى 165 مقالاً.
- يجب تشغيل Site Quality وHugo وLighthouse على هذا الفرع قبل الدمج، ثم التحقق من نشر المسارين والـ sitemap.
