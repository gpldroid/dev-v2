# حالة المشروع — Project Status

**آخر تحديث:** 2026-12-20 — commit `271dd77f3bbfb121463b8d3a4eebe1d2e7a07925` على `main` بعد دمج PR #197؛ نشر GitHub Pages واجتاز smoke tests، وLighthouse النهائي قيد الإكمال.  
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
| النشر | تحقق CI | PR #196 أصلح حلقة Shell في smoke tests؛ Site Quality وHugo وGitHub Pages وsmoke tests وLighthouse على main نجحت. |
| المحتوى | 126 مقالاً | ثمانية محاور تحريرية؛ دفعة PR #197 منشورة في main. |

## تصنيفات المقالات

- تضم main حالياً 126 مقالاً في ثمانية محاور، ولكل مقال تصنيف رئيسي واحد. فرع المحتوى الحالي يضيف ثلاثة مقالات جديدة، ولا تُعد منشورة حتى دمجها ونشرها.
- PR #192 أضاف hreflang وHTTP Cache-Control/ETag وصور WordPress المتجاوبة.
- PR #194 أضاف أدلة Core Web Vitals: INP وLCP وCLS، ورفع العدد إلى 123. PR #196 أصلح فشل smoke test بعد النشر. PR #197 أضاف GA4 DebugView وWooCommerce Shipping Zones وWordPress Roles، ليصبح العدد 126.
- التوزيع الحالي: تطوير الويب 20، أدوات المطورين 12، SEO 15، البنية التحتية 17، الأمن 24، التجارة الإلكترونية 12، إدارة المحتوى 14، التحليلات 9.
- لا تتغير روابط المقالات الدائمة عند تحديث التصنيفات أو الأرشيفات.

## آخر فحوص PR #194 والنشر

