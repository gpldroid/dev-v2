## 2027-01-02 — فصل الفيديو اليدوي وتحسين نشر المقالات

- جعل `.github/workflows/article-video-batch.yml` قابلاً للتشغيل اليدوي فقط، وإزالة جدولة الفيديو وتشغيله عند تحديث المحتوى.
- تحويل workflow المقالات إلى نشر تلقائي بعد توليد السلسلة، فحص الجودة، وبناء Hugo؛ ثم دفع التغيير وإطلاق `hugo-build.yml` صراحة لأن دفع GITHUB_TOKEN لا يطلق workflows التابعة تلقائياً.
- تحسين تطبيع العناوين العربية وفحص التشابه، وتوسيع جرد المقالات إلى ملفات Markdown المتداخلة، وإضافة إعادة محاولات لكل مقال وعزل الفشل الجزئي.
- تحديث قواعد الكتابة: عماد لمراني، مقدمة وخلاصة تحفيزيتان، عناوين موجزة، بنية H1/H2/H3، SEO، وأمثلة كود محددة اللغة.
- إضافة زر نسخ لأمثلة الكود، مع إبقاء أغلفة المقالات وصور المشاركة الاجتماعية المولدة بشعار الموقع والأيقونة الموضوعية.
- إضافة فحوص CI لعناوين SEO ووصفها وH1/H2 وصياغة كتل الكود.
- التغييرات على فرع `feat/manual-video-article-publishing-seo`؛ تنتظر فحوص PR. لم يُنفذ تشغيل إنتاج حي أو نشر مقالات فعلية بعد.

## 2026-12-28 — ربط خطة إنتاج الفيديو بدورة إنشاء المقالات

- توحيد مراحل تخطيط الموضوع والبحث والكتابة والمراجعة والنشر ثم توليد الفيديو العربي والتحقق منه في `docs/ARTICLE_VIDEO_PIPELINE.md`.
- توثيق سياسة الدفعات: ثلاثة مقالات افتراضياً لكل تشغيل، جدولة يومية 02:35 UTC، وتشغيل عند تحديث المقالات المؤهلة أو يدوياً من GitHub Actions.
- توثيق شروط التأهل، source hash، Readcheck، ملفات MP4/WebP/VTT/transcript، GitHub Releases، وملف `data/article_videos.json`.
- ربط الخطة في README وCONTRIBUTING ودليل المحتوى والسياق وحالة المشروع وخريطة المستودع.
- خط الأساس المؤكد: ثلاثة فيديوهات منشورة في الدفعة الأولى؛ الدفعة التالية لا تعتبر مكتملة حتى نجاح workflow والتحقق من أصولها وManifest.
- التغيير توثيقي فقط؛ لا يعدّل المقالات أو إعدادات CMS أو ملفات الإنتاج.

## 2026-12-21 — تقليل CSS غير المستخدم

- أظهر Lighthouse بعد الدفعة السابقة نحو 60KiB من CSS غير المستخدم في صفحات المقالات، مع بقاء ملف style.css المنشور قريباً من 90KB.
- قياس PR #227 على 16 مقالاً: وسيط الأداء 73/100، وFCP نحو 3.60s، وLCP نحو 5.04s، وTBT نحو 67ms، وCLS وسيطه 0.0029؛ SEO وأفضل الممارسات 100/100، وإمكانية الوصول وسيطها 96/100. الصفحة الرئيسية: وسيط الهاتف 74/100 وسطح المكتب 98/100. لم يظهر تحسن أداء مؤكد من خفض أولوية خطوط الأيقونات وحده.
- أضيف فاحص محافظ لإزالة قواعد CSS ذات محددات الفئات التي لا تظهر في HTML المنشأ ولا في JavaScript المنشور أو المضمن.
- يجري الفحص بعد بناء Hugo وبعد تقليص Font Awesome، وقبل تصغير CSS.
- يحافظ على القواعد العامة، ووسوم at-rules، وفئات الحالة الديناميكية، ومحددات الخصائص والمحددات المهروبة، ويرفض النتيجة عند أخطاء التحليل أو الانخفاض المفرط في الحجم.
- أصلح أيضاً صياغة حلقة اختبار روابط المقالات في خطوة النشر؛ كان النشر ناجحاً لكن اختبار الروابط توقف بسبب فاصلة منقوطة في موضع غير صحيح.
- الحالة: PR #228 مفتوح، ويجب أن ينجح CI وLighthouse قبل الدمج.

## 2026-12-21 — الدفعة الثالثة وتحسين أداء المقالات

- إعداد ستة مقالات جديدة: Model Routing وStructured Outputs وAI Red Teaming؛ وABM وWhatsApp Business Marketing وMarketing Mix Modeling.
- إضافة ستة مخططات SVG تعليمية أصلية، وجداول تطبيقية، وروابط داخلية ومراجع رسمية أو تنظيمية.
- تحديث فاحص المصطلحات الدلالية وسجل التصنيفات والجرد وخارطة الطريق.
- مراجعة Lighthouse لدفعة المقالات السابقة: Performance للهاتف 76 تقريباً، LCP 5.1s، CLS 0؛ عنصر LCP غلاف المقال، مع Render Delay يقارب 3.52s وتقدير 450ms موارد مانعة للرسم و57KiB CSS غير مستخدم.
- خفض أولوية preload لخط Font Awesome Solid وإزالة preload المسبق لخط Brands، وضبط sizes للغلاف الرئيسي، وتأجيل رسم أقسام التوصيات خارج الشاشة باستخدام content-visibility.
- لا تغيير في JavaScript أو وظائف الموقع، ولا حذف لقواعد CSS العامة. يلزم قياس Lighthouse بعد التعديل لتأكيد الأثر.
- الحالة: على فرع مستقل؛ لم يتم الدمج أو النشر قبل اكتمال CI.

## 2026-12-21 — الدفعة التجريبية للذكاء الاصطناعي والتسويق الرقمي (6 مقالات)

- إضافة ثلاثة مقالات متقدمة في الذكاء الاصطناعي: Prompt Injection، ومراقبة تطبيقات LLM، وسير عمل Coding Agents.
- إضافة ثلاثة مقالات في التسويق الرقمي: الإعلانات المدفوعة وROAS، والتسويق عبر المؤثرين، وأتمتة رحلات العميل.
- إنشاء ستة مخططات SVG تعليمية أصلية داخل `static/images/posts/` وربطها بمتون المقالات مع ALT عربي.
- تضمين روابط داخلية ومصادر رسمية، وجداول تطبيقية، وبيانات Front Matter كاملة.
- تحديث سجل التصنيفات والجرد وخارطة المحتوى وفاحص التغطية الدلالية.
- الحالة: على فرع مستقل؛ تُسجل نتائج CI والدمج والنشر بعد التحقق الفعلي.

## 2026-12-21 — إعداد دفعة الذكاء الاصطناعي والتسويق الرقمي

- إعداد عشرة مقالات عربية أصلية: خمسة في الذكاء الاصطناعي وخمسة في التسويق الرقمي.
- إضافة عشرة مخططات SVG تعليمية داخل المتون مع نصوص ALT عربية وصفية.
- إنشاء أرشيفين مستقلين للتصنيفين الجديدين، مع الإبقاء على التصنيفات الثمانية السابقة وروابطها.
- تحديث فاحص التصنيفات وخريطة المقالات وخارطة الطريق.
- الحالة: التغييرات على فرع مستقل؛ لم يثبت بعد نجاح CI أو النشر الحي.

## 2026-12-21 — الدفعة التقنية التالية

- إعداد ستة أدلة عربية جديدة في تطوير الويب وأدوات المطورين والبحث متعدد الوسائط وأمن البريد وإضافات المتصفح والتجارة الإلكترونية.
- إنشاء ستة مخططات SVG تعليمية أصلية وإدراجها داخل المقالات مع ALT عربي.
- إضافة جداول مقارنة وأمثلة عملية وروابط داخلية سياقية ومراجع رسمية.
- تحديث سجل التغييرات وفاحص التغطية الدلالية.

## 2026-12-21 — اعتماد معيار الصور التعليمية ضمن إنشاء المقالات

- توحيد شرط تقييم الحاجة إلى مخطط أو صورة تعليمية داخل كل مقال جديد أو معدل.
- اشتراط ALT عربي وصفي، وأبعاد أو نسبة عرض ثابتة، وتنسيق مناسب، وتحميل كسول للصور أسفل الجزء الظاهر، مع استثناء معلل عندما لا تضيف الصورة قيمة.
- تحديث دليل المحتوى وإرشادات الصور والمساهمة، وتوسيع الفاحص البنيوي لكشف غياب الصورة والاستثناء أو ALT غير الوصفي.
- لا تُفرض صورة زخرفية على المقالات، ولا يُعد غلاف المقال بديلاً عن الصورة التعليمية داخل المتن.

## 2026-12-21 — إعداد دفعة من ستة أدلة تقنية حديثة

- أضيفت ستة مقالات تغطي AI Search وMCP وPasskeys/WebAuthn وGitHub Actions OIDC وView Transitions API وWordPress Interactivity API.
- أضيفت ثلاثة روابط داخلية سياقية وثلاثة مصادر رسمية لكل مقال، مع Front Matter ووسوم وتصنيف رئيسي واحد.
- حُدّث CHANGELOG وجرد المقالات وسجل التصنيف في فرع `content/modern-web-guides-dec-2026`.
- إجمالي المقالات المتوقع في الفرع: 171 بدلاً من 165 قبل الدفعة.
- لم يُدمج التغيير أو يُعتبر منشوراً؛ يلزم اجتياز GitHub Actions ومراجعة نتائجها قبل الدمج.

## 2026-12-20 — نشر PR #203 والتحقق من Search Console

- دمج PR #203 إلى main بالـ commit `9298c7297bf891c31dead2c61303e3a86d8d1b9b`.
- Hugo build وGitHub Pages deployment وSmoke Tests run 50563204275: نجاح.
- Site Quality run 50563204262: نجاح.
- Create release run 50563204293: نجاح.
- فحوص النشر الحي تحققت من 33 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف أداء 79، الحاسوب 98؛ الوصول وأفضل الممارسات وSEO = 100. الهاتف LCP 4.0s وTBT 300ms.
- فُحصت مقالات PR #203 الثلاثة عبر Search Console؛ Google لم يتعرف على عناوين URL، وحالات robots/fetch/indexing غير محددة.
- إجمالي الصفحات المفحوصة من PR #190 وPR #192 وPR #197 إلى PR #203: 27؛ Google لم يتعرف عليها عند آخر فحص.
- Search Console ما زالت تعرض sitemap.php القديمة فقط؛ يلزم إرسال sitemap.xml يدوياً من مالك الموقع.
- إعداد دفعة تالية: Chrome DevTools Recorder، GA4 Attribution Models، WordPress Custom Post Types.

## 2026-12-20 — نشر PR #202 وفحص Search Console

- دمج PR #202 إلى main بالـ commit `4e37bbbc7422729242af2adf417f262e8941a7f5`.
- Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse run 50562109682: نجاح.
- Site Quality run 50562109937: نجاح.
- Create release run 50562109751: نجاح.
- فحوص النشر الحي تحققت من 30 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف أداء 86، الحاسوب 98؛ الوصول وأفضل الممارسات وSEO = 100.
- فُحصت مقالات PR #202 الثلاثة عبر Search Console؛ Google لم يتعرف على عناوين URL، وحالات robots/fetch/indexing غير محددة.
- إجمالي الصفحات المفحوصة من PR #190 وPR #192 وPR #197 إلى PR #202: 24؛ Google لم يتعرف عليها عند آخر فحص.
- Search Console ما زالت تعرض sitemap.php القديمة فقط؛ يلزم إرسال sitemap.xml يدوياً من مالك الموقع.
- إعداد دفعة تالية: Performance Monitor، GA4 Cross-Domain Measurement، WooCommerce Product Reviews.

## 2026-12-20 — نشر PR #201 والتحقق من Search Console

