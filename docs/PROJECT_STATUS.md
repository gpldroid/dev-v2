# حالة المشروع — Project Status

**آخر تحديث:** 2026-12-20 — commit `4e37bbbc7422729242af2adf417f262e8941a7f5` على `main` بعد PR #202؛ النشر وفحوص ما بعد النشر ناجحة.  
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
| النشر | ناجح ومتحقق | Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse نجحت بعد PR #202. |
| المحتوى | 141 مقالاً | ثمانية محاور تحريرية؛ PR #202 آخر دفعة مدمجة. |

## تصنيفات المقالات

- تضم `main` حالياً 141 مقالاً في ثمانية محاور، ولكل مقال تصنيف رئيسي واحد.
- PR #192 أضاف hreflang وHTTP Cache-Control/ETag وصور WordPress المتجاوبة.
- PR #194 أضاف أدلة Core Web Vitals: INP وLCP وCLS.
- PR #197 أضاف GA4 DebugView وWooCommerce Shipping Zones وWordPress Roles/Capabilities.
- PR #198 أضاف Chrome DevTools Coverage وGA4 Custom Dimensions/Metrics وWooCommerce Coupon Restrictions.
- PR #199 أضاف XML Sitemap وDNSSEC وWordPress REST API Application Passwords.
- PR #200 أضاف Pagination SEO وCAA وWordPress Multisite.
- PR #201 أضاف Chrome DevTools Local Overrides وGA4 Data Retention وWooCommerce Product CSV.
- PR #202 أضاف Chrome DevTools Heap Snapshots وGA4 Consent Mode v2 وWooCommerce Order Emails.
- التوزيع الحالي: تطوير الويب 20، أدوات المطورين 16، SEO 17، البنية التحتية 19، الأمن 24، التجارة الإلكترونية 17، إدارة المحتوى 17، التحليلات 14.

## آخر فحوص PR #202 والنشر

| الفحص | Run | النتيجة |
|---|---:|---|
| Hugo build + GitHub Pages deployment + Smoke Tests | [50562109682](https://github.com/gpldroid/dev-v2/actions/runs/50562109682) | نجاح |
| Site Quality | [50562109937](https://github.com/gpldroid/dev-v2/actions/runs/50562109937) | نجاح |
| Create release | [50562109751](https://github.com/gpldroid/dev-v2/actions/runs/50562109751) | نجاح |

### نتائج Lighthouse على النطاق الحي بعد PR #202

| الفئة | الهاتف | الحاسوب |
|---|---:|---:|
| الأداء | 86 | 98 |
| سهولة الوصول | 100 | 100 |
| أفضل الممارسات | 100 | 100 |
| SEO | 100 | 100 |

- اجتازت فحوص النشر الحي 30 مسار مقال حديث، إلى جانب Sitemap والأرشيف وصفحات الأدوات.
- اجتازت جميع حدود Lighthouse المطلوبة.

## إصلاحات الوصول والنشر والأداء

- PR #183 أصلح 29 checkbox غير معنونة في أربع مقالات، وPR #184 أصلح 15 أخرى في مقالتين؛ الإجمالي 44 في ست مقالات.
- PR #186 حسّن شريط تقدم التمرير باستخدام `requestAnimationFrame` و`transform: scaleX()`.
- PR #188 ثبّت فحص Lighthouse للهاتف باستخدام وسيط ثلاث قياسات دون خفض الحدود.
- PR #196 أصلح خطأ Shell في حلقة فحص مسارات المقالات بعد النشر.
- PR #198 إلى #202 وسعت smoke tests للتحقق من وجود المقالات الحديثة في Sitemap واستجابة صفحاتها وعلامة recommended-title.

## Google Search Console

- الخاصية: `sc-domain:larache.xyz`.
- Search Console تعرض `https://larache.xyz/sitemap.php` القديمة فقط؛ آخر إرسال 2025-07-07 وآخر تنزيل 2025-04-01.
- الخريطة القديمة: 233 رابط web مرسلاً و0 مفهرس، ورابطا صور و0 مفهرس، و6 تحذيرات و0 أخطاء.
- فُحصت 24 صفحة من PR #190 وPR #192 وPR #197 إلى PR #202؛ Google لم يتعرف على عناوين URL عند آخر URL Inspection، وكانت حالات robots/fetch/indexing غير محددة.
- `robots.txt` يعلن `https://larache.xyz/sitemap.xml`، لكن يجب على مالك الموقع إرسال هذه الخريطة يدوياً من Search Console. موصل القراءة لا يدعم إرسال Sitemap أو طلب الفهرسة.
- لا تُعتبر استجابة HTTP أو إضافة الرابط إلى Sitemap دليلاً على فهرسة Google.

## دفعة جديدة قيد المراجعة

- الفرع: `content/devtools-performance-monitor-ga4-cross-domain-woocommerce-reviews`.
- Chrome DevTools Performance Monitor.
- GA4 Cross-Domain Measurement وUnwanted Referrals.
- WooCommerce Product Reviews وVerified Owner.
- العدد على `main`: 141؛ يصبح 144 بعد الدمج والنشر فقط.
