## سياسة النشر الجديدة — 2027-01-02 (مقترحة في PR)

- إنتاج الفيديو: يدوي واختياري فقط؛ workflow الفيديو يحتفظ بـ `workflow_dispatch` فقط، وأزيلت مشغلات `schedule` و`push`.
- إنتاج المقالات: workflow مستقل يومي مع تشغيل يدوي اختياري؛ ينشر المقالات التي تجتاز فحوص الجودة وبناء Hugo، ثم يطلق بناء/نشر الموقع صراحة.
- لا يُعد هذا التغيير مفعّلاً على `main` قبل دمج PR واجتياز CI. لم تُنفذ بعد دفعة نشر حقيقية باستخدام النموذج المحلي.
- المعايير التحريرية: الكاتب عماد لمراني، أسلوب عربي إنساني، عناوين موجزة، H1 واحد من القالب، H2/H3 منظم، SEO، أغلفة اجتماعية بشعار الموقع، وأزرار نسخ للأكواد.
- فهرسة العناوين تشمل ملفات Markdown في الأقسام الأربعة مع تطبيع عربي وكشف تقريبي للتشابه؛ إعادة المحاولة معزولة لكل مقال.

# حالة المشروع — Project Status

**آخر تحديث:** 2027-01-02 — PR مقترح يفصل إنتاج الفيديو اليدوي عن نشر المقالات الآلي؛ التفعيل ينتظر CI والدمج.
**المستودع:** gpldroid/dev-v2  
**الفرع الأساسي:** main  
**النطاق:** https://larache.xyz/

## سجل الحالة السابق لإنتاج المقالات والفيديوهات — 2026-12-29 (قبل السياسة الجديدة)

| المرحلة | الحالة | الدليل / السياسة |
|---|---|---|
| دورة المقالات والفيديو | موثقة | `docs/ARTICLE_VIDEO_PIPELINE.md` تربط التخطيط والتحرير والنشر بإنتاج الفيديو. |
| سجل الفيديوهات | 9 سجلات مكتملة الحقول | `data/article_videos.json` يحتوي 9 مقالات، وجميع السجلات تتضمن روابط MP4 وWebP وVTT والنص وبصمة المصدر ووسم الإصدار ووقت التوليد. |
| إصدارات الفيديو | 3 إصدارات منشورة / 36 أصلاً مرفوعاً | تؤكد بيانات GitHub Release وجود 12 أصلاً بحالة uploaded في كل إصدار (MP4 وWebP وVTT ونص لكل مقال)؛ لم يُنفذ اختبار تنزيل مستقل أو إعادة اختبار لكل صفحة حية. |
| حجم الدفعة | حتى 3 مقالات | يمكن تشغيل Workflow يدوياً بحد 1–10؛ الحد القياسي 3. |
| الجدولة الآلية | معرفة في Workflow | يومياً 02:35 UTC، مع مشغلات push للمحتوى المدعوم وتعديلات مولّد الفيديو/Workflow. |
| حالة الطابور والتشغيل | غير محسومة في هذا التحديث | لا نستنتج حالة التشغيل من Manifest وحده؛ تُراجع GitHub Actions قبل إعلان دفعة جديدة قيد الانتظار أو التنفيذ أو الاكتمال. |
| التخزين | محدد | MP4 وWebP وVTT والنص في GitHub Releases؛ لا تُحفظ ملفات الفيديو الثنائية داخل Git. |
| موضع الفيديو | مدمج في القالب | قبل عنوان الخلاصة أو فقرتها المعروفة، عبر `data/article_videos.json`. |

## ملخص الحالة الحالية