- دمج PR #201 إلى main بالـ commit `fe25cf9e998b2451fa1809661bf2e6071d636a5e`.
- Site Quality run 50561241313: نجاح.
- Hugo build وtaxonomy/archive وSEO/JSON-LD وAccessibility وGitHub Pages deployment وSmoke Tests وLighthouse run 50561241332: نجاح.
- Create release run 50561241234: نجاح.
- Lighthouse الحي: الهاتف أداء 87، الحاسوب 99؛ الوصول وأفضل الممارسات وSEO = 100.
- الهاتف: FCP 1.6s، LCP 4.0s، TBT 0ms، CLS 0، Speed Index 1.8s.
- الحاسوب: FCP 0.5s، LCP 1.0s، TBT 0ms، CLS 0، Speed Index 0.6s.
- فُحصت مقالات PR #201 الثلاثة عبر Search Console؛ Google لم يتعرف على عناوين URL، وحالات robots/fetch/indexing غير محددة.
- إجمالي الصفحات المفحوصة من PR #190 وPR #192 وPR #197 وPR #198 وPR #199 وPR #200 وPR #201: 21؛ Google لم يتعرف عليها عند آخر فحص.
- Search Console ما زالت تعرض sitemap.php القديمة فقط؛ يلزم إرسال sitemap.xml يدوياً من مالك الموقع.
- إعداد دفعة تالية: Chrome DevTools Heap Snapshots، GA4 Consent Mode v2، WooCommerce Order Emails.

## 2026-12-20 — نشر PR #201 وفحص Search Console

- دمج PR #201 إلى main بالـ commit `fe25cf9e998b2451fa1809661bf2e6071d636a5e`.
- Site Quality run 50561241313: نجاح.
- Hugo build وtaxonomy/archive وSEO/JSON-LD وAccessibility وGitHub Pages deployment وSmoke Tests وLighthouse run 50561241332: نجاح.
- Create release run 50561241234: نجاح.
- Lighthouse الحي: الهاتف أداء 87، الحاسوب 99؛ الوصول وأفضل الممارسات وSEO = 100.
- الهاتف: FCP 1.6s، LCP 4.0s، TBT 0ms، CLS 0، Speed Index 1.8s.
- الحاسوب: FCP 0.5s، LCP 1.0s، TBT 0ms، CLS 0، Speed Index 0.6s.
- فُحصت مقالات PR #201 الثلاثة عبر Search Console؛ Google لم يتعرف على عناوين URL، وحالات robots/fetch/indexing غير محددة.
- إجمالي الصفحات المفحوصة من PR #190 وPR #192 وPR #197 وPR #198 وPR #199 وPR #200 وPR #201: 21؛ Google لم يتعرف عليها عند آخر فحص.
- Search Console ما زالت تعرض sitemap.php القديمة فقط؛ يلزم إرسال sitemap.xml يدوياً من مالك الموقع.
- إعداد دفعة تالية: Chrome DevTools Heap Snapshots، GA4 Consent Mode v2، WooCommerce Order Emails.

## 2026-12-20 — نشر PR #200 وفحص Search Console

- دمج PR #200 إلى main بالـ commit `d8afdd30aabafc64cbaa4c2bc0cc7c5e8048a987`.
- Site Quality run 50560569774: نجاح.
- Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse run 50560569758: نجاح.
- Create release run 50560569806: نجاح.
- Lighthouse الحي: الهاتف أداء 91، الحاسوب 99؛ الوصول وأفضل الممارسات وSEO = 100.
- الهاتف: FCP 1.8s، LCP 3.4s، TBT 40ms، CLS 0، Speed Index 2.1s.
- الحاسوب: FCP 0.5s، LCP 1.0s، TBT 0ms، CLS 0، Speed Index 0.6s.
- فُحصت مقالات PR #200 الثلاثة عبر Search Console؛ Google لم يتعرف على عناوين URL، وحالات robots/fetch/indexing غير محددة.
- إجمالي الصفحات المفحوصة من PR #190 وPR #192 وPR #197 وPR #198 وPR #199 وPR #200: 18؛ Google لم يتعرف عليها عند آخر فحص.
- Search Console ما زالت تعرض sitemap.php القديمة فقط؛ يلزم إرسال sitemap.xml يدوياً من مالك الموقع.
- إعداد دفعة تالية: Chrome DevTools Local Overrides/Request Blocking، GA4 Data Retention/Data Deletion، WooCommerce Product CSV Import/Export.

## 2026-12-20 — دمج PR #200 وإعداد دفعة جديدة

- دمج PR #200 إلى main بالـ commit `d8afdd30aabafc64cbaa4c2bc0cc7c5e8048a987`.
- أضيفت Pagination SEO وCAA DNS records وWordPress Multisite؛ أصبح العدد 135.
- Site Quality run 50560569774: نجاح.
- Create release run 50560569806: نجاح.
- Hugo build نجح؛ GitHub Pages deployment وLighthouse الحي كانا قيد التنفيذ في run 50560569758.
- إعداد دفعة تالية من ثلاثة أدلة: Chrome DevTools Local Overrides/Request Blocking، GA4 Data Retention/Data Deletion، WooCommerce Product CSV Import/Export.
- فُحصت الروابط الداخلية والمراجع الرسمية؛ العدد المرشح بعد الدفعة 138، ولا يُعد منشوراً قبل الدمج والنشر.

## 2026-12-20 — نشر PR #199 وفحص Search Console

- دمج PR #199 إلى main بالـ commit `db9b4e552c644c1518867a721662e606b5ab2600`.
- Site Quality وHugo build وtaxonomy/archive وSEO/JSON-LD وAccessibility وGitHub Pages deployment وSmoke Tests وLighthouse: نجاح.
- Lighthouse الحي: الهاتف أداء 88، الحاسوب 98؛ الوصول وأفضل الممارسات وSEO = 100.
- الهاتف: FCP 1.7s، LCP 3.8s، TBT 0ms، CLS 0، Speed Index 1.8s.
- الحاسوب: FCP 0.5s، LCP 1.1s، TBT 0ms، CLS 0، Speed Index 0.7s.
- فُحصت مقالات PR #199 الثلاثة عبر Search Console؛ Google لم يتعرف على عناوين URL، وحالات robots/fetch/indexing غير محددة.
- إجمالي الصفحات المفحوصة من PR #190 وPR #192 وPR #197 وPR #198 وPR #199: 15؛ Google لم يتعرف عليها عند آخر فحص.
- Search Console ما زالت تعرض sitemap.php القديمة فقط؛ يلزم إرسال sitemap.xml يدوياً من مالك الموقع.
- إعداد دفعة جديدة: Pagination SEO، CAA DNS Records، WordPress Multisite.

## 2026-12-20 — نشر PR #198 والتحقق من Search Console

- دمج PR #198 إلى main بالـ commit `79a31f78f22b53fd6ebb366ff823ad47dad68e6b`.
- Site Quality run 50559216389: نجاح.
- Hugo build وtaxonomy/archive وSEO/JSON-LD وAccessibility وGitHub Pages deployment وSmoke Tests وLighthouse run 50559216424: نجاح.
- Lighthouse الحي: الهاتف أداء 89، الحاسوب 99؛ الوصول وأفضل الممارسات وSEO = 100.
- الهاتف: FCP 1.8s، LCP 3.7s، TBT 50ms، CLS 0، Speed Index 2.4s.
- الحاسوب: FCP 0.5s، LCP 1.0s، TBT 0ms، CLS 0، Speed Index 0.7s.
- فُحصت مقالات PR #198 الثلاثة في Search Console؛ Google لم يتعرف على عناوين URL بعد، وحالات robots/fetch/indexing غير محددة.
- إجمالي صفحات PR #190 وPR #192 وPR #197 وPR #198 المفحوصة: 12؛ Google لم يتعرف عليها بعد.
- Search Console ما زالت تعرض sitemap.php القديمة فقط؛ يلزم إرسال sitemap.xml يدوياً من مالك الموقع.
- إعداد دفعة جديدة: XML Sitemap validation، DNSSEC/DS records، WordPress REST API Application Passwords.

## 2026-12-20 — دمج PR #198 وإعداد دفعة جديدة

- دمج PR #198 إلى main بالـ commit `79a31f78f22b53fd6ebb366ff823ad47dad68e6b`.
- أضيفت ثلاثة مقالات: Chrome DevTools Coverage، GA4 Custom Dimensions/Metrics، وWooCommerce Coupon Restrictions/Usage Limits؛ أصبح العدد 129.
- Site Quality بعد الدمج run 50559216389: نجاح.
- Hugo build وtaxonomy/archive validation وSEO وJSON-LD وAccessibility: نجاح في run 50559216424.
- GitHub Pages deployment وLighthouse الحي كانا قيد التنفيذ عند تحديث السجل؛ release run 50559216433 نجح.
- إعداد دفعة تالية من ثلاثة مقالات: XML Sitemap validation، DNSSEC وDS records، WordPress REST API Application Passwords.
- فُحصت الروابط الداخلية والمراجع الرسمية؛ العدد المرشح بعد الدفعة 132، ولا يُعد منشوراً قبل الدمج والنشر.

## 2026-12-20 — فحص Search Console لمقالات PR #197

- تم اكتشاف الخاصية sc-domain:larache.xyz عبر Search Console.
- فُحصت المقالات الثلاثة من PR #197 (GA4 DebugView، WooCommerce Shipping Zones، WordPress Roles).
- النتيجة لكل URL: verdict NEUTRAL، وcoverageState يفيد بأن Google لم يتعرف على عنوان URL؛ robotsTxtState وindexingState وpageFetchState غير محددة.
- إجمالي العناوين المفحوصة من PR #190 وPR #192 وPR #197: تسعة؛ Google لم يتعرف عليها عند آخر فحص.
- Search Console لا تزال تعرض https://larache.xyz/sitemap.php فقط؛ آخر إرسال 2025-07-07 وآخر تنزيل 2025-04-01، و233 web URLs submitted/0 indexed، و6 warnings/0 errors.
- يلزم إرسال https://larache.xyz/sitemap.xml يدوياً من مالك الموقع؛ موصل Search Console للقراءة فقط ولا يرسل Sitemap أو يطلب الفهرسة.

## 2026-12-20 — تحقق نشر PR #197 على النطاق الحي

- Hugo build وtaxonomy/archive validation وSEO وJSON-LD وAccessibility: نجاح.
- GitHub Pages deployment وSmoke Tests: نجاح.
- Lighthouse على النطاق الحي: الهاتف أداء 87، الحاسوب 99؛ الوصول وأفضل الممارسات وSEO = 100.
- الهاتف: FCP 1.7s، LCP 3.9s، TBT 0ms، CLS 0، Speed Index 2.0s.
- الحاسوب: FCP 0.5s، LCP 1.0s، TBT 0ms، CLS 0، Speed Index 0.7s.
- تم تأكيد نشر 126 مقالاً على main بعد PR #197.

## 2026-12-20 — دمج PR #197 وإعداد دفعة تحريرية جديدة

- دمج PR #197 إلى main بالـ commit `271dd77f3bbfb121463b8d3a4eebe1d2e7a07925`.
- أضيفت ثلاثة مقالات: GA4 DebugView، WooCommerce Shipping Zones، وWordPress Roles/Capabilities؛ العدد على main أصبح 126.
- Site Quality على PR #197 نجح، وHugo build والتصنيف والأرشيف وSEO/JSON-LD وAccessibility وLighthouse نجحت على PR.
- Site Quality بعد الدمج run 50558354304 نجح؛ run 50558354355 نشر الموقع واجتاز Smoke-test published admin routes، وكان Lighthouse المحلي قيد الإكمال عند آخر تحديث.
- إعداد دفعة لاحقة من ثلاثة أدلة: Chrome DevTools Coverage، GA4 Custom Dimensions/Metrics، WooCommerce Coupon Restrictions/Usage Limits.
- فُحصت روابط المقالات الداخلية والمراجع الرسمية؛ الجرد المقترح بعد الدفعة 129 مقالاً، مع بقاء main عند 126 حتى الدمج.

## 2026-12-20 — نشر إصلاح اختبارات المسارات وقياس Lighthouse

- دمج PR #196 إلى main بالـ commit `7395186065114f7b5ed94e9d3868310006f25d62`.
- Site Quality run 50557712921: نجاح.
- Hugo build وtaxonomy/SEO/JSON-LD/Accessibility: نجاح.
- GitHub Pages deployment وSmoke-test published admin routes وجميع اختبارات المسارات: نجاح في run 50557712847.
- Lighthouse الحي: الهاتف أداء 86، الحاسوب 99؛ الوصول وأفضل الممارسات وSEO = 100 على الجهازين.
- الهاتف: FCP 2.1s، LCP 3.4s، TBT 190ms، CLS 0، Speed Index 2.6s.
- الحاسوب: FCP 0.5s، LCP 1.0s، TBT 0ms، CLS 0، Speed Index 0.6s.

