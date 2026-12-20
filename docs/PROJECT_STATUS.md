# حالة المشروع — Project Status

**آخر تحديث:** 2026-12-20 — commit `fe25cf9e998b2451fa1809661bf2e6071d636a5e` على `main` بعد PR #201؛ النشر وفحوص ما بعد النشر ناجحة.  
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
| النشر | ناجح ومتحقق | Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse نجحت بعد PR #201. |
| المحتوى | 138 مقالاً | ثمانية محاور تحريرية؛ PR #201 آخر دفعة مدمجة. |

## تصنيفات المقالات

- تضم `main` حالياً 138 مقالاً في ثمانية محاور، ولكل مقال تصنيف رئيسي واحد.
- PR #192 أضاف hreflang وHTTP Cache-Control/ETag وصور WordPress المتجاوبة.
- PR #194 أضاف أدلة Core Web Vitals: INP وLCP وCLS.
- PR #197 أضاف GA4 DebugView وWooCommerce Shipping Zones وWordPress Roles/Capabilities.
- PR #198 أضاف Chrome DevTools Coverage وGA4 Custom Dimensions/Metrics وWooCommerce Coupon Restrictions.
- PR #199 أضاف XML Sitemap وDNSSEC وWordPress REST API Application Passwords.
- PR #200 أضاف Pagination SEO وCAA وWordPress Multisite.
- PR #201 أضاف Chrome DevTools Local Overrides وGA4 Data Retention وWooCommerce Product CSV.
- التوزيع الحالي: تطوير الويب 20، أدوات المطورين 15، SEO 17، البنية التحتية 19، الأمن 24، التجارة الإلكترونية 16، إدارة المحتوى 17، التحليلات 13.

## آخر فحوص PR #201 والنشر

| الفحص | Run | النتيجة |
|---|---:|---|
| Site Quality بعد الدمج | [50561241313](https://github.com/gpldroid/dev-v2/actions/runs/50561241313) | نجاح |
| Hugo build + taxonomy + SEO + JSON-LD + Accessibility + deployment + Smoke Tests + Lighthouse | [50561241332](https://github.com/gpldroid/dev-v2/actions/runs/50561241332) | نجاح |
| Create release | [50561241234](https://github.com/gpldroid/dev-v2/actions/runs/50561241234) | نجاح |

### نتائج Lighthouse على النطاق الحي بعد PR #201

| الفئة | الهاتف | الحاسوب |
|---|---:|---:|
| الأداء | 87 | 99 |
| سهولة الوصول | 100 | 100 |
| أفضل الممارسات | 100 | 100 |
| SEO | 100 | 100 |

- الهاتف: FCP 1.6s، LCP 4.0s، TBT 0ms، CLS 0، Speed Index 1.8s.
- الحاسوب: FCP 0.5s، LCP 1.0s، TBT 0ms، CLS 0، Speed Index 0.6s.
- اجتازت اختبارات النشر الحي للمسارات الإدارية والمقالات التي تغطيها قائمة smoke tests.

## إصلاحات الوصول والنشر والأداء

- PR #183 أصلح 29 checkbox غير معنونة في أربع مقالات، وPR #184 أصلح 15 أخرى في مقالتين؛ الإجمالي 44 في ست مقالات.
- PR #186 حسّن شريط تقدم التمرير باستخدام `requestAnimationFrame` و`transform: scaleX()`.
- PR #188 ثبّت فحص Lighthouse للهاتف باستخدام وسيط ثلاث قياسات دون خفض الحدود.
- PR #196 أصلح خطأ Shell في حلقة فحص مسارات المقالات بعد النشر؛ نجحت smoke tests بعد دمجه.
- PR #198 و#199 و#200 و#201 وسعت smoke tests للتحقق من وجود المقالات الحديثة في Sitemap واستجابة صفحاتها وعلامة recommended-title.

## Google Search Console

- الخاصية: `sc-domain:larache.xyz`.
- Search Console تعرض `https://larache.xyz/sitemap.php` القديمة فقط؛ آخر إرسال 2025-07-07 وآخر تنزيل 2025-04-01.
- الخريطة القديمة: 233 رابط web مرسلاً و0 مفهرس، ورابطا صور و0 مفهرس، و6 تحذيرات و0 أخطاء.
- فُحصت 21 صفحة من PR #190 وPR #192 وPR #197 وPR #198 وPR #199 وPR #200 وPR #201؛ Google لم يتعرف على عناوين URL عند آخر URL Inspection، وكانت حالات robots/fetch/indexing غير محددة.
- `robots.txt` يعلن `https://larache.xyz/sitemap.xml`، لكن يجب على مالك الموقع إرسال هذه الخريطة يدوياً من Search Console. موصل القراءة لا يدعم إرسال Sitemap أو طلب الفهرسة.
- لا تُعتبر استجابة HTTP أو إضافة الرابط إلى Sitemap دليلاً على فهرسة Google.

## دفعة جديدة قيد المراجعة

- الفرع: `content/devtools-memory-ga4-consent-woocommerce-emails`.
- Chrome DevTools Heap Snapshots وتشخيص Memory Leaks.
- GA4 Consent Mode v2 والتحقق من إشارات الموافقة.
- WooCommerce Order Emails وتشخيص التسليم.
- العدد على `main`: 138؛ يصبح 141 بعد الدمج والنشر فقط.