| المجال | الحالة | التفاصيل |
|---|---|---|
| الموقع العام | قائم | Hugo مع صفحات ثابتة منشورة عبر GitHub Pages. |
| صفحة 404 | موحدة بالقالب المشترك | `layouts/404.html` يرث `baseof.html` ويستخدم Header وFooter المشتركين. |
| مصدر المحتوى | مستقر | ملفات Markdown وFront Matter داخل `content/`. |
| لوحة الإدارة | تعمل ومختبرة يدوياً | Decap CMS 3.20.0 على `/admin/` مع Decap Turbo GitHub backend. |
| المصادقة والتحرير | تم التحقق | نجاح تسجيل الدخول وتعديل مقال وحفظه حسب تحقق مالك الموقع. |
| النشر | ناجح ومتحقق | Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse نجحت فحوص PR #206 ناجحة؛ تحقق النشر الحي بعد الدمج جارٍ. |
| المحتوى | 165 مقالاً قبل الدفعة | ثمانية محاور تحريرية؛ فرع `content/modern-web-guides-dec-2026` يضيف ستة مقالات جديدة (171 في الفرع) بانتظار CI والمراجعة. |

## تصنيفات المقالات

- تضم `main` حالياً 164 مقالاً في ثمانية محاور، ولكل مقال تصنيف رئيسي واحد.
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
- PR #208 أضاف Chrome DevTools Application وWordPress Child Themes وGA4 Data API.
- التوزيع الحالي وفق جرد main: تطوير الويب 20، أدوات المطورين 19، SEO 20، البنية التحتية 20، الأمن 24، التجارة الإلكترونية 20، إدارة المحتوى 20، التحليلات 19.

## آخر فحوص PR #208 والنشر الحي

| الفحص | Run | النتيجة |
|---|---:|---|
| Hugo build + GitHub Pages deployment + Smoke Tests | [50569517945](https://github.com/gpldroid/dev-v2/actions/runs/50569517945) | نجاح |
| Site Quality | [50569517972](https://github.com/gpldroid/dev-v2/actions/runs/50569517972) | نجاح |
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
- اجتازت فحوص النشر الحي 48 مسار مقال حديث، إلى جانب Sitemap والأرشيف وصفحات الأدوات.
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

## دفعة محتوى 2026-12-20 قيد المراجعة

- الفرع: `content/playwright-trace-ga4-measurement-protocol`.
- Playwright Trace Viewer: تشخيص Flaky Tests وحفظ traces في CI.
- GA4 Measurement Protocol: إرسال أحداث خادمية والتحقق من الجلسات والخصوصية.
- العدد على main: 164 قبل تحديث Lighthouse CI؛ يصبح 165 بعد الدمج.

## متابعة تحسين أداء الهاتف

- PR #211: فحوص Site Quality وHugo وLighthouse ناجحة، لكن وسيط Lighthouse للهاتف في هذه المحاولة 74 (73/74/75)، مقابل 77 في القياس الحي السابق؛ الحاسوب 98.
- LCP في القياسات التجريبية 5.5–5.6 ثانية، وعنصر LCP هو عنوان H1 في الصفحة الرئيسية، مع Render Delay يقارب 92% من LCP.
- لا يُعد PR #211 تحسيناً مثبتاً للأداء حتى الآن؛ يلزم علاج سبب تأخر الرسم والتحقق بقياسات قابلة للمقارنة قبل الدمج.

## دفعة جديدة قيد المراجعة

- الفرع: `content/ga4-channel-groups-gsc-regex-woocommerce-cart-fragments`.
- GA4 Custom Channel Groups وتصنيف مصادر الزيارات.
- Search Console Regex Filters لتحليل Queries وPages.
- WooCommerce Cart Fragments وMini Cart Performance.
- الأرقام التاريخية لهذه الدفعة لا تمثل الحالة الحالية؛ main يحتوي الآن 164 مقالاً.


## دفعة Lighthouse CI وGA4 Measurement Protocol

- أضيف مقال Lighthouse CI وPerformance Budgets ضمن أدوات المطورين.
- لم يُنشر مقال GA4 Measurement Protocol ثانٍ مكرر؛ أُضيف alias من مساره المقترح إلى المقال الموجود على main.
- التوزيع المتوقع بعد الدمج: تطوير الويب 20، أدوات المطورين 21، SEO 20، البنية التحتية 20، الأمن 24، التجارة الإلكترونية 20، إدارة المحتوى 20، التحليلات 20؛ الإجمالي 165.
- فحوص PR #210 الأصلية نجحت، لكن يلزم إعادة تشغيلها على الفرع الموحد بعد إعادة تطبيق التغييرات فوق main.
