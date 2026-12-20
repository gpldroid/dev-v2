# حالة المشروع — Project Status

**آخر تحديث:** 2026-12-20 — commit `b6424c332afd30f47658267a33e44d1492ee6ec6` على `main` بعد PR #209؛ النشر وفحوص ما بعد النشر ناجحة.  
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
| النشر | ناجح ومتحقق | Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse نجحت فحوص PR #206 ناجحة؛ تحقق النشر الحي بعد الدمج جارٍ. |
| المحتوى | 162 مقالاً | ثمانية محاور تحريرية؛ PR #209 آخر دفعة مدمجة ومنشورة. |

## تصنيفات المقالات

- تضم `main` حالياً 153 مقالاً في ثمانية محاور، ولكل مقال تصنيف رئيسي واحد.
- PR #192 أضاف hreflang وHTTP Cache-Control/ETag وصور WordPress المتجاوبة.
- PR #194 أضاف أدلة Core Web Vitals: INP وLCP وCLS.
- PR #197 أضاف GA4 DebugView وWooCommerce Shipping Zones وWordPress Roles/Capabilities.
- PR #198 أضاف Chrome DevTools Coverage وGA4 Custom Dimensions/Metrics وWooCommerce Coupon Restrictions.
- PR #199 أضاف XML Sitemap وDNSSEC وWordPress REST API Application Passwords.
- PR #200 أضاف Pagination SEO وCAA وWordPress Multisite.
- PR #201 أضاف Chrome DevTools Local Overrides وGA4 Data Retention وWooCommerce Product CSV.
- PR #202 أضاف Chrome DevTools Heap Snapshots وGA4 Consent Mode v2 وWooCommerce Order Emails.
- PR #203 أضاف Chrome DevTools Performance Monitor وGA4 User-ID وWooCommerce Product Reviews.
- PR #204 أضاف Chrome DevTools Recorder وGA4 Attribution Models وWordPress Custom Post Types.
- PR #205 أضاف GA4 Audiences وGoogle Crawl Budget وWooCommerce HPOS.
- PR #206 أضاف Chrome DevTools Rendering وHTTP/3 وWordPress WP-Cron.
- PR #207 أضاف GA4 Custom Channel Groups وSearch Console Regex وWooCommerce Cart Fragments.
- PR #208 أضاف Chrome DevTools Application وWordPress Child Themes وGA4 Data API.\n- PR #209 أضاف GA4 Reporting Identity وSearch Console Clicks vs Sessions وWooCommerce Stock Management.
- التوزيع الحالي: تطوير الويب 20، أدوات المطورين 18، SEO 18، البنية التحتية 20، الأمن 24، التجارة الإلكترونية 19، إدارة المحتوى 19، التحليلات 17.

## آخر فحوص PR #209 والنشر الحي

| الفحص | Run | النتيجة |
|---|---:|---|
| Hugo build + GitHub Pages deployment + Smoke Tests | [50570248040](https://github.com/gpldroid/dev-v2/actions/runs/50570248040) | نجاح |
| Site Quality | [50570248123](https://github.com/gpldroid/dev-v2/actions/runs/50570248123) | نجاح |
| Create release | [50568426244](https://github.com/gpldroid/dev-v2/actions/runs/50568426244) | نجاح |

### نتائج Lighthouse بعد PR #208

| الفئة | الهاتف | الحاسوب |
|---|---:|---:|
| الأداء | 76 | 98 |
| سهولة الوصول | 100 | 100 |
| أفضل الممارسات | 100 | 100 |
| SEO | 100 | 100 |

- الهاتف: وسيط الأداء من ثلاث قياسات (68، 76، 76)؛ CLS 0.
- الحاسوب: الأداء 98؛ CLS 0.
- اجتازت فحوص النشر الحي 51 مسار مقال حديث، إلى جانب Sitemap والأرشيف وصفحات الأدوات.
- اجتازت جميع حدود Lighthouse المطلوبة؛ نتيجة الهاتف أقل من القياس السابق وتستحق المراقبة في الدفعات التالية.

## إصلاحات الوصول والنشر والأداء

- PR #183 أصلح 29 checkbox غير معنونة في أربع مقالات، وPR #184 أصلح 15 أخرى في مقالتين؛ الإجمالي 44 في ست مقالات.
- PR #186 حسّن شريط تقدم التمرير باستخدام `requestAnimationFrame` و`transform: scaleX()`.
- PR #188 ثبّت فحص Lighthouse للهاتف باستخدام وسيط ثلاث قياسات دون خفض الحدود.
- PR #196 أصلح خطأ Shell في حلقة فحص مسارات المقالات بعد النشر.
- PR #198 إلى #203 وسعت smoke tests للتحقق من وجود المقالات الحديثة في Sitemap واستجابة صفحاتها وعلامة recommended-title.

## Google Search Console

- الخاصية: `sc-domain:larache.xyz`.
- Search Console تعرض `https://larache.xyz/sitemap.php` القديمة فقط؛ آخر إرسال 2025-07-07 وآخر تنزيل 2025-04-01.
- الخريطة القديمة: 233 رابط web مرسلاً و0 مفهرس، ورابطا صور و0 مفهرس، و6 تحذيرات و0 أخطاء.
- فُحصت 27 صفحة من PR #190 وPR #192 وPR #197 إلى PR #203؛ Google لم يتعرف على عناوين URL عند آخر URL Inspection، وكانت حالات robots/fetch/indexing غير محددة.
- `robots.txt` يعلن `https://larache.xyz/sitemap.xml`، لكن يجب على مالك الموقع إرسال هذه الخريطة يدوياً من Search Console. موصل القراءة لا يدعم إرسال Sitemap أو طلب الفهرسة.
- لا تُعتبر استجابة HTTP أو إضافة الرابط إلى Sitemap دليلاً على فهرسة Google.

## دفعة جديدة قيد المراجعة

- الفرع: `content/ga4-channel-groups-gsc-regex-woocommerce-cart-fragments`.
- GA4 Custom Channel Groups وتصنيف مصادر الزيارات.
- Search Console Regex Filters لتحليل Queries وPages.
- WooCommerce Cart Fragments وMini Cart Performance.
- العدد على `main`: 159؛ يصبح 162 بعد الدمج والنشر فقط.