## 2026-12-20 — إعداد دفعة GA4 DebugView وWooCommerce Shipping وWordPress Roles

- إعداد ثلاثة مقالات عربية جديدة: QA لأحداث GA4 عبر DebugView، إعداد Shipping Zones وأسعار الشحن في WooCommerce، وإدارة WordPress Roles/Capabilities وفق أقل امتياز.
- تم فحص الموضوعات مقابل المقالات الموجودة لتجنب تكرار GA4 Measurement Plan/BigQuery، وWooCommerce Payment/Shipping Testing، وWordPress Setup/Plugin Management.
- لكل مقال ثلاثة روابط داخلية موجودة على main، ومصدران إلى أربعة مصادر رسمية، وجداول عملية وأمثلة.
- التصنيفات المقترحة: التحليلات وقياس الأداء، التجارة الإلكترونية، إدارة المحتوى والمنصات.
- بعد اعتماد الدفعة يرتفع العدد من 123 إلى 126؛ التوزيع المستهدف يصبح 10 تحليلات، 13 تجارة إلكترونية، 15 إدارة محتوى.
- المقالات في فرع مستقل وتنتظر فحوص CI ومراجعة PR؛ لا تعتبر منشورة قبل نجاح النشر.

## 2026-12-20 — دمج دفعة Core Web Vitals

- دمج PR #194 إلى main بالـ commit `cb5771f0a9d1a3f748cefd0e641b68a166ac1484`.
- أضيفت ثلاثة أدلة عربية: تشخيص INP، أولوية تحميل صورة LCP، وتشخيص CLS.
- أصبح العدد 123 مقالاً؛ أدوات المطورين 12 مقالاً.
- Site Quality على PR: run 50556465915 نجح.
- Hugo build وLighthouse على PR: run 50556465962 نجح.
- بعد الدمج: Site Quality run 50557302854 نجح؛ Hugo deployment run 50557302907 كان قيد التنفيذ عند تحديث السجل.
- يجري تجهيز متابعة اختبارات ما بعد النشر لإضافة مقالات PR #192 إلى قائمة فحص Sitemap والمسارات وrecommended-title.

## 2026-12-19 — دفعة Core Web Vitals (INP وLCP وCLS)

- إضافة ثلاثة أدلة عربية مستقلة ضمن أدوات المطورين لتشخيص INP وأولوية تحميل صورة LCP واستقرار التخطيط CLS.
- تضمين أمثلة عملية وجداول وثلاثة روابط داخلية وثلاثة مراجع رسمية لكل مقال.
- توسيع مدقق الجودة للتعرف على مصطلحات Core Web Vitals وINP وLCP وCLS وfetchpriority وsrcset وaspect-ratio.
- تحديث فحوص ما بعد النشر للتحقق من إدراج المقالات الثلاثة في Sitemap واستجابة مساراتها ووجود recommended-title.
- تحديث جرد المقالات وسجل التصنيف من 120 إلى 123، ومحور أدوات المطورين من 9 إلى 12.
- تم اجتياز فحوص PR الأصلي؛ أُعيد تأسيس التغييرات فوق أحدث main بعد دمج دفعة متزامنة.

## 2026-12-19 — دفعة hreflang وHTTP Cache وWordPress Responsive Images

- إضافة ثلاثة مقالات جديدة:
  - hreflang للمواقع متعددة اللغات وتنسيق الإشارات المتبادلة مع canonical وSitemap.
  - Cache-Control وETag وLast-Modified و304 Not Modified للمتصفح وShared Cache.
  - صور WordPress المتجاوبة باستخدام srcset وsizes وWebP وAVIF وإعداد أحجام الصور.
- فُحصت الموضوعات مقابل جرد المقالات الحالية لتجنب تكرار تدقيق SEO العام، وقواعد Cloudflare Cache، وتشخيص أداء WordPress.
- أضيفت أمثلة HTML وHTTP وPHP، وجداول تحقق، وثلاثة روابط داخلية على الأقل ومراجع رسمية لكل موضوع.
- تحديث جرد المقالات والتصنيف وخارطة الطريق من 117 إلى 120 مقالاً.
- الفحوص والدمج والنشر تسجل بعد نتائج GitHub Actions؛ لا تعتبر الدفعة منشورة قبل نجاحها.

## 2026-12-19 — دمج ونشر دفعة Source Maps وGA4 UTM وWooCommerce Webhooks

- تم دمج PR #190 إلى `main` باستخدام Squash Merge.
- Commit الإنتاج: `63e4d83f4c4e03f03edc86eeceffc6643ca91e5e`.
- العدد الإجمالي للمقالات: 117؛ سجل التصنيف يطابق جميع ملفات المقالات.
- Site Quality run 50554967677: نجاح.
- Hugo build وAccessibility وSEO وJSON-LD وGitHub Pages deployment وSmoke Tests run 50554967709: نجاح.
- Smoke tests تحققت من وجود المقالات الثلاثة في Sitemap، ومن استجابة صفحاتها وعلامة recommended-title.
- Create release run 50554967713: نجاح.
- Lighthouse على النطاق الحي: الهاتف أداء 86، الحاسوب 98؛ الوصول وأفضل الممارسات وSEO = 100 على الجهازين. الهاتف LCP 4.0s وTBT 30ms وCLS 0؛ الحاسوب LCP 1.1s وTBT 0ms وCLS 0.
- Search Console بعد النشر لا يزال يعرض sitemap.php القديمة. فحص المقالات الثلاثة أعاد أن Google لم يتعرف على عناوين URL؛ يلزم إرسال sitemap.xml يدوياً من مالك الموقع.

## 2026-12-19 — دفعة مقالات أدوات المطورين والتحليلات والتجارة الإلكترونية

- إنشاء ثلاثة مقالات جديدة على فرع `content/december-2026-developer-analytics-woocommerce-guides`:
  - Source Maps وتصحيح أخطاء JavaScript في الإنتاج.
  - حوكمة UTM وقياس الحملات التسويقية في GA4.
  - Webhooks في WooCommerce والتحقق من HMAC وIdempotency.
- تمت مراجعة الموضوعات مقابل جرد المقالات لتجنب تكرار Network Waterfall وقياس GA4 الأساسي واختبارات الدفع الحالية.
- أضيفت أمثلة عملية وجداول وروابط داخلية ومراجع وثائق رسمية، مع الحفاظ على Front Matter وdraft: false.
- تحديث جرد المقالات وسجل التصنيف وخارطة الطريق من 114 إلى 117 ملفاً.
- توسيع Hugo deployment smoke tests لفحص وجود المقالات الثلاثة في Sitemap واستجابة صفحاتها وعلامة recommended-title.
- حالة الفحوص والنشر تسجل بعد نتائج GitHub Actions؛ لا تعتبر هذه الدفعة منشورة قبل نجاح البناء وفحوص الجودة والنشر الحي.

## 2026-12-19 — تحسين مؤشرات التمرير والتحقق من Search Console

- PR #186 مدمج: `assets/js/app.js` يستخدم ResizeObserver مع `contentRect.height` لمتابعة ارتفاع الصفحة، و`requestAnimationFrame` لتجميع تحديثات شريط التقدم وأزرار التنقل.
- `assets/css/style.css` يحرك شريط التقدم عبر `transform: scaleX()` لتجنب تغييرات العرض التي تؤثر على التخطيط.
- اجتازت Site Quality وHugo build وAccessibility Audit وLighthouse جميع الحدود. Lighthouse في CI: الهاتف 76، TBT 90ms؛ سطح المكتب 98؛ الوصول وSEO وأفضل الممارسات 100.
- النشر الحي للـ commit `b3d680e7af20423899343ddc22cf73534182ef2d` ناجح. Lighthouse على النطاق الحي: الهاتف 81، LCP 4.1s، TBT 230ms؛ سطح المكتب 98، LCP 1.1s؛ CLS = 0.
- تأكد أن Search Console ما زالت تعرض `https://larache.xyz/sitemap.php` فقط (233 رابطاً مرسلاً، 0 مفهرس، 6 تحذيرات، آخر تنزيل 2025-04-01). عناوين مقالات Chrome DevTools وDNS وTLS الثلاثة غير معروفة حالياً لدى Google وفق URL Inspection.
- إجراء يدوي متبقٍ: إرسال `https://larache.xyz/sitemap.xml` من واجهة Search Console ثم متابعة المعالجة والفهرسة. لا تدعم أداة الموصل الإرسال أو طلب الفهرسة.

## 2026-12-19 — استكمال إصلاح الوصول والنشر النهائي

- PR #183: إزالة 29 checkbox غير معنونة من أربع مقالات قديمة.
- بعد نشر التغيير الأول كشف فحص HTML الناتج 15 checkbox أخرى في مقال GA4 BigQuery ومقال WooCommerce Subscriptions؛ عولجت في PR #184 بتحويل القوائم إلى bullets دون تعديل مضمون المقالتين.
- إجمالي الإصلاح: 44 عنصر إدخال غير معنّون عبر ست مقالات، مع بقاء فحص Accessibility فعالاً دون استثناءات.
- دُمج PR #184 إلى `main` بالـ commit `3eea5629f2e16fd8ff90cd3a58844cd36bd7f403`.
- Site Quality run 50544053416: نجاح. Hugo build وGitHub Pages deployment run 50544053566: نجاح.
- نجحت اختبارات ما بعد النشر، بما فيها robots.txt وsitemap.xml وصفحات المقالات الثلاث التي أضيفت في دفعة التشخيص.
- Lighthouse بعد النشر: الهاتف 90/100 للأداء، 100 للوصول وأفضل الممارسات وSEO؛ سطح المكتب 99 للأداء و100 لبقية الفئات. CLS = 0 على الجهازين.
- لم يتم إرسال Sitemap إلى Google Search Console؛ الإرسال اليدوي ما زال مطلوباً.

## 2026-12-19 — دفعة تشخيص المتصفح وDNS وTLS

- إضافة ثلاثة أدلة عربية تطبيقية: تحليل Chrome DevTools Performance وMain Thread، تشخيص DNS باستخدام dig وnslookup، وتشخيص سلسلة شهادات TLS باستخدام OpenSSL.
- فصل نية كل مقال عن التغطية الحالية: Network Waterfall، شرح وإعداد DNS، تركيب وتجديد الشهادات وإعداد Cloudflare SSL.
- إضافة ثلاثة روابط داخلية مناسبة ومراجع رسمية لكل مقال، وجداول تشخيصية وأوامر قابلة للتنفيذ مع التنبيه إلى حدود نتائج الفحص.
- تحديث سجل التصنيف والجرد من 111 إلى 114 مقالاً، مع توزيع الدفعة على أدوات المطورين (8) والبنية التحتية (16) والأمن (24).
- توسيع مصطلحات فاحص الجودة ليتعرف على Chrome DevTools Performance وDNS وdig وnslookup وTLS وOpenSSL.
- إصلاح قوائم المراجعة غير الموسومة في خمسة مقالات سابقة ظهرت في تدقيق إمكانية الوصول، باستبدال حقول الاختيار غير الضرورية بقوائم نقطية؛ لم تتغير المعلومات أو الروابط.
- أُنشئت التغييرات على الفرع `content/diagnostic-series-2026-12`. لا تُعد الدفعة مقبولة نهائياً حتى تجتاز فحوص CI وبناء Hugo ومراجعة الروابط.

## 2026-12-19 — دفعة التحليلات الثانية

- إضافة ثلاثة أدلة متخصصة عن قياس أحداث التجارة الإلكترونية والشراء والاسترداد في GA4، وتحليل مسارات التحويل، وتصدير الأحداث إلى BigQuery باستخدام SQL.
- اختيار الموضوعات بعد مراجعة المقالات الخمسة الحالية في محور التحليلات؛ لم تُكرر موضوعات خطة الأحداث العامة أو الزيارات الداخلية أو القياس عبر النطاقات أو صفحات الهبوط أو لوحات Looker Studio.
- تحديث سجل التعيين والجرد من 108 إلى 111 مقالات بعد دمج دفعة التجارة الإلكترونية، ورفع محور التحليلات من 5 إلى 8 مع فجوة حسابية قدرها 12 إلى الهدف التحريري.
- تضمين أمثلة تنفيذ واستعلامات قابلة للمراجعة ومراجع Google الرسمية، مع التأكيد على الخصوصية ومنع تكرار معاملات الشراء.