| الفحص | Run | النتيجة |
|---|---:|---|
| Site Quality على PR #194 | [50556465915](https://github.com/gpldroid/dev-v2/actions/runs/50556465915) | نجاح |
| Hugo build وLighthouse على PR #194 | [50556465962](https://github.com/gpldroid/dev-v2/actions/runs/50556465962) | نجاح |
| Site Quality بعد دمج PR #194 | [50557302854](https://github.com/gpldroid/dev-v2/actions/runs/50557302854) | نجاح |
| Site Quality بعد PR #197 | [50558354304](https://github.com/gpldroid/dev-v2/actions/runs/50558354304) | نجاح |
| Hugo build وGitHub Pages بعد PR #197 | [50558354355](https://github.com/gpldroid/dev-v2/actions/runs/50558354355) | نشر وSmoke Tests ناجحة؛ Lighthouse المحلي قيد الإكمال |
| Hugo build وGitHub Pages بعد PR #194 | [50557302907](https://github.com/gpldroid/dev-v2/actions/runs/50557302907) | فشل smoke test بسبب Shell syntax؛ أصلحه PR #196 |
| Site Quality بعد PR #196 | [50557712921](https://github.com/gpldroid/dev-v2/actions/runs/50557712921) | نجاح |
| Hugo build وGitHub Pages بعد PR #196 | [50557712847](https://github.com/gpldroid/dev-v2/actions/runs/50557712847) | نجاح |
| إنشاء الإصدار | [50557302910](https://github.com/gpldroid/dev-v2/actions/runs/50557302910) | نجاح |

### دفعة Core Web Vitals — PR #194

- INP: تشخيص Input Delay وProcessing وPresentation وتحسين استجابة التفاعل.
- LCP: تحديد عنصر LCP وتحسين اكتشاف صورة Hero وأولوية تحميلها وsrcset/sizes.
- CLS: تشخيص التحولات الناتجة عن الصور والخطوط والإعلانات والمحتوى الديناميكي وحجز المساحة.
- تمت إضافة المقالات الثلاثة إلى سجل التصنيف والجرد وخارطة المحتوى ومدقق الجودة واختبارات النشر.
- المقالات: `2026-12-19-inp-interaction-responsiveness-diagnostics.md`، `2026-12-19-lcp-image-priority-responsive-loading.md`، `2026-12-19-cls-layout-shift-debugging.md`.

### دفعات المحتوى PR #192 وPR #194 وPR #197

- PR #192: hreflang وHTTP Cache-Control/ETag وصور WordPress المتجاوبة.
- PR #194: أدلة INP وLCP وCLS.
- PR #197: GA4 DebugView وWooCommerce Shipping Zones وWordPress Roles.
- إجمالي المقالات على main: 126.
- PR #196 أضاف اختبارات نشر حي لهذه المقالات الثلاثة إلى قائمة smoke tests التي تشمل مقالات Core Web Vitals.

## نتائج Lighthouse المرجعية

آخر نتيجة منشورة مرصودة قبل PR #194 على commit `6fbf3ba4b408d0605a5001abecd0461005630ad1`:

| الفئة | الهاتف | الحاسوب |
|---|---:|---:|
| الأداء | 86 | 99 |
| سهولة الوصول | 100 | 100 |
| أفضل الممارسات | 100 | 100 |
| SEO | 100 | 100 |

- الهاتف: FCP 2.1s، LCP 3.4s، TBT 190ms، CLS 0، Speed Index 2.6s.
- الحاسوب: FCP 0.5s، LCP 1.0s، TBT 0ms، CLS 0، Speed Index 0.6s.
- بعد إصلاح PR #196، نجحت جميع اختبارات النشر الحي؛ ارتفع أداء الهاتف من 80 إلى 86 والحاسوب من 98 إلى 99، مع بقاء الوصول وأفضل الممارسات وSEO عند 100.

## Google Search Console

- الخاصية: `sc-domain:larache.xyz`.
- آخر حالة معروفة: Search Console تعرض `https://larache.xyz/sitemap.php` القديمة فقط؛ آخر إرسال 2025-07-07 وآخر تنزيل 2025-04-01.
- الخريطة القديمة: 233 رابط web مرسلاً و0 مفهرس، ورابطا صور و0 مفهرس، و6 تحذيرات و0 أخطاء.
- فُحصت ستة عناوين من PR #190 وPR #192؛ Google لم يتعرف عليها عند URL Inspection في وقت الفحص.
- `robots.txt` يعلن `https://larache.xyz/sitemap.xml`، لكن يجب على مالك الموقع إرسال هذه الخريطة يدوياً من Search Console. موصل القراءة لا يدعم إرسال Sitemap أو طلب الفهرسة.
- لا تُعتبر استجابة HTTP أو إضافة الرابط إلى Sitemap دليلاً على فهرسة Google.

## إصلاحات الوصول وتحسين الأداء السابقة

- PR #183 أصلح 29 checkbox غير معنونة في أربع مقالات، وPR #184 أصلح 15 أخرى في مقالتين؛ الإجمالي 44 في ست مقالات.
- PR #186 حسّن شريط تقدم التمرير باستخدام `requestAnimationFrame` و`transform: scaleX()`.
- PR #188 ثبّت فحص Lighthouse للهاتف باستخدام وسيط ثلاث قياسات دون خفض الحدود.


## دفعة مقالات جديدة قيد المراجعة

- فرع المحتوى: `content/ga4-debugview-woocommerce-shipping-wordpress-roles-v2`.
- الموضوعات: GA4 DebugView، WooCommerce Shipping Zones، WordPress Roles and Capabilities.
- العدد الحالي على main: 123؛ يصبح 126 فقط بعد دمج الدفعة الجديدة ونشرها بنجاح.


### مقالات قيد المراجعة (غير منشورة بعد)

- GA4 DebugView والتحقق من الأحداث.
- WooCommerce Shipping Zones وFlat Rate وFree Shipping.
- WordPress Roles and Capabilities ومبدأ أقل امتياز.
- فرع العمل: `content/ga4-debugview-woocommerce-shipping-wordpress-roles-v2`.
- العدد على main يبقى 123 حتى نجاح الدمج والنشر؛ الجرد داخل فرع PR candidate يحصي 126.


## دفعة جديدة قيد المراجعة

- Chrome DevTools Coverage لتحديد JavaScript وCSS غير المستخدم.
- GA4 Custom Dimensions وCustom Metrics واختيار Scope.
- WooCommerce Coupon Restrictions وUsage Limits.
- فرع العمل: `content/devtools-coverage-ga4-custom-definitions-woocommerce-coupons`؛ العدد المقترح 129 بعد الدمج.
