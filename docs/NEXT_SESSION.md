# متابعة العمل — Larache Web Dev

آخر تحديث: 2026-12-20
المستودع: https://github.com/gpldroid/dev-v2
الفرع الأساسي: main
آخر commit منشور: b6424c332afd30f47658267a33e44d1492ee6ec6
الموقع: https://larache.xyz/

## الحالة الحالية

- 162 مقالاً على main في ثمانية محاور بعد دمج PR #209.
- Site Quality run 50570248123: نجاح.
- Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse run 50570248040: نجاح.
- Create initial release run 50570248102: نجاح.
- Smoke Tests تحققت من 51 مسار مقال حديث في Sitemap واستجابة صفحات المقالات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 77 (77/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.

## Google Search Console

- الخاصية: sc-domain:larache.xyz.
- لا تزال sitemap.php القديمة فقط مسجلة؛ يلزم إرسال https://larache.xyz/sitemap.xml يدوياً.
- آخر أرقام الخريطة القديمة: 233 web submitted و0 indexed، ورابطا صور و0 indexed، و6 warnings و0 errors.
- موصل Search Console للقراءة فقط؛ لا يستطيع إرسال Sitemap أو طلب الفهرسة.

## دفعة المحتوى الحالية

فرع المراجعة: `content/ga4-measurement-protocol-lighthouse-ci-budgets`

1. Lighthouse CI وPerformance Budgets في GitHub Actions.
2. GA4 Measurement Protocol لأحداث Server-side وOffline والتحقق من Payload.

بعد الدمج يرتفع العدد من 162 إلى 164، ويصبح لكل محور 20 مقالاً على الأقل.

## التوزيع الحالي

- تطوير الويب: 20.
- أدوات المطورين: 19.
- SEO: 20.
- البنية التحتية: 20.
- الأمن: 24.
- التجارة الإلكترونية: 20.
- إدارة المحتوى: 20.
- التحليلات: 19.

## قواعد التنفيذ

1. فرع مستقل لكل دفعة من 2–4 مقالات.
2. لا تعدّل روابط المقالات المنشورة.
3. لكل مقال Front Matter صحيح، مثال عملي، جدول مفيد، ثلاث روابط داخلية ومراجع رسمية.
4. حدّث CHANGELOG وWORKLOG وARTICLE_INVENTORY وARTICLE_CATEGORY_MAPPING وCONTENT_ROADMAP.
5. شغّل Site Quality وHugo build وtaxonomy/archive validator وSEO وJSON-LD وAccessibility وLighthouse.
6. لا تدمج قبل نجاح الفحوص.
7. بعد الدمج، تحقق من النشر الحي وSitemap ومسارات المقالات.
8. لا تخلط بين نجاح HTTP وفهرسة Google.

## مراجع

- [PR #209](https://github.com/gpldroid/dev-v2/pull/209)
- [Hugo build والنشر](https://github.com/gpldroid/dev-v2/actions/runs/50570248040)
- [Site Quality](https://github.com/gpldroid/dev-v2/actions/runs/50570248123)
- [Project Status](PROJECT_STATUS.md)
- [Content Roadmap](CONTENT_ROADMAP.md)