## 2026-12-19 — دفعة التجارة الإلكترونية الأولى

- إضافة ثلاثة أدلة تشغيلية عن دورة الطلب والاسترداد، مزامنة Product Feed مع Google Merchant Center، وإدارة الاشتراكات والتجديدات.
- تحديث سجل mapping والجرد إلى 108 مقالات، مع توسيع مصطلحات الفحص التحريري لموضوعات Merchant Center وWooCommerce Subscriptions.
- تم تجنب تكرار أدلة الكتالوج والدفع والشحن الموجودة عبر تخصيص الموضوعات لإدارة الطلبات، تغذية القنوات، والاشتراكات المتكررة.

## 2026-12-19 — دفعة أدوات المطورين الأولى

- إضافة ثلاثة أدلة عملية عن Playwright E2E، وaxe-core accessibility testing، وPlaywright visual comparisons.
- تحديث سجل mapping والجرد إلى 105 مقالات، مع زيادة رصيد أدوات المطورين من 4 إلى 7.
- توثيق حدود الفحص الآلي لإمكانية الوصول، ومراجعة snapshots قبل تحديث المراجع البصرية.

## 2026-12-19 — دفعة مقالات التحليلات الأولى

- إضافة ثلاثة مقالات أصلية ضمن محور التحليلات وقياس الأداء: فلترة الزيارات الداخلية في GA4، القياس عبر النطاقات والإحالات، ولوحات Looker Studio.
- تحديث سجل mapping والجرد من 99 إلى 102 مقالاً، وتوسيع مدقق المصطلحات ليدعم موضوعات GA4 وLooker Studio.
- المقالات الجديدة تتطلب اجتياز فحوص الروابط الداخلية والمصادر الخارجية والجدول والتصنيف قبل الدمج.

## 2026-12-19 — توحيد تصنيفات 99 مقالاً إلى ثمانية محاور

