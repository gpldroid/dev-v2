# حالة المشروع — Project Status

**آخر تحديث:** 2026-12-20 — commit `d8afdd30aabafc64cbaa4c2bc0cc7c5e8048a987` على `main` بعد PR #200؛ Site Quality وHugo build ناجحان، والنشر الحي قيد التحقق.  
**المستودع:** gpldroid/dev-v2  
**الفرع الأساسي:** main  
**النطاق:** https://larache.xyz/

## ملخص الحالة الحالية

| المجال | الحالة | التفاصيل |
|---|---|---|
| الموقع العام | قائم | Hugo مع صفحات ثابتة منشورة عبر GitHub Pages. |
| صفحة 404 | موحدة بالقالب المشترك | `layouts/404.html` يرث `baseof.html` ويستخدم Header وFooter المشتركين. |
| مصدر المحتوى | مستقر | ملفات Markdown وFront Matter داخل `content/`. |
| لوحة الإدارة | تعمل ومختبرة يدوياً | Decap CMS 3.19.0 على `/admin/` مع Decap Turbo GitHub backend. |
| المصادقة والتحرير | تم التحقق | نجاح تسجيل الدخول وتعديل مقال وحفظه حسب تحقق مالك الموقع. |
| النشر | ناجح ومتحقق | Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse نجحت بعد PR #198. |
| المحتوى | 135 مقالاً | ثمانية محاور تحريرية؛ PR #200 آخر دفعة مدمجة. |

## تصنيفات المقالات

- تضم `main` حالياً 135 مقالاً في ثمانية محاور، ولكل مقال تصنيف رئيسي واحد.
- PR #192 أضاف hreflang وHTTP Cache-Control/ETag وصور WordPress المتجاوبة.
- PR #194 أضاف أدلة Core Web Vitals: INP وLCP وCLS.
- PR #197 أضاف GA4 DebugView وWooCommerce Shipping Zones وWordPress Roles/Capabilities.
- PR #198 أضاف Chrome DevTools Coverage وGA4 Custom Dimensions/Metrics وWooCommerce Coupon Restrictions.
- التوزيع الحالي: تطوير الويب 20، أدوات المطورين 14، SEO 17، البنية التحتية 19، الأمن 24، التجارة الإلكترونية 15، إدارة المحتوى 17، التحليلات 12.
- لا تتغير روابط المقالات الدائمة عند تحديث التصنيفات أو الأرشيفات.

## آخر فحوص PR #198 والنشر

| الفحص | Run | النتيجة |
|---|---:|---|
| Site Quality بعد الدمج | [50559216389](https://github.com/gpldroid/dev-v2/actions/runs/50559216389) | نجاح |
| Hugo build + taxonomy + SEO + JSON-LD + Accessibility + deployment + Smoke Tests + Lighthouse | [50559216424](https://github.com/gpldroid/dev-v2/actions/runs/50559216424) | نجاح |
| Create release | [50559216433](https://github.com/gpldroid/dev-v2/actions/runs/50559216433) | نجاح |

### نتائج Lighthouse على النطاق الحي بعد PR #198

| الفئة | الهاتف | الحاسوب |
|---|---:|---:|
| الأداء | 88 | 98 |
| سهولة الوصول | 100 | 100 |
| أفضل الممارسات | 100 | 100 |
| SEO | 100 | 100 |

- الهاتف: FCP 1.7s، LCP 3.8s، TBT 0ms، CLS 0، Speed Index 1.8s.
- الحاسوب: FCP 0.5s، LCP 1.1s، TBT 0ms، CLS 0، Speed Index 0.7s.
- اجتازت اختبارات النشر الحي للمسارات الإدارية والمقالات التي تغطيها قائمة smoke tests.

## إصلاحات الوصول والنشر والأداء

- PR #183 أصلح 29 checkbox غير معنونة في أربع مقالات، وPR #184 أصلح 15 أخرى في مقالتين؛ الإجمالي 44 في ست مقالات.
- PR #186 حسّن شريط تقدم التمرير باستخدام `requestAnimationFrame` و`transform: scaleX()`.
- PR #188 ثبّت فحص Lighthouse للهاتف باستخدام وسيط ثلاث قياسات دون خفض الحدود.
- PR #196 أصلح خطأ Shell في حلقة فحص مسارات المقالات بعد النشر؛ نجحت smoke tests بعد دمجه.
- PR #198 وسّع smoke tests لتغطي مقالات PR #197 وPR #198 في Sitemap والاستجابة وعلامة recommended-title.

## Google Search Console

- الخاصية: `sc-domain:larache.xyz`.
- Search Console تعرض `https://larache.xyz/sitemap.php` القديمة فقط؛ آخر إرسال 2025-07-07 وآخر تنزيل 2025-04-01.
- الخريطة القديمة: 233 رابط web مرسلاً و0 مفهرس، ورابطا صور و0 مفهرس، و6 تحذيرات و0 أخطاء.
- فُحصت 15 صفحة من PR #190 وPR #192 وPR #197 وPR #198 وPR #199؛ Google لم يتعرف على عناوين URL عند آخر URL Inspection، وكانت حالات robots/fetch/indexing غير محددة.
- `robots.txt` يعلن `https://larache.xyz/sitemap.xml`، لكن يجب على مالك الموقع إرسال هذه الخريطة يدوياً من Search Console. موصل القراءة لا يدعم إرسال Sitemap أو طلب الفهرسة.
- لا تُعتبر استجابة HTTP أو إضافة الرابط إلى Sitemap دليلاً على فهرسة Google.

## دفعة جديدة قيد المراجعة

- الفرع: `content/devtools-local-overrides-ga4-retention-woocommerce-csv`.
- Chrome DevTools Local Overrides وRequest Blocking.
- GA4 Data Retention وData Deletion.
- WooCommerce Product CSV Import/Export.
- العدد على `main`: 135؛ يصبح 138 بعد الدمج والنشر فقط.
