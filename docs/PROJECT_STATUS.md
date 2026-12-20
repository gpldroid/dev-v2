# حالة المشروع — Project Status

**آخر تحديث:** 2026-12-20 — commit `79a31f78f22b53fd6ebb366ff823ad47dad68e6b` على `main` بعد دمج PR #198؛ بناء Hugo وSite Quality ناجحان، والنشر الحي قيد التحقق.  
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
| النشر | ناجح ومتحقق | Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse نجحت بعد PR #197. |
| المحتوى | 129 مقالاً | ثمانية محاور تحريرية؛ PR #198 آخر دفعة مدمجة. |

## تصنيفات المقالات

- تضم `main` حالياً 129 مقالاً في ثمانية محاور، ولكل مقال تصنيف رئيسي واحد.
- PR #192 أضاف hreflang وHTTP Cache-Control/ETag وصور WordPress المتجاوبة.
- PR #194 أضاف أدلة Core Web Vitals: INP وLCP وCLS.
- PR #197 أضاف GA4 DebugView وWooCommerce Shipping Zones وWordPress Roles/Capabilities. PR #198 أضاف Chrome DevTools Coverage وGA4 Custom Definitions وWooCommerce Coupons.
- التوزيع الحالي: تطوير الويب 20، أدوات المطورين 13، SEO 15، البنية التحتية 17، الأمن 24، التجارة الإلكترونية 14، إدارة المحتوى 15، التحليلات 11.
- لا تتغير روابط المقالات الدائمة عند تحديث التصنيفات أو الأرشيفات.

## آخر فحوص PR #197 والنشر

| الفحص | Run | النتيجة |
|---|---:|---|
| Site Quality بعد الدمج | [50558354304](https://github.com/gpldroid/dev-v2/actions/runs/50558354304) | نجاح |
| Hugo build + taxonomy + SEO + JSON-LD + Accessibility + deployment + Smoke Tests + Lighthouse | [50558354355](https://github.com/gpldroid/dev-v2/actions/runs/50558354355) | نجاح |
| Create release | [50558354312](https://github.com/gpldroid/dev-v2/actions/runs/50558354312) | نجاح |

### نتائج Lighthouse على النطاق الحي بعد PR #197

| الفئة | الهاتف | الحاسوب |
|---|---:|---:|
| الأداء | 87 | 99 |
| سهولة الوصول | 100 | 100 |
| أفضل الممارسات | 100 | 100 |
| SEO | 100 | 100 |

- الهاتف: FCP 1.7s، LCP 3.9s، TBT 0ms، CLS 0، Speed Index 2.0s.
- الحاسوب: FCP 0.5s، LCP 1.0s، TBT 0ms، CLS 0، Speed Index 0.7s.
- اجتازت اختبارات النشر الحي وفحوص المسارات الإدارية والمقالات التي تغطيها قائمة smoke tests.

## إصلاحات الوصول والنشر والأداء

- PR #183 أصلح 29 checkbox غير معنونة في أربع مقالات، وPR #184 أصلح 15 أخرى في مقالتين؛ الإجمالي 44 في ست مقالات.
- PR #186 حسّن شريط تقدم التمرير باستخدام `requestAnimationFrame` و`transform: scaleX()`.
- PR #188 ثبّت فحص Lighthouse للهاتف باستخدام وسيط ثلاث قياسات دون خفض الحدود.
- PR #196 أصلح خطأ Shell في حلقة فحص مسارات المقالات بعد النشر؛ نجحت smoke tests بعد دمجه.

## Google Search Console

- الخاصية: `sc-domain:larache.xyz`.
- آخر حالة معروفة: Search Console تعرض `https://larache.xyz/sitemap.php` القديمة فقط؛ آخر إرسال 2025-07-07 وآخر تنزيل 2025-04-01.
- الخريطة القديمة: 233 رابط web مرسلاً و0 مفهرس، ورابطا صور و0 مفهرس، و6 تحذيرات و0 أخطاء.
- فُحصت تسعة عناوين من PR #190 وPR #192 وPR #197؛ Google لم يتعرف عليها عند URL Inspection في وقت الفحص، وحالة robots/fetch/indexing لم تكن محددة في رد الفحص.
- `robots.txt` يعلن `https://larache.xyz/sitemap.xml`، لكن يجب على مالك الموقع إرسال هذه الخريطة يدوياً من Search Console. موصل القراءة لا يدعم إرسال Sitemap أو طلب الفهرسة.
- لا تُعتبر استجابة HTTP أو إضافة الرابط إلى Sitemap دليلاً على فهرسة Google.

## دفعة جديدة قيد المراجعة

- الفرع: `content/xml-sitemap-dnssec-wordpress-rest-api`.
- XML Sitemap validation وSitemap Index.
- DNSSEC وDS Record validation.
- WordPress REST API Application Passwords.
- العدد على `main`: 129؛ يصبح 132 بعد الدمج والنشر فقط.