### نطاق التنفيذ
- تطبيق سجل docs/ARTICLE_CATEGORY_MAPPING.md على ملفات content/blog/articles/*.md دون تغيير نصوص المقالات أو روابطها الدائمة.
- اعتماد تصنيف رئيسي واحد لكل مقال من المحاور الثمانية: تطوير الويب والبرمجة، أدوات المطورين، SEO وظهور المواقع، الاستضافة والنطاقات والبنية التحتية، أمن المواقع والتطبيقات، التجارة الإلكترونية، إدارة المحتوى والمنصات، والتحليلات وقياس الأداء.
- إنشاء صفحات term مخصصة بمسارات إنجليزية ثابتة، وتحويلات لأرشيفات التصنيفات القديمة.
- إضافة مدقق مصدر ومخرجات Hugo وربطه بسير العمل.

### التحقق
- الخريطة تغطي 99 ملفاً فريداً؛ يجب أن تتطابق فئة كل ملف مع صفه في سجل mapping.
- يجب أن يجتاز مدقق التصنيفات وفحوص Site Quality وبناء Hugo والتحقق من كل أرشيف وتحويل قديم.
- لا يعتبر التغيير منشوراً حتى نجاح GitHub Pages deployment بعد الدمج.
- لا يتضمن هذا التغيير كتابة مقالات جديدة؛ ستأتي دفعات المحتوى في PRs مستقلة بعد فحص التكرار.

## 2026-12-19 — إصلاح heading-order وإضافة دفعة أمن تطبيقات الويب

### نطاق التنفيذ
- إزالة عناصر H3 من قائمة التنقل التي تظهر قبل H1 الخاص بمحتوى الصفحة، مع الحفاظ على شكل عناوين مجموعات الأدوات عبر فئة CSS.
- إعادة تسلسل العناوين في الصفحة الرئيسية: H1 للمقدمة، H2 لأقسام الموضوعات، H3 لبطاقات المقالات.
- إضافة خمسة مقالات دفاعية في نطاقات مستقلة: BOLA/IDOR، CSRF، SSRF، رفع الملفات، وأمن الاعتماديات وسلسلة التوريد.
- توثيق التغييرات في CHANGELOG وخارطة المحتوى.

### التحقق
- يلزم تشغيل Site Quality وHugo build وفحوص HTML الناتج قبل اعتبار الإصلاح مقبولاً.
- يجب إعادة فحص الصفحة الرئيسية وصفحات المحتوى باستخدام axe/PageSpeed بعد النشر؛ نتيجة CI لا تثبت وحدها نتيجة PageSpeed الحية.
- لم يتم دمج التغييرات في هذه المرحلة.

## 2026-12-19 — إعداد دفعة JavaScript وNode.js من خمسة مقالات

### نطاق التنفيذ
- إنشاء خمسة مقالات عربية جديدة: معالجة الأخطاء غير المتزامنة، تشخيص الأداء والذاكرة، Streams وBackpressure، Graceful Shutdown، وWorker Threads.
- مراجعة التداخل التحريري مع مقالات REST API وتصحيح موضوع المصادقة والصلاحيات المقترح أولياً لتجنب إعادة تغطية المصادقة والتفويض الواردة في مقال أمن REST API.
- الالتزام بحد أقصى سبعة عناوين H2 لكل مقال، وإضافة Front Matter والوسوم والجداول والمراجع الرسمية والروابط الداخلية.
- تحديث CHANGELOG وخارطة الطريق لتوثيق حالة الدفعة.

### التحقق
- أُنشئت المقالات على الفرع `feat/javascript-nodejs-five-articles`.
- يجب اعتماد نتائج Site Quality وHugo build من GitHub Actions قبل الدمج؛ لا يُعد وجود الملفات وحده دليلاً على نجاح الفحوص.
- لم تُجر تغييرات على القوالب أو التصميم أو الروابط العامة للمقالات المنشورة.

## 2026-12-18 — التحقق النهائي من البناء والنشر وتنظيم التوثيق

### التحقق
- Hugo build ورفع Pages artifact: نجاح.
- نشر GitHub Pages وفحوص المسارات بعد النشر: نجاح.
- Site Quality: نجاح، بما في ذلك اختبارات JavaScript (13/13) وفحوص HTML/SEO/PWA وصياغة Python وJavaScript.
- Lighthouse: اجتازت نتائج الهاتف وسطح المكتب الحدود الدنيا؛ الهاتف 76 أداء و79 أفضل الممارسات، وسطح المكتب 99 أداء و100 أفضل الممارسات، مع وصول وSEO بدرجة 100 على الجهازين.
- إنشاء الإصدار: نجاح.
- النسخة التي تم التحقق منها: `afa55f2dd3d1cca259c183f2cb888437bd1ae86a`.

### تنظيم التوثيق
- إصلاح فواصل الأسطر الحرفية في قسم أغلفة المقالات في README.
- تحديث حالة النشر في README وPROJECT_STATUS.
- توثيق نتائج Lighthouse وفحوص ما بعد النشر.
- تصحيح وصف استضافة Prettier وTerser إلى الاستضافة المحلية ضمن `/vendor/js/`.
- لم تُنقل ملفات التطبيق أو تُحذف ملفات legacy أو تُغيّر إعدادات الاستضافة والنطاق.

### ملاحظات
- نتائج الهاتف أفضل من الحد الأدنى المطلوب في CI لكنها تبقى فرصة تحسين للأداء وأفضل الممارسات.
- فشل workflow 966 المذكور في السجل كان تاريخياً، وتجاوزه تشغيل نشر أحدث ناجح بتاريخ 2026-12-18.

---

## 2026-12-16 — توحيد طريقة إنشاء الكتب ونشرها

### ما أضيف
- إنشاء `docs/BOOK_AUTHORING_GUIDE.md` كدليل كامل قابل لإعادة الاستخدام لإضافة الكتب إلى مكتبة Hugo.
- إنشاء `archetypes/books.md` كقالب Front Matter ومحتوى ابتدائي لصفحة الكتاب.
- إنشاء `archetypes/book-chapters.md` كقالب موحد للفصول.
- توثيق مواقع ملفات Markdown والفصول والأغلفة وملفات PDF والمخططات.
- توثيق شروط ظهور الكتاب في فهرس المكتبة، وربط الفصول يدوياً، وضبط `pdf_file` و`pdf_pending` و`allow_download` و`allow_embed`.
- توثيق سلوك قارئ PDF عند الطلب، ومتطلبات الحقوق، وفحوص الجودة واختبار الموقع بعد النشر.
- ربط الدليل من README وتحديث CONTRIBUTING وPROJECT_STATUS وREPOSITORY_STRUCTURE وCHANGELOG.

### حدود التغيير
- لم يتم تعديل صفحة الكتاب الحالية أو القارئ أو CSS/JavaScript أو مسار `/tools/pdf-viewer/`.
- لم تتم إضافة كتاب جديد أو تغيير محتوى الكتب المنشورة.
- الإضافة عبارة عن توثيق وقوالب Hugo للمحتوى المستقبلي.

### التحقق
- مراجعة القوالب والبيانات الحالية لكتاب «أساسيات SEO وGEO — إصدار 2027» ومطابقة الإجراء مع القوالب الفعلية.
- يلزم تشغيل Hugo وSite Quality على فرع التوثيق قبل الدمج، ثم التحقق من أن قوالب archetypes صالحة ويمكن استخدامها لإنشاء ملفات جديدة.

---

## 2026-12-16 — قارئ PDF عند الطلب وتوثيق نتائج النشر (PR #136)

**النطاق الصحيح:** صفحة الكتاب `/books/seo-geo-foundations/` فقط. لا تُعد صفحة `/tools/pdf-viewer/` هدفاً لهذا العمل.

### التنفيذ

- إبقاء زر «تنزيل PDF» واحداً في رأس صفحة الكتاب، مرتبطاً بإعداد `allow_download`.
- تحويل «اقرأ الكتاب» إلى زر تحكم يفتح حاوية القارئ التي تكون مخفية افتراضياً.
- إزالة التشغيل التلقائي؛ لا يتم استدعاء فتح الكتاب عند تحميل الصفحة.
- تأجيل تحميل PDF.js وملف `/books/pdf/book-01-seo-geo-2027.pdf` حتى نقر المستخدم.
- إزالة روابط التنزيل المكررة من رأس القارئ وfallback وnoscript.
- الحفاظ على التنقل بين الصفحات والتكبير والتصغير، وإصلاح إعادة المحاولة بعد فشل التحميل أو العرض.
- إضافة قاعدة CSS صريحة لاحترام خاصية `hidden` للقارئ.
- الملفات: `layouts/books/single.html`، `assets/js/book-reader.js`، `assets/css/books.css`.

### الدمج والتحقق

- PR #136: https://github.com/gpldroid/dev-v2/pull/136 — دُمج إلى `main` باستخدام Squash Merge.
- commit الدمج: `b5b02bbbcba008f0581f9a26c63dff413d1e6f5e`.
- Site Quality بعد الدمج: نجاح.
- Workflow run 966: https://github.com/gpldroid/dev-v2/actions/runs/49707359769.
- نجحت وظائف Hugo build والتحقق من المخرجات ورفع Pages artifact، كما نجحت خطوة `Publish site`.
- فشلت خطوة `Smoke-test published admin routes` بعد النشر؛ لذلك انتهى workflow بحالة failure. لا توجد في هذه النتيجة وحدها أدلة كافية لتأكيد نجاح اختبار صفحة الكتاب أو رابط PDF على النطاق الحي.

### الإجراء المفتوح

1. استخراج سجل خطوة `Smoke-test published admin routes` لتحديد سبب الفشل بدقة.
2. إصلاح سبب الفشل إن كان خللاً في الفحص أو النشر، دون تغيير مسارات غير مرتبطة.
3. إعادة تشغيل فحوص الجودة وGitHub Pages.
4. التحقق من `/books/seo-geo-foundations/` ومن الملف `/books/pdf/book-01-seo-geo-2027.pdf`، والتأكد من أن القارئ لا يظهر ولا يبدأ التحميل قبل الضغط على «اقرأ الكتاب».
5. تحديث هذا السجل و`PROJECT_STATUS.md` بنتيجة مؤكدة فقط.

---

## 2026-12-14 — إصلاح فشل Hugo Build بعد دمج 404

- فشل workflow `Hugo build and GitHub Pages deployment` في خطوة `hugo --minify` بسبب YAML غير صالح في Front Matter لمقال `cloudflare-cache-rules-practical.md`.
- السبب الجذري: `generate_article_images.py` كان يستبدل سطر `images:` فقط ويترك عناصر القائمة القديمة تحته، منتجاً مفتاحاً inline تتبعه عناصر YAML غير مسموح بها.
- إصلاح السكربت لاستبدال كتلة `images` كاملة بما فيها عناصر القائمة المتداخلة.
- لا تعديل على نص المقال أو المسار أو إعداد CMS.

## 2026-12-14 — إصلاح صفحة 404 ومراجعة بنية الواجهة

- اكتُشف أن `static/404.html` كان يحتوي نسخة مستقلة قديمة من Header/Footer، بينما بقية صفحات Hugo تستخدم `layouts/partials/header.html` و`baseof.html`.
- الحل المعتمد: صفحة 404 من `layouts/404.html` ترث `layouts/_default/baseof.html` لتستخدم التنقل المشترك للكمبيوتر والهاتف وFooter والموارد نفسها.
- حذف مصدر التعارض `static/404.html` حتى لا يطغى على قالب Hugo.
- ضبط SEO لصفحة 404 على `noindex,nofollow` ومنع canonical.
- إضافة تحقق في `.github/scripts/validate_hugo_output.py` لفحص وجود Header والتنقل والقائمة السفلية وFooter والموارد المشتركة في 404 ومنع عودة الملف الثابت.
- إضافة smoke test في نشر GitHub Pages للتحقق من محتوى صفحة 404 المنشورة.
- تحديث README وCHANGELOG وPROJECT_STATUS وPROJECT_CONTEXT وREPOSITORY_STRUCTURE وQUALITY_AUDIT.
- نطاق المراجعة: قوالب Hugo، ملف 404، فحوص الجودة والنشر، الوثائق، وإعدادات CMS. لم تُجر تغييرات على Decap Turbo أو Supabase أو DNS.

## 2026-12-14 — تأكيد تشغيل Decap CMS وتحديث توثيق المشروع

- أكد مالك الموقع اختفاء خطأ قراءة config.yml بعد ضبط Config path في Decap Turbo إلى `static/admin/config.yml`.
- أكد نجاح تسجيل الدخول إلى Decap Turbo وظهور واجهة CMS.
- أكد نجاح تجربة تعديل مقال وحفظه.
- الإعداد التشغيلي الموثق: Decap CMS 3.19.0، backend `turbo-github`، Site ID `5fba1a34-4fef-4a7b-9dc7-ea08c5adb632`، المستودع `gpldroid/dev-v2`، الفرع `main`.
- تحديث README وCHANGELOG وADMIN_SETUP وPROJECT_CONTEXT وPROJECT_STATUS وCONTRIBUTING لتطابق التشغيل الحالي.
- إزالة تعليمات الإدارة السابقة التي تصف Sveltia أو Supabase Auth أو GitHub PAT بوصفها متطلبات للوحة الحالية.
- لم تُجرَ أي تغييرات على موارد Supabase الحية.
- GitHub Pages هو مسار النشر المعتمد؛ حذف ملفات Cloudflare من Git لا يحذف موارد منشورة أو يغيّر DNS.

# سجل العمل — Worklog

**المشروع:** Larache Web Dev  
**المستودع:** `gpldroid/dev-v2`  
**آخر تحديث:** 2026-12-14

يسجل هذا الملف القرارات والتنفيذ والتحقق وما بقي مفتوحاً. التواريخ أدناه هي تواريخ الأحداث المسجلة في GitHub وسياق المشروع.

## 2026-12-07 إلى 2026-12-10 — الموقع والمحتوى

- تنظيم الموقع كتجربة متعددة الصفحات، وتحسين التنقل وتجربة الهاتف.
- إنشاء مكتبة المقالات والأدلة وصفحات الخدمات والمنصات.
- توحيد الهوية البصرية والخط العربي والأغلفة المتجهية للمقالات.
- تحسين canonical وOpen Graph وsitemap وبيانات JSON-LD.
- إضافة فحوص الجودة والروابط وSEO وPWA.
- أرشفة التجارب غير المنشورة في `docs/demos/`.


## 2026-12-14 — استبدال لوحة الإدارة بـDecap CMS

- بدء الترحيل على الفرع feature/decap-cms-admin دون تعديل main.
- اعتماد Decap CMS 3.19.0 على /admin/ مع backend الرسمي turbo-github.
- إعداد Editorial Workflow ومجموعات محتوى Hugo ووسائط static/uploads/.
- إزالة ملفات واجهة Supabase القديمة ومولد إحصاءات لوحة الإدارة وملفات migrations المرتبطة بها من فرع التنفيذ.
- تحديث فحوص البناء والنشر لتتحقق من ملفات Decap.
- أُدخل Site ID الذي زوّد به مالك الموقع في `static/admin/config.yml`؛ تبقى مطابقة المعرف وإعداد Admin URLs وربط GitHub App بحاجة إلى تحقق من لوحة Turbo.
- لم يتم تنفيذ SQL أو حذف بيانات أو جداول من مشروع Supabase الحي.

**ملاحظة:** البنود التاريخية التالية تصف البنية السابقة قبل الترحيل، وليست وصفاً للوحة الإدارة الجديدة.

## 2026-12-11 — ترحيل Hugo (PR #43)

- ترحيل الموقع إلى Hugo.
- الحفاظ على المقالات الـ47 والمسارات القديمة `.html`.
- تحديث وصف المشروع ومسار التحقق ليتوافقا مع البنية الجديدة.
- الحالة: مدمج في `main`.

## 2026-12-11 — إزالة التكامل التشغيلي غير المعتمد

أزيلت ملفات تكامل Worker والنشر والفحوص التشغيلية، ومنها:
- `.github/scripts/check_security_worker.py`
- `cloudflare/deploy-worker.sh`
- `cloudflare/response-header-transform-rule.json`
- `cloudflare/security-headers-worker.js`
- `cloudflare/worker-routes.json`

وأزيلت اختبارات Worker من workflow الجودة. بقيت المقالات والأدلة التي تتناول Cloudflare كمحتوى تحريري مستقل. لا تعتمد على وثائق تاريخية تصف Worker كجزء من التشغيل الحالي.

## 2026-12-11 — بوابة الإدارة وSupabase (PR #45)

أضيفت الملفات الأساسية:
- `static/admin/config.yml`: إعداد Sveltia CMS ومجموعات المحتوى.
- `static/admin/index.html`: نقطة دخول محرر المحتوى.
- `static/admin/portal.html` و`portal.css` و`portal.js`: بوابة الإدارة.
- `static/admin/supabase-config.js`: URL ومفتاح Publishable للواجهة.
- `supabase/migrations/20261211023013_admin_dashboard_setup.sql`: جداول الإدارة وسياسات RLS.
- `docs/ADMIN_SETUP.md`: دليل الإعداد.

قرارات التنفيذ:
- ملفات Markdown في GitHub هي مصدر المحتوى؛ لا توجد مزامنة مقالات إلى Supabase.
- Supabase مسؤول عن هوية أعضاء البوابة وسجل نشاطها.
- Sveltia CMS يستخدم GitHub PAT مستقلاً عن جلسة Supabase.
- لا تحفظ service_role أو GitHub PAT أو كلمة مرور في ملفات المستودع.

تم التحقق من وجود Auth user والعضوية الأولية بدور `owner` وفق سجل العمل. لم يتم اختبار تسجيل الدخول الفعلي بكلمة مرور المستخدم من المتصفح في هذه المراجعة.

## 2026-12-11 — نشر Hugo إلى GitHub Pages (PR #46)

- إضافة `.github/workflows/hugo-build.yml`.
- تثبيت Hugo Extended، بناء `public/`، تشغيل `validate_hugo_output.py`، ثم رفع Pages artifact.
- النشر إلى Pages عند push على `main`.
- الحالة: PR مدمج.

## 2026-12-11 — إصلاح تضمين ملفات الإدارة (PR #47)

- إضافة خطوة بعد بناء Hugo لنسخ `static/admin/.` إلى `public/admin/`.
- دمج PR #47.
- commit الدمج: `e17f388cc052cd17d8fcbdc95268a0f5657ce8ce`.
- تشغيل workflow رقم 167، ID `48701326707` اكتمل بنجاح.
- نجاح build وvalidation وupload artifact وdeploy.
- فحص artifact رقم `16481082737` والتأكد من وجود `admin/portal.html` و`admin/index.html` وبقية الملفات.

## 2026-12-11 — بلاغ 404 لمسار لوحة الإدارة (تم حله)

أبلغ مالك الموقع أن:
- الصفحة الرئيسية `https://larache.xyz/` تعمل.
- `https://larache.xyz/admin/portal.html` يعرض صفحة 404 المخصصة للموقع باللغة العربية.

الاستنتاج المحدود:
- المشكلة محصورة بحسب البلاغ في مسار لوحة الإدارة وليست عطل الصفحة الرئيسية.
- وجود الملف في الفرع وداخل artifact، ونجاح deployment job، لا يثبتان أن المسار الحي يقدم الملف.
- لم يكن فحص النشر السابق يتضمن اختبار HTTP للمسارات الحية؛ أضيف هذا الاختبار في PR #49 وأكد نجاح المسارات بعد إعادة النشر.
- لم يتم إثبات أن المشكلة من Supabase؛ طلب 404 يعني أن اختبار واجهة المصادقة لم يبدأ بعد.

الخطوة التشخيصية التي طُلبت ولم تسجل نتيجتها بعد:
- حُسمت المشكلة بفحص HTTP بعد النشر؛ المسارات الخمسة تعمل الآن.

## نقاط التسليم وقت بلاغ 404 (سجل تاريخي)

1. ابدأ من أحدث `main`.
2. اختبر `/admin/index.html` و`/admin/` و`/admin/portal.html` كلّاً على حدة، وسجل النتيجة.
3. افحص deployment الحالي وملفات Pages المنشورة قبل تغيير الكود.
4. لا تكرر نسخ ملفات الإدارة إلى `public/admin`؛ هذه الخطوة موجودة بالفعل.
5. لا تغيّر DNS أو إعدادات النطاق دون دليل.
6. أصلح السبب الجذري بفرع مستقل وPR، ثم تحقق من النشر والمسارات الحية.
7. بعد اختفاء 404 اختبر تسجيل دخول Supabase بواسطة مالك الحساب، ثم محرر Sveltia باستخدام GitHub PAT منفصل.
8. حدّث `PROJECT_STATUS.md` و`CHANGELOG.md` بهذا الدليل بعد كل تقدم مؤكد.

## فحوصات التنفيذ

```bash
hugo --minify --destination public
mkdir -p public/admin
cp -a static/admin/. public/admin/
python .github/scripts/validate_hugo_output.py
node --check static/admin/portal.js
node --check static/admin/supabase-config.js
```

ثم تحقق من:
- `public/admin/portal.html`
- `public/admin/index.html`
- `public/admin/portal.css`
- `public/admin/portal.js`
- `public/admin/supabase-config.js`
- نتائج GitHub Actions ونشر Pages
- استجابة الروابط على النطاق الحي

**آخر حالة مؤكدة:** PR #49 مدمج، وفحص HTTP بعد النشر رقم 171 نجح للمسارات الخمسة؛ المتبقي هو اختبار بيانات اعتماد المالك وGitHub PAT من متصفحه.


## 2026-12-11 — إصلاح إتاحة الإدارة والتحقق الحي (PR #49)

- إضافة تحقق Hugo إلزامي من وجود ملفات `/admin/` الأساسية وفحص روابط البوابة الداخلية.
- إضافة فحص HTTP بعد نشر GitHub Pages، مع query فريد مرتبط بالـcommit لمنع الاعتماد على استجابة مخبأة.
- دمج PR #49 في `main`؛ commit الدمج `7e7034850e155cb764508b53332eb9ef172748db`.
- workflow run #171، ID `48705475068` اكتمل بنجاح.
- نجح فحص النشر الحي لكل من `/admin/portal.html` و`/admin/index.html` و`/admin/portal.css` و`/admin/portal.js` و`/admin/supabase-config.js` على `https://larache.xyz`.
- تم فحص مشروع Supabase `snkvsoevpqwmoflplhzh` وتأكدت حالة `ACTIVE_HEALTHY`، وجود جدولي الإدارة مع RLS، ووجود عضوية واحدة بدور `owner` مرتبطة بمستخدم Auth مؤكد البريد.
- تم التحقق من أن مفتاح Publishable في `static/admin/supabase-config.js` يطابق مفتاح المشروع النشط.
- لم يتم تسجيل دخول فعلي بكلمة مرور المالك، ولم يتم اختبار GitHub PAT داخل Sveltia؛ يجب على المالك إكمالهما من متصفحه دون مشاركة أسرار الدخول.

## نقاط التسليم الحالية

1. افتح `https://larache.xyz/admin/portal.html` وسجل الدخول بحساب Supabase المالك.
2. بعد الدخول، تأكد من ظهور دور `owner` وسجل النشاط.
3. افتح محرر المحتوى من البوابة أو `https://larache.xyz/admin/`.
4. استخدم Fine-grained PAT للمستودع `gpldroid/dev-v2` بصلاحيات Contents وPull requests (Read and write) وMetadata (Read-only).
5. أنشئ مسودة اختبارية فقط، وتحقق من عمل Editorial Workflow دون نشرها قبل المراجعة.


## 2026-12-11 — تشديد صلاحيات Supabase وتوثيق migrations

- روجعت ACLs الفعلية لجداول `admin_members` و`admin_activity`؛ كانت أدوار anon تملك grants افتراضية رغم أن RLS لم تسمح لها بقراءة الصفوف.
- طُبقت migration `20261211032739_lock_down_admin_table_grants`: إزالة جميع صلاحيات anon وPUBLIC، وإعادة منح authenticated الحد الأدنى المطلوب فقط.
- طُبقت migration `20261211032755_restrict_rls_event_trigger_function`: سحب EXECUTE عن دالة `public.rls_auto_enable()` من anon وauthenticated وPUBLIC؛ event trigger `ensure_rls` بقي مفعلاً.
- أُعيد التحقق من ACLs: anon لا يستطيع قراءة أو إدخال بيانات الإدارة؛ authenticated يستطيع قراءة العضوية وقراءة/إدخال النشاط فقط.
- اختفى تحذيرا SECURITY DEFINER المتعلقان بـ `rls_auto_enable` من Supabase Security Advisor. بقي تحذير واحد: Leaked Password Protection غير مفعّل.
- وُحّدت أسماء ملفات migration في المستودع مع الإصدارات الفعلية المسجلة في Supabase.


## 2026-12-11 — دمج تشديد Supabase والتحقق النهائي (PR #51)

- دمج PR #51 في `main`؛ commit الدمج `41f4dd4a4ee52ef6213512b24c25baaf5a65c34e`.
- مزامنة ملفات migrations مع الإصدارات المسجلة فعلياً في مشروع Supabase.
- إعادة نشر GitHub Pages عبر run #177، ID `48706196515`؛ البناء والنشر وفحص HTTP للمسارات الإدارية اكتملت بنجاح.
- artifact `github-pages` رقم `16482879022`.
- بقيت خطوات تتطلب مالك الحساب: اختبار كلمة مرور Supabase، إنشاء/إدخال Fine-grained GitHub PAT في Sveltia، وتفعيل Leaked Password Protection من إعدادات Auth.


## 2026-12-11 — توحيد مسار الدخول وإزالة طلب GitHub Access Token

بلاغ المالك: مساران للدخول إلى الإدارة، حيث كان `/admin/` يفتح Sveltia CMS ويطلب لصق Access Token بدلاً من شاشة دخول Supabase.

التنفيذ على الفرع `fix/admin-single-entry`:
- استبدال `static/admin/index.html` بتحويل فوري (meta refresh + JavaScript) إلى `/admin/portal.html`.
- إزالة تحميل Sveltia CMS من نقطة الدخول العامة.
- إزالة بطاقة CMS التي كانت تعيد المستخدم إلى `/admin/`، واستبدالها برابط إلى مجلد المحتوى في GitHub.
- إزالة معالج نشاط CMS القديم من `portal.js`.
- تحديث فاحص Hugo ليفشل إذا لم يحوّل `admin/index.html` إلى بوابة Supabase أو إذا عاد تحميل Sveltia.
- تحديث فحص النشر للتحقق من أن كلا المسارين `/admin/` و`/admin/index.html` يعرضان التحويل إلى بوابة الدخول الموحدة.
- تحديث README وADMIN_SETUP وPROJECT_STATUS وCHANGELOG.

الهدف النهائي: يفتح كل من `https://larache.xyz/admin/` و`https://larache.xyz/admin/portal.html` شاشة Supabase نفسها، ولا يطلب الموقع لصق GitHub token. إدارة المحتوى مؤقتاً عبر GitHub مباشرة بعد تسجيل الدخول المعتاد إلى GitHub.

**الحالة:** التغييرات محفوظة في فرع إصلاح مستقل؛ يلزم تشغيل الفحوص ثم مراجعة PR ودمجه ونشره قبل اعتبار الإصلاح حياً.


## نتيجة توحيد الدخول — PR #53 (مكتمل)

- دُمج PR #53 في `main`: <https://github.com/gpldroid/dev-v2/pull/53>.
- commit الدمج: `dd82545284f9483351001a8963cc0d23e89db158`.
- GitHub Actions run #181، ID `48787313218`: <https://github.com/gpldroid/dev-v2/actions/runs/48787313218>.
- نجح Hugo build والتحقق من المسارات وSEO.
- نجح نشر GitHub Pages.
- نجح HTTP smoke test بعد النشر لمسارات الإدارة، بما فيها `/admin/` و`/admin/index.html` و`/admin/portal.html` وأصول CSS/JS.
- النتيجة: كلا المسارين القديمين يحوّلان الآن إلى بوابة Supabase الموحدة؛ شاشة لصق GitHub Access Token لم تعد جزءاً من نقطة دخول الإدارة.
- تحرير المحتوى يتم عبر مستودع GitHub مباشرة حتى اعتماد تدفق OAuth آمن إذا أُعيد CMS مستقبلاً.


## 2026-12-11 — مراجعة تشغيلية لإدارة الموقع

- فحص المستودع من آخر commit على `main` ومراجعة ملفات لوحة الإدارة وHugo وGitHub Actions وmigrations.
- إعادة التحقق من مشروع Supabase: الحالة `ACTIVE_HEALTHY`، وجدولا الإدارة مع RLS، وحسابا الإدارة مسجلان بدور `admin`.
- مراجعة سياسات RLS وACL الفعلية؛ لم تكن هناك حاجة إلى migration جديدة أو منح صلاحيات إضافية.
- فحص سجلات Auth خلال آخر 24 ساعة؛ رُصدت عمليات GitHub OAuth ناجحة. لا يعوّض ذلك اختبار المتصفح النهائي.
- رصد عيب واجهة: خطأ استعلام `admin_members` كان يعامل كأنه حساب غير مسجل، ما قد يؤدي إلى تسجيل خروج خاطئ. أُصلح الفصل بين خطأ قاعدة البيانات وغياب العضوية.
- رصد عيب عرض: أعداد المقالات والأقسام كانت مكتوبة يدوياً في HTML. أضيف مولّد إحصاءات من ملفات Markdown وفحص JSON داخل CI.
- إصلاح ترتيب سجل النشاط حتى يتم تسجيل حدث الدخول قبل إعادة تحميل القائمة.
- الحفاظ على Supabase Publishable key وRLS وملفات AdSense وSEO وGitHub Pages دون تغيير بيانات الاعتماد.
- أُنشئ فرع `fix/admin-portal-operational-accuracy` من `main` لإجراء التعديلات وفتح PR بعد اجتياز الفحوص.
- حدود التحقق: لا يمكن تنفيذ إدخال كلمة المرور أو اختبار callback من متصفح المالك داخل بيئة الأدوات؛ ولا يوجد GitHub App authenticator مستقل لإتاحة محرر محتوى مدمج حالياً.


## نتيجة دمج تحسينات لوحة الإدارة — PR #59

- دمج PR #59 في `main`: https://github.com/gpldroid/dev-v2/pull/59.
- commit الدمج: `d217136390c35a162d4c3f2050048eb098869656`.
- نجح GitHub Actions run #973 لفحوص الموقع وPython وJavaScript.
- نجح GitHub Actions run #194 لبناء Hugo والتحقق من المخرجات.
- بعد الدمج، نجح Pages run #195، بما في ذلك النشر وفحوص HTTP الحية لمسارات الإدارة وملف `/admin/site-stats.json`.
- لا تزال المصادقة النهائية تحتاج تجربة من متصفح المالك؛ لا يمكن للـCI إدخال كلمة المرور أو تأكيد تجربة المستخدم.


## 2026-12-11 — تنظيم بنية المستودع

- نقل صفحات HTML القديمة ونسخ ملفات الجذر العامة إلى `legacy/` مع الاحتفاظ بمساراتها النسبية داخل الأرشيف.
- أصبح `legacy/` مجموعة مرجعية لاختبارات regression؛ لم تُحذف صفحات أو مقالات.
- نقل ملف `llms.txt` إلى `static/llms.txt` ليكون ضمن Hugo/Pages output.
- أرشفة إعداد Sveltia CMS القديم في `docs/archive/` لأنه لم يعد جزءاً من مسار الإدارة النشط.
- تحديث فاحصي الموقع لقراءة صفحات legacy والتحقق من الملفات العامة من `static/`.
- توثيق الهيكل في `docs/REPOSITORY_STRUCTURE.md` وتحديث `README.md` و`PROJECT_CONTEXT.md` وخطة ترحيل Hugo.
- الحفاظ على `content/` و`layouts/` و`assets/` و`static/admin/` وmigrations وإعدادات النطاق دون تغيير وظيفي.


- اكتمل تنظيم المستودع عبر PR #62، ودمج في `main` بالالتزام `9ee429660833d56f5d113f256dae210b7c580114`.
- نجح فحص الجودة بعد الدمج (run #1005)، ونجح بناء Hugo والتحقق من المخرجات ونشر GitHub Pages (run #208، ID `48882808541`).
- نجح فحص HTTP بعد النشر لمسارات لوحة الإدارة؛ وضمن فاحص Hugo وجود `llms.txt` في المخرجات المنشورة.


## 2026-12-11 — روابط التواصل والتنقل وتحميل المقالات

- إضافة رابط Facebook إلى التذييل مع أيقونة Font Awesome بلون Facebook الأزرق الأصلي ورابط الملف الشخصي الذي حدده المستخدم.
- إضافة زري تنقل عائمين للانتقال إلى أعلى الصفحة وأسفلها، مع تسميات وصول ودعم reduced motion ومسافات آمنة على الهاتف.
- تفعيل Hugo pagination لمكتبة المقالات بواقع 8 مقالات في الصفحة.
- إضافة زر «تحميل المزيد» لتحميل الصفحة التالية وإلحاق المقالات دون إعادة تحميل الصفحة، مع رابط تنقل بديل عند تعطيل JavaScript.
- استخراج بطاقة المقال إلى partial مشترك لتوحيد عرض القوائم.
- فحوص الجودة وبناء Hugo نجحت في PR #63، ثم دُمجت التغييرات في main.


## 2026-12-11 — إصلاح ألوان أيقونات التواصل في Footer

- تحديد السبب الجذري: قواعد CSS العامة للتذييل وحالات hover وتأثيرات التوهج الذهبية كانت تتغلب على ألوان العلامات التجارية.
- إضافة فئات مستقلة لروابط Facebook وWhatsApp وGitHub والبريد الإلكتروني.
- فرض ألوان العلامات التجارية في الحالة العادية وHover وFocus مع إزالة التوهج والظل الذهبي عن الأيقونات فقط.
- الحفاظ على خلفية التذييل والحدود والهوية الذهبية العامة دون تغيير.
- التحقق المطلوب: بناء Hugo وفحوص CSS/HTML ثم اختبار حالات الأيقونات بعد النشر.


## 2026-12-11 — ضبط موضع أزرار التمرير وألوان أيقونات التذييل

- نقل مجموعة Scroll to Top/Bottom إلى الجهة اليمنى، مقابل زر WhatsApp العائم الموجود يسار الشاشة، مع ضبط موضعها على الشاشات الصغيرة.
- إزالة رابط WhatsApp من أيقونات التواصل داخل Footer مع الإبقاء على زر WhatsApp العائم.
- تشديد ألوان أيقونات Facebook وGitHub والبريد في Footer على مستوى الرابط ورمز Font Awesome نفسه، بما في ذلك `-webkit-text-fill-color` لمنع تأثيرات النص الذهبية الموروثة.
- الإبقاء على ألوان وروابط التواصل الأخرى وعدم تغيير هوية الموقع العامة.


## 2026-12-11 — مركز أدوات الويب (PR #66)

- إنشاء قسم Hugo مستقل على `/tools/` مع بحث فوري وفلاتر SEO والمطورين وBlogger.
- إضافة 12 صفحة أدوات عملية: Meta Generator، SERP Preview، Robots.txt، Sitemap XML، Schema JSON-LD، JSON Formatter، HTML Formatter، CSS Formatter، JavaScript Minifier، Word Counter، SEO Slug، وBlogger HTML Cleaner.
- المعالجة محلية في المتصفح ولا يتم إرسال مدخلات المستخدم إلى خادم خارجي.
- إضافة رابط مركز الأدوات إلى القائمة الرئيسية وقائمة الهاتف.
- تصحيح Hover أيقونة Facebook: أزرق في الحالة العادية وذهبي عند المرور أو التركيز.
- لم يتم تعديل إعدادات AdSense أو Search Console أو Analytics أو Supabase أو روابط المقالات الحالية.


## 2026-12-11 — تحسين مركز الأدوات وتبسيط الصفحة الرئيسية

- تم التحقق من أن PR #66 مدمج بالفعل في `main` وأن نشر Pages بعده نجح (run ID `48892051612`)، مع نجاح فحوص الجودة (run ID `48892051492`).
- أُنشئ فرع `feat/tools-quality-and-homepage-refresh` من أحدث `main` لتفادي قاعدة PR #67 القديمة والتعارضات مع تغييرات مركز الأدوات.
- إزالة شريط مؤشرات الخطوات الأربعة وقسم «طريقة العمل» وكتلة «لديك مشروع أو مشكلة تقنية؟» من الصفحة الرئيسية فقط؛ لم تُحذف الصفحات المستقلة أو مساحة AdSense أو بقية أقسام الصفحة.
- استبدال تصغير JavaScript القائم على Regex بمحرك Terser 5، واعتماد Prettier 3 لتنسيق HTML/CSS/JavaScript.
- إضافة تنزيل النتائج وإحصاء الحجم والحروف ورسائل حالة واضحة، وتحسين لوحة الأدوات وإمكانية الوصول والاستجابة للشاشات الصغيرة.
- لا تُرسل المدخلات إلى خدمة معالجة؛ مكتبات التنسيق تُحمّل من jsDelivr عند الاستخدام، ويحتاج تحميلها الأول إلى اتصال إنترنت.
- تحديث README وCHANGELOG وPROJECT_STATUS وخريطة بنية المستودع.
- الحالة عند كتابة هذا السجل: التغييرات على فرع مراجعة، وليست منشورة بعد. يلزم نجاح CI والدمج وفحص النشر الحي قبل اعتمادها.


## نتيجة دمج ونشر مركز الأدوات والصفحة الرئيسية — 2026-12-11

- دُمج PR #69 في `main` بالالتزام `b96dc8636378907386c55af3a45a9a1c61074c1a`؛ حسّن محركات الأدوات وأزال الكتل المحددة من الصفحة الرئيسية.
- دُمج PR #70 لإضافة اختبارات النشر الحي للمسارات العامة ومركز الأدوات، ثم PR #71 لتصحيح اختبار العنوان بحيث لا يتعارض مع رابط صفحة طريقة العمل في القائمة العامة، وPR #72 لجعل فحص صفحات الأدوات متوافقاً مع إزالة Hugo لبعض علامات الاقتباس أثناء HTML minification.
- دُمج PR #72 في `main` بالالتزام `809bb02a2a86dd59a471f4d96e1297aaff4dcb9d`.
- GitHub Actions run `48893493132`: Hugo build وroute/SEO validation ورفع Pages artifact والنشر وفحوص HTTP الحية اكتملت جميعها بنجاح.
- فحص النشر الحي تحقق من الصفحة الرئيسية، علامة AdSense، مكتبة المقالات، غياب كتل الصفحة الرئيسية المحذوفة، مركز `/tools/`، وجميع صفحات الأدوات الاثنتي عشرة، بالإضافة إلى اختبارات الإدارة الحالية.
- PR #67 القديم أُغلق بوصفه superseded؛ كل تغييرات الصفحة الرئيسية المطلوبة أُعيد تنفيذها على أحدث `main` ضمن PR #69.
- لم تُغيّر إعدادات Supabase أو RLS أو بيانات الاعتماد، ولم تُحذف روابط المقالات أو إعدادات AdSense/Search Console/Analytics.


## 2026-12-11 — المرحلة التالية: توسيع مركز الأدوات

- أُنشئ فرع `feat/expand-tools-center` من أحدث `main` بعد توثيق النشر الناجح.
- إضافة خمس أدوات عملية جديدة: Open Graph/Twitter Cards، مولّد `.htaccess`، محوّل JSON وCSV، مولّد FAQ Schema، وفاحص كثافة الكلمات المفتاحية.
- تحديث صفحة مركز الأدوات لتضم 17 أداة، وتوسيع فاحص Hugo للتحقق من عدد البطاقات والمسارات الجديدة.
- إضافة اختبارات HTTP بعد النشر للمسارات الجديدة الخمسة.
- دُمج PR #74 في `main` بالالتزام `72d28e3062d8241313c5db54d0d8a2ad86d5110c`.
- نجح GitHub Actions run `48893942344`: بناء Hugo، التحقق من جميع الصفحات والمسارات، نشر GitHub Pages، وفحوص HTTP الحية للمسارات الخمسة الجديدة والصفحة الرئيسية ومركز الأدوات والإدارة.
- الحالة النهائية: 17 أداة منشورة، واختبارات CI والنشر الحي مكتملة بنجاح.


## تجربة اكتشاف المقالات وأغلفة الأدوات — 2026-12-11

- استبدال زر مكتبة المقالات العام بسحابة تصنيفات تفاعلية تربط مباشرة بأرشيف المقالات مع فلترة قابلة للمشاركة عبر query string.
- إضافة «قد يعجبك» و«ذات صلة» أسفل صفحات المقالات، بأربع بطاقات أولية لكل قسم وزر مستقل يكشف أربع بطاقات أخرى في كل مرة.
- اختيار «ذات صلة» بمطابقة التصنيفات المشتركة مباشرة، مع قائمة احتياطية من المقالات الأحدث عند غياب المطابقة؛ «قد يعجبك» تستبعد المقال الحالي وقائمة ذات الصلة.
- إنشاء 17 رسماً توضيحياً SVG مستقلاً بأبعاد 1200×675، لكل أداة غلافها الخاص داخل صفحة الأداة.
- إضافة أنماط responsive وتحسينات وصول وتحميل صور محسّن.
- توسيع فحوص Hugo والنشر الحي للتحقق من سحابة التصنيفات، أقسام التوصية، أزرار تحميل المزيد، وملفات الأغلفة السبعة عشر.
- لا تغيير على مسارات المقالات أو إعدادات Supabase/RLS أو AdSense أو Search Console أو Analytics.

**الفرع:** `feat/article-discovery-tool-covers` — دُمج PR #76 ونُشر بنجاح؛ راجع نتيجة التحقق أدناه.


## نتيجة دمج ونشر تحسينات المقالات وأغلفة الأدوات — PR #76

- دُمج PR #76 في `main` بالالتزام `4a8404595c80485b9291c81b98c3b1ade538edc3`.
- نجح فحص Site Quality رقم `48896864680`، وبناء Hugo والتحقق من المخرجات ونشر GitHub Pages واختبارات HTTP الحية في run `48896864588`.
- تحققت اختبارات النشر من سحابة التصنيفات على الصفحة الرئيسية، واختفاء زر مكتبة المقالات القديم، وظهور قسمي «قد يعجبك» و«ذات صلة» وأزرار التحميل، وإتاحة جميع الأغلفة الـ17.
- رابط المقال الذي اختُبر بعد النشر: `/blog/articles/planning-business-website.html`.
- النتيجة: التغييرات منشورة على `https://larache.xyz/`، وأغلفة الأدوات متاحة تحت `/assets/images/tools/`.


## 2026-12-12 — إصلاح فهرس المقالات والخط والقائمة العلوية

- فحص قالب المقالات وملفات المحتوى: سبب غياب TOC أن العناوين الرئيسية في المقالات موجودة كعناصر HTML خام، بينما الاعتماد السابق كان على `.TableOfContents` الذي لا يفهرس تلك العناوين.
- إضافة حاوية TOC لكل مقال وتوليد القائمة من عناصر H2/H3 في DOM بعد العرض؛ إنشاء IDs عربية/Unicode فريدة، مع قائمة فرعية لعناوين H3.
- تفعيل إعداد Hugo TOC لعناوين Markdown لتغطية المحتوى الجديد.
- اكتشاف سبب تبدل الخط: Tajawal كان يُحمّل عبر stylesheet مؤجل (media=print) ثم يفعّله JavaScript بعد أول عرض. أصبح stylesheet عادياً مع display=optional لتجنب تبديل الخط بعد العرض.
- إعادة بناء التنقل: قائمة «تصنيف الأدوات» ديناميكية من صفحات الأدوات الـ17 حسب التصنيف، وقائمة «الخدمات» تضم الخدمات والمنصات وطريقة العمل والأسعار؛ نسخة متجاوبة للهاتف.
- تحديث فاحص Hugo للتحقق من وجود حاوية TOC ومولدها، stylesheet الخط المستقر، وروابط الأدوات في القائمة الرئيسية.
- تعديل فاحص legacy فقط لقبول اسم الشعار القديم المحذوف كمرجع تاريخي لأصل العلامة الحالي؛ لم يتم تغيير صورة الشعار أو اسمها أو مسارها الحالي.
- لا تغيير على روابط المقالات أو AdSense أو Search Console أو Analytics أو Supabase/RLS أو النطاق أو إعدادات النشر.
- الحالة: على فرع مراجعة مستقل؛ ينتظر CI وPR ثم الدمج والنشر والتحقق الحي.


## التسليم النهائي — 2026-12-12

- دمج Pull Request #87 إلى `main` باستخدام Squash Merge.
- Merge commit: `d70c01b21412aa9715f3ee71838c7e0b77bb5973`.
- Site Quality: نجاح.
- Hugo build، توليد الأغلفة الـ53، والتحقق من المسارات وSEO: نجاح.
- Lighthouse mobile/desktop: نجاح؛ CLS يساوي 0 في التقريرين.
- GitHub Pages deployment وsmoke tests لفهرس المقالات والقائمة والخط: نجاح.
- الموقع المنشور: https://larache.xyz/.
- تقارير Lighthouse: artifact ضمن https://github.com/gpldroid/dev-v2/actions/runs/49038762441.
- توثيق حالة التسليم ونقطة الانطلاق التالية في `docs/NEXT_SESSION.md`.


## 2026-12-13 — إزالة فهرس محتويات المقالات

- بناءً على طلب المستخدم، إزالة صندوق «محتويات المقال» نهائياً من قالب المقالات.
- حذف منطق إنشاء الفهرس من `assets/js/app.js` وأنماطه من `assets/css/style.css` وإعداد Hugo `markup.tableOfContents`.
- تحديث فاحص Hugo للتحقق من غياب TOC، وإزالة اختبارات النشر الحي التي كانت تتوقع وجوده.
- تحديث ملفات التوثيق وخطة الاستكمال لتوضيح أن غياب TOC مقصود.
- لا تعديل على محتوى المقالات أو عناوينها أو روابطها الدائمة أو بقية وظائف الموقع.
- التغييرات على فرع `remove/article-toc`؛ بانتظار CI ثم الدمج والنشر.


## 2026-12-16 — تشخيص Lighthouse وإصلاح الوصول والتحميل الأولي

- كشف فشل Hugo workflow أن فاحص الوصول كان يسجل روابط أغلفة المقالات والأدوات المخفية عن لوحة المفاتيح وقارئ الشاشة كروابط بلا أسماء. جرى تصحيح الفاحص ليتجاهل الروابط الزخرفية التي تحمل `aria-hidden="true"` أو `tabindex="-1"`، مع إبقاء فحوص عناصر التحكم والروابط الفعلية.
- أظهر Lighthouse على الهاتف: Performance 67/100، Accessibility 96/100، Best Practices 100/100، SEO 100/100. وعلى سطح المكتب: 95/100، 96/100، 100/100، 100/100 على الترتيب.
- مؤشرات الهاتف: FCP 4.4s، LCP 6.4s، TBT 0ms، CLS 0. أشار التقرير إلى CSS حاجب للرسم، CSS غير مستخدم، أحجام صور أكبر من العرض، وpreload زائد لملف Font Awesome.
- إزالة CSS مكتبة الكتب من الصفحة الرئيسية لأنها لا تعرض واجهة المكتبة، مع إبقاء تحميله في صفحات `/books/`، وإزالة preload لملف Font Awesome مع الاحتفاظ بتحميله المؤجل الحالي.
- الفرع: `fix/lighthouse-accessibility-audit`، PR #144. اجتاز Hugo build والتحقق من المسارات وSEO وفحص الوصول، كما اجتاز Lighthouse mobile/desktop الحدود الحالية.
- تقارير Lighthouse محفوظة كـartifact في تشغيل PR #144: https://github.com/gpldroid/dev-v2/actions/runs/49728883414.
- لم يتم دمج التغيير أو نشره بعد في هذه المرحلة؛ لا تعتبر نتائج المعاينة نتائج الموقع الحي.


## 2026-12-16 — تقليل نقل صور أغلفة المقالات على الهاتف

- أظهر تقرير Lighthouse أن صور أغلفة المقالات تُرسل بدقة 1200×675 رغم عرضها داخل بطاقات بعرض يقارب 350–380px، مع توفير محتمل يصل إلى 188KiB على الهاتف في اختبار البناء.
- تحديث `generate_article_images.py` لإنشاء نسخ WebP بعرض 480px و768px بالإضافة إلى الأصل 1200px، مع فحوص لأبعاد وصيغة كل نسخة.
- تحديث `layouts/partials/article-cover.html` لإضافة `srcset` و`sizes` للصور المولدة من `/images/posts/`؛ الصفحات ذات الصور الأخرى لا تتغير.
- توسيع `validate_hugo_output.py` للتحقق من وجود النسخ المتجاوبة وخصائص `srcset` في الصفحة الرئيسية.
- هذه الخطوة تستهدف خفض حجم نقل الصور على الهاتف دون تغيير التصميم أو أبعاد البطاقات.


## 2026-12-16 — تصغير CSS قبل Lighthouse والنشر

- إضافة `rcssmin==1.1.2` إلى متطلبات البناء، وإنشاء `.github/scripts/minify_css.py` لتصغير ملفات CSS التابعة للموقع داخل مخرجات Hugo فقط.
- إضافة خطوة التصغير بعد `hugo --minify` وقبل فحص الوصول وLighthouse ورفع artifact؛ وبذلك تستخدم تقارير الأداء وGitHub Pages الأصول نفسها.
- تحديث Site Quality لفحص صياغة سكربت التصغير.
- لا يتم تغيير ملفات CSS المصدرية أو تصميم الواجهة؛ التصغير يقتصر على إزالة المسافات والتعليقات غير اللازمة في نسخة النشر.


## 2026-12-16 — معالجة Total Blocking Time في فحص الهاتف الحي

- تقرير Lighthouse الحي أظهر 1,240ms من TBT و16 مهمة طويلة. من بينها مهام AdSense بطول 406ms و322ms، إضافة إلى مهام غير منسوبة وCloudflare Insights.
- تعديل `layouts/partials/head.html` للاحتفاظ بإعداد الناشر في meta tag بدلاً من تنفيذ مكتبة الإعلانات فوراً في `<head>`.
- تعديل `assets/js/app.js` لتحميل مكتبة AdSense بعد حدث `window.load` بثلاث ثوانٍ. التكامل ومعرّف الناشر محفوظان؛ لا إزالة للإعلانات.
- توسيع `validate_hugo_output.py` للتأكد من استمرار التكامل ومنع رجوع تحميل AdSense إلى المسار الحرج.
- يجب إعادة فحص Lighthouse الحي بعد النشر لقياس الأثر على TBT وظهور الإعلانات، والتأكد من عدم تأثر سلوك الموقع.

## 2026-12-18 — تدقيق مكتبة المقالات وخارطة الطريق

- مراجعة شجرة المستودع وتأكيد وجود 87 ملف Markdown في content/blog/articles وقت الفحص.
- مراجعة دليل المحتوى الإلزامي وسياسة أغلفة المقالات وإعداد Hugo.
- إعداد docs/CONTENT_AUDIT.md لتوثيق النطاق والتغطية الموضوعية ومخاطر التداخل وما يحتاج إلى تحقق إضافي.
- إعداد docs/CONTENT_ROADMAP.md لترتيب دفعات التوسع ومعايير قبول المقالات.
- إضافة .github/scripts/audit_content_inventory.py لتوليد توزيع دقيق قابل لإعادة الإنتاج من ملفات Front Matter محلياً.
- لم تُنشأ مقالات جديدة ولم تتغير قوالب الموقع أو التصميم أو الروابط المنشورة.
- يلزم تشغيل السكربت على نسخة المستودع ومراجعة ناتجه قبل اعتماد الأعداد النهائية حسب التصنيف أو بدء الكتابة.



## 2026-12-20 — نشر PR #204 والتحقق من المسارات الحية

- دمج PR #204 إلى main بالـ commit `293ec13ac80ab2f3bda9277864d245acc866b5bc`.
- Site Quality run 50565917751: نجاح.
- Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse run 50565917628: نجاح.
- Create initial release run 50565917709: نجاح.
- Smoke Tests تحققت من 36 مسار مقال حديث في Sitemap واستجابة صفحات المقالات وعلامة recommended-title.
- Lighthouse: الهاتف median 76 (73/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- تم إعداد دفعة مراجعة تالية: GA4 Audiences، Google Crawl Budget/Server Logs، WooCommerce HPOS Migration.


## 2026-12-20 — دمج PR #205 وبدء تحقق النشر

- دمج PR #205 إلى main بالـ commit `f15891a35e9cdcf0a349fd227e31a9cdb27f9107`.
- Site Quality run 50566426470: نجاح.
- Hugo build run 50566426379: نجاح؛ Build, taxonomy/archive, SEO/JSON-LD, Accessibility وPages artifact كلها نجحت.
- Lighthouse في PR: الهاتف median 76 (64/76/77)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- Cloudflare Workers Builds: نجاح.
- GitHub Pages deployment وSmoke Tests وLighthouse post-merge run 50566671720: نجاح.
- Smoke Tests تحققت من 39 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 76 (76/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.


## 2026-12-20 — اكتمال نشر PR #205

- تأكد نشر 150 مقالاً على `https://larache.xyz/` بعد نجاح GitHub Pages deployment.
- Hugo build، Site Quality، Create release، Cloudflare Workers Builds وLighthouse: نجاح.
- Smoke Tests تحققت من 39 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 76 (76/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.


## 2026-12-20 — دمج PR #206 وبدء تحقق النشر

- دمج PR #206 إلى main بالـ commit `3dbe00d7f092afe2a22500568c76a2541de8e13a`.
- فحوص PR: Site Quality وHugo build وtaxonomy/archive وSEO/JSON-LD وAccessibility وLighthouse وCloudflare Workers Builds: نجاح.
- Lighthouse في PR: الهاتف median 76 (77/76/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- Site Quality وGitHub Pages deployment وSmoke Tests وLighthouse بعد الدمج run 50567721062 و50567721027: نجاح.
- Smoke Tests تحققت من 42 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 76 (77/76/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.


## 2026-12-20 — اكتمال نشر PR #206

- تأكد نشر 153 مقالاً على `https://larache.xyz/` بعد نجاح GitHub Pages deployment.
- Hugo build وSite Quality وCreate initial release وCloudflare Workers Builds وLighthouse: نجاح.
- Smoke Tests تحققت من 42 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 76 (77/76/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.


## 2026-12-20 — دمج PR #207 وبدء تحقق النشر

- دمج PR #207 إلى main بالـ commit `9f35a9defa3ddcda6c895710d027822fbd70d855`.
- Site Quality run 50568426161: نجاح.
- Hugo build run 50568426126: نجاح.
- فحوص PR: Site Quality وHugo وtaxonomy/archive وSEO/JSON-LD وAccessibility وLighthouse وCloudflare Workers Builds: نجاح.
- Lighthouse في PR: الهاتف median 76 (77/76/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- GitHub Pages deployment وSmoke Tests وLighthouse بعد الدمج run 50568426126: نجاح.
- Smoke Tests تحققت من 45 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 76 (68/76/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.


## 2026-12-20 — اكتمال نشر PR #207

- تأكد نشر 156 مقالاً على `https://larache.xyz/` بعد نجاح GitHub Pages deployment.
- Hugo build وSite Quality وCreate initial release وCloudflare Workers Builds وLighthouse: نجاح.
- Smoke Tests تحققت من 45 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 76 (68/76/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.


## 2026-12-20 — دمج PR #208 وبدء تحقق النشر

- دمج PR #208 إلى main بالـ commit `8aaf6d610d0fc978e9fde8409e4eec90d2435e9e`.
- Site Quality run 50569517972: نجاح.
- Hugo build run 50569517945: نجاح؛ تم توليد 159 غلافاً والتحقق من اكتشاف 159 مقالاً في الأرشيف.
- Lighthouse في PR: الهاتف median 76 (76/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- Cloudflare Workers Builds: نجاح.
- GitHub Pages deployment وSmoke Tests وLighthouse بعد الدمج run 50569517945: نجاح.
- Smoke Tests تحققت من 48 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 77 (77/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.


## 2026-12-20 — اكتمال نشر PR #208

- تأكد نشر 159 مقالاً على `https://larache.xyz/` بعد نجاح GitHub Pages deployment.
- Hugo build وSite Quality وCreate initial release وCloudflare Workers Builds وLighthouse: نجاح.
- Smoke Tests تحققت من 48 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 77 (77/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.


## 2026-12-20 — إعادة تسوية PR #210 فوق main

- فحوص PR #210 الأصلية على commit `13cce01f7a8210dfba2bb18047c1a79232d9ed90`: Site Quality وHugo build وtaxonomy/archive validation وSEO/JSON-LD وAccessibility وLighthouse جميعها نجحت.
- كشف فحص التفرع أن main يحتوي بالفعل مقال GA4 Measurement Protocol آخر بالموضوع نفسه؛ نشر المقال الثاني بعنوان ومسار مختلفين كان سيكرر النية والمحتوى.
- أُعيد تنظيم التغيير على فرع `content/pr210-rebased-consolidated`: الاحتفاظ بمقال Lighthouse CI، وتوجيه مسار GA4 المقترح إلى المقال الأساسي عبر Hugo alias، وتحديث سجلات المشروع إلى 165 مقالاً.
- يلزم انتظار CI للفرع الموحد والتحقق من مسارات المقالات بعد النشر قبل إتمام الدمج.


## 2026-12-21 — الدفعة الثانية وتحسين جداول المقالات

- أضيفت أربعة مقالات: A2A وAgentic AI Control Plane في الذكاء الاصطناعي، وRetail Media Incrementality وFirst-Party Data Privacy-First في التسويق الرقمي.
- أضيفت أربعة مخططات SVG أصلية داخل المتن، وجداول تطبيقية ومراجع رسمية وروابط داخلية سياقية.
- بعد الإضافة يصبح العدد المتوقع 197 مقالاً، منها 10 في الذكاء الاصطناعي و10 في التسويق الرقمي؛ ينتظر تأكيد فاحص الجرد والتصنيف في CI.
- أضيفت قواعد CSS محصورة في `.article-page .content table` و`.article-page .body table`: سطح أبيض ونص داكن وترويسة وفواصل واضحة وتمرير أفقي على الهاتف. لم تتغير قوالب HTML أو JavaScript أو سلوك الموقع.
- أضيف فحص Lighthouse للهاتف لعشر صفحات مقالات حديثة (6 مقالات الدفعة السابقة و4 مقالات الدفعة الحالية) إلى مسار CI، مع الاحتفاظ بتقارير JSON.
- خط الأساس السابق من آخر تشغيل ناجح: الصفحة الرئيسية Mobile 76 وDesktop 98، وAccessibility وBest Practices وSEO = 100؛ CLS = 0. هذا القياس للصفحة الرئيسية فقط، ولا يمثل نتائج المقالات قبل إضافة الفحص المخصص.
- الحالة عند تسجيل هذا السطر: التغييرات على فرع العمل، وتنتظر نتائج CI قبل الدمج والنشر.
