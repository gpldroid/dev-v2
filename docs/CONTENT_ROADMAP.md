# خارطة طريق توسيع المقالات — Larache Web Dev

## الهدف
سد فجوات التغطية الموضوعية دون تضخيم الأرشيف بمقالات متشابهة. لا تتضمن هذه الخطة أي تعديل للتصميم أو القوالب أو المسارات المنشورة.

## شروط اعتماد الموضوع
قبل الكتابة، يسجل لكل اقتراح: التصنيف، مشكلة القارئ، نية البحث، الكلمة المفتاحية، عنوان مؤقت، مخطط H2/H3، أقرب المقالات الحالية والفرق التحريري، المصادر الرسمية المتوقعة، الروابط الداخلية المتاحة، نوع المقال، ومتطلبات الغلاف.

## الدفعة 0 — تثبيت خط الأساس
- تشغيل فحص المحتوى الحالي ومقارنة عناوين المقالات.
- مراجعة متن المقالين المتقاربين حول الروابط الداخلية والتدقيق التقني والأمن وترحيل المواقع.
- اعتماد قائمة موضوعات لا تتداخل مع المحتوى المنشور.

## الدفعة 1 — أمن تطبيقات الويب وJavaScript/Node.js
أفكار أولية تخضع لفحص التداخل:
- خطة اختبار أمنية دفاعية لتطبيق ويب وربط النتائج بالمعالجة.
- إدارة الهوية والصلاحيات والفصل بين Authentication وAuthorization.
- اختبار REST API والتحقق من العقود وحالات HTTP.
- معالجة أخطاء JavaScript غير المتزامنة.
- اختبار وحدات Node.js وقراءة تغطية الاختبارات.

## الدفعة 2 — CSS وأدوات المطورين
- تنظيم CSS في المشاريع الكبيرة وحدود المكونات.
- تشخيص Layout وRendering وإعادة التدفق في المتصفح.
- اختبار الواجهات ومحاكاة الأجهزة والشبكات.
- تشخيص أخطاء JavaScript في الإنتاج وخرائط المصدر.
- قياس أداء الواجهة وربطه بمؤشرات Core Web Vitals.

## الدفعة 3 — GitHub Pages والاستضافة وSSL/TLS
- تشخيص أخطاء base path ومسارات الأصول.
- فحوص ما بعد النشر للمواقع الثابتة.
- تشخيص DNS وTTL وانتشار التغييرات.
- قراءة سلسلة شهادة TLS وتشخيص الثقة والاسم والانتهاء.
- خطة نقل استضافة مع رجوع واختبارات قبول.

## الدفعة 4 — Search Console وAnalytics وWooCommerce
- تحليل انخفاض الظهور مع فصل الفهرسة عن الطلب والمنافسة.
- تصميم أحداث GA4 وقياس مسار العميل.
- مراجعة جودة بيانات التحويلات.
- اختبار دورة الطلب في WooCommerce من السلة إلى تأكيد الدفع.
- معالجة حالات فشل الدفع والشحن والمخزون.

## الدفعة 5 — مراجعة التوازن والتحديث
- إعادة فحص توزيع التصنيفات بعد النشر.
- تحديث المقالات القديمة عندما تكون الفجوة نقصاً في مقال قائم.
- دمج أو إعادة توجيه المقالات المتداخلة بعد تحليل الروابط والقيمة التاريخية.
- مراجعة الصور والمصادر والروابط والبيانات الوصفية.

## حجم الدفعات وبوابة الانتقال
- تبدأ الدفعة التجريبية بثلاثة مقالات.
- بعد اجتياز المراجعة والفحوص يمكن أن تتكون الدفعات اللاحقة من 3–5 مقالات.
- لا تبدأ دفعة جديدة قبل قبول الدفعة السابقة.
- لا يوجد حد أدنى آلي لطول المقال؛ يحدد العمق بحسب السؤال وحاجة القارئ.

## معيار قبول كل مقال
- كتابة أصلية بعد البحث، لا ترجمة حرفية ولا إعادة صياغة سطحية.
- نية بحث واضحة ومختلفة عن المقالات القائمة.
- أمثلة عملية ومعلومات دقيقة ومحدثة.
- Front Matter صالح يتضمن الكاتب والتصنيف والوسوم والرابط الدائم.
- جدول مفيد أو ملاحظة موثقة لعدم ملاءمته.
- ثلاثة روابط داخلية مناسبة متى توفرت، أو جميع المتاح مع ملاحظة الاستثناء.
- مصدران موثوقان على الأقل عند تناول تقنية أو معيار موثق.
- غلاف وفق docs/ARTICLE_IMAGE_GUIDELINES.md.
- تحديث CHANGELOG.md في نفس PR.
- نجاح فاحص المقالات وبناء Hugo وفحوص الموقع والروابط.

## سير GitHub
1. فرع مستقل لكل دفعة.
2. إضافة المقالات ومصادرها وأغلفتها عند الحاجة.
3. تحديث CHANGELOG.md وdocs/WORKLOG.md.
4. تشغيل الفحوص المعتمدة.
5. فتح Pull Request مع ملخص الموضوعات والنتائج والاستثناءات.
6. مراجعة الفروق قبل الدمج؛ لا تدمج دفعة فاشلة أو غير مكتملة.

## حالة الدفعة — أمن تطبيقات الويب (2026-12-19)

اعتمدت الدفعة خمسة موضوعات لا تتكرر مع مقالات WAF وCSP وأمن REST API القائمة:

1. منع ثغرات IDOR والتحقق من التفويض على مستوى الكائن.
2. حماية تطبيقات الويب من CSRF باستخدام Token وSameSite والتحقق من المصدر.
3. الوقاية من SSRF وضبط الوجهات وDNS والتحويلات والخروج الشبكي.
4. تأمين رفع الملفات والتحقق من المحتوى والتخزين والعرض.
5. تأمين الاعتماديات وSBOM وفحوص سلسلة التوريد في CI.

أضيفت المقالات بتاريخ 2026-12-19، مع الالتزام بسبعة عناوين H2 كحد أقصى ومتطلبات الروابط والمصادر والجداول.

## حالة الدفعة — JavaScript وNode.js (2026-12-19)

أُعدت دفعة تنفيذية من خمسة موضوعات بعد مقارنة المقترحات الأولية بالمحتوى المنشور. استُبعد موضوع المصادقة والصلاحيات لتداخل نطاقه مع مقال تأمين REST API، واستُبدل بموضوع Worker Threads. الموضوعات المعتمدة للتنفيذ:

1. معالجة الأخطاء غير المتزامنة في Node.js.
2. تشخيص بطء تطبيقات Node.js واستهلاك الذاكرة.
3. استخدام Streams وBackpressure.
4. الإيقاف الآمن لتطبيقات Node.js.
5. استخدام Worker Threads للمهام الثقيلة.

كل مقال يلتزم بسبعة عناوين H2 كحد أقصى، وبمتطلبات Front Matter والجداول والروابط الداخلية والمراجع الرسمية في دليل المحتوى. حالة النشر والدمج ونتائج CI تسجل في CHANGELOG وWORKLOG بعد تأكيدها؛ لا تعتبر الخطة وحدها إثباتاً لاجتياز الفحوص.


## حالة الدفعة التجريبية — تشخيص المتصفح وDNS وTLS (2026-12-19)

اعتمدت الدفعة ثلاثة موضوعات عملية بعد فحص المقالات الموجودة ومقارنة نية البحث وحدود كل موضوع:

1. **Chrome DevTools Performance:** تحليل Main Thread وFlame Chart وLong Tasks وLayout وRendering. يختلف عن مقال Network Waterfall الذي يركز على الطلبات وزمن الشبكة.
2. **DNS باستخدام dig وnslookup:** تشخيص التفويض والخوادم الموثوقة والمحللات وTTL وDNSSEC. يختلف عن أدلة شرح السجلات وإعداد مناطق DNS لأنها تركز على التحقيق في الأعطال.
3. **سلسلة شهادات TLS باستخدام OpenSSL:** فحص SNI وSAN وسلسلة الثقة والشهادة المقدمة عند الحافة والأصل. يختلف عن أدلة تثبيت الشهادة وتجديدها وإعداد SSL في Cloudflare.

المقالات المعتمدة:
- `content/blog/articles/2026-12-19-chrome-devtools-performance-flame-chart.md`
- `content/blog/articles/2026-12-19-dns-troubleshooting-dig-nslookup.md`
- `content/blog/articles/2026-12-19-tls-certificate-chain-openssl-diagnostics.md`

صُنفت المقالات في أدوات المطورين، والاستضافة والنطاقات والبنية التحتية، وأمن المواقع والتطبيقات على الترتيب. لا تتغير روابط المقالات القائمة. تحديث الجرد وسجل التصنيف وفاحص المصطلحات جزء من الدفعة. تظل نتيجة CI وبناء Hugo شرطاً للقبول النهائي، ولا تسجل نجاحاً قبل ظهور نتائج GitHub Actions.


## دفعة 2026-12-19 — Source Maps وUTM وWooCommerce Webhooks

اعتمدت ثلاثة موضوعات تستهدف فجوات أدوات المطورين والتحليلات والتجارة الإلكترونية، مع نية بحث مختلفة عن المقالات المنشورة:

1. **Source Maps في الإنتاج:** ربط stack traces بالملفات الأصلية، إعداد Vite، استخدام Chrome DevTools، ورفع الخرائط لمنصة المراقبة دون كشفها للعامة. يختلف عن تصحيح JavaScript العام وتحليل Performance وNetwork لأن تركيزه على artifacts الناتجة من build.
2. **حوكمة UTM في GA4:** قاموس تسمية المصادر والوسائط والحملات، بناء الروابط، واختبار بقاء المعلمات والإسناد. يختلف عن خطة الأحداث وتحليل Funnel وقياس التجارة الإلكترونية لأنها تركز على اتساق بيانات اكتساب الجلسات.
3. **موثوقية Webhooks في WooCommerce:** التحقق من HMAC-SHA256، Idempotency، استقبال Queue، ترتيب الأحداث وإعادة المحاولة. يختلف عن اختبار بوابة الدفع وإدارة الاسترداد لأنه يركز على التكامل التقني بين الأنظمة.

الملفات:
- `content/blog/articles/2026-12-19-chrome-devtools-source-maps-production-debugging.md`
- `content/blog/articles/2026-12-19-ga4-utm-campaign-naming-governance.md`
- `content/blog/articles/2026-12-19-woocommerce-webhooks-idempotency-signatures.md`

صُنفت المقالات ضمن أدوات المطورين والتحليلات وقياس الأداء والتجارة الإلكترونية على الترتيب. يلزم اجتياز فحوص جودة المحتوى والتصنيف والروابط وبناء Hugo وAccessibility قبل الدمج والنشر.



## نتيجة دفعة Source Maps وUTM وWooCommerce Webhooks — 2026-12-19

- تم دمج PR #190 إلى `main` بالـ commit `63e4d83f4c4e03f03edc86eeceffc6643ca91e5e`.
- اكتمل النشر على GitHub Pages بنجاح؛ فحوص Hugo والتصنيف والأرشيف والروابط وSEO وJSON-LD وAccessibility وSmoke Tests كلها ناجحة.
- تم تحديث اختبارات ما بعد النشر لتفحص المقالات الثلاثة داخل Sitemap وتطلب صفحاتها مباشرة.
- Lighthouse على النطاق الحي: الهاتف 86، الحاسوب 98؛ الوصول وأفضل الممارسات وSEO = 100 على الجهازين.
- تبقى متابعة Search Console: Google لا يتعرف على المقالات الثلاثة حتى الآن، وما زالت الخريطة القديمة sitemap.php هي المسجلة. على مالك الموقع إرسال sitemap.xml يدوياً؛ لا يدعم الموصل الإرسال أو طلب الفهرسة.


## دفعة 2026-12-19 — hreflang وHTTP Cache وWordPress Images

اعتمدت ثلاثة موضوعات جديدة بعد فحص ملفات المقالات الحالية والتمييز عن أقرب المحتوى المنشور:

1. **hreflang للمواقع متعددة اللغات:** تطبيق إشارات alternate المتبادلة في HTML أو Sitemap، وضبط رموز اللغة والمنطقة وcanonical وx-default. يختلف عن تدقيق SEO التقني وSearch Console لأنه يركز على ربط النسخ اللغوية المتكافئة.
2. **HTTP Cache-Control وETag:** الفصل بين Browser Cache وShared Cache، وتوجيهات التخزين وإعادة التحقق الشرطية و304. يختلف عن مقال Cloudflare Cache Rules الذي يركز على إعداد قواعد CDN؛ هذا المقال يشرح رؤوس HTTP وسلوك البروتوكول.
3. **صور WordPress المتجاوبة:** إعداد add_image_size واستخدام srcset وsizes وWebP/AVIF وAlt Text وأبعاد الصور. يختلف عن تشخيص أداء WordPress العام لأنه يركز على دورة الصور ومخرجات Media Library.

الملفات:
- `content/blog/articles/2026-12-19-hreflang-multilingual-seo-implementation.md`
- `content/blog/articles/2026-12-19-http-cache-control-etag-validation.md`
- `content/blog/articles/2026-12-19-wordpress-responsive-images-webp-media-optimization.md`

التصنيف: SEO وظهور المواقع، الاستضافة والنطاقات والبنية التحتية، إدارة المحتوى والمنصات. يجب اجتياز فحوص المقالات والتصنيف والأرشيف والروابط وHugo وAccessibility وLighthouse قبل الدمج.


## دفعة Core Web Vitals — INP وLCP وCLS (2026-12-19)

أضيفت ثلاثة أدلة متخصصة ضمن أدوات المطورين:

1. **INP واستجابة التفاعلات:** تشخيص Input Delay وProcessing Duration وPresentation Delay، مع القياس الميداني وإعادة الإنتاج في DevTools.
2. **LCP وأولوية صورة Hero:** اكتشاف المورد من HTML واستخدام fetchpriority وpreload وsrcset وsizes، وتجنب lazy loading لصورة LCP.
3. **CLS واستقرار التخطيط:** حجز مساحة الصور والخطوط والإعلانات والمحتوى الديناميكي، وربط التحولات بمصادرها في PerformanceObserver وDevTools.

الملفات: `2026-12-19-inp-interaction-responsiveness-diagnostics.md`، `2026-12-19-lcp-image-priority-responsive-loading.md`، `2026-12-19-cls-layout-shift-debugging.md`. تم فحص تداخلها مع أدلة الأداء وChrome DevTools الموجودة. لا تسجل الدفعة منشورة إلا بعد نجاح النشر وفحوص ما بعد النشر.


## نتيجة دفعة Core Web Vitals — PR #194 (2026-12-20)

أضيفت ثلاثة موضوعات متخصصة ضمن أدوات المطورين، مع فحصها مقابل محتوى الأداء وChrome DevTools السابق:

1. **INP:** تحليل مراحل تأخر الإدخال والمعالجة والعرض، مع التشخيص الميداني والمختبري.
2. **LCP:** تحديد عنصر LCP، جعل صورة Hero قابلة للاكتشاف من HTML، واستخدام fetchpriority وsrcset/sizes بصورة سليمة.
3. **CLS:** حجز المساحة للصور والإعلانات والمحتوى الديناميكي، وتشخيص تحولات التخطيط والخطوط.

الملفات: `2026-12-19-inp-interaction-responsiveness-diagnostics.md`، `2026-12-19-lcp-image-priority-responsive-loading.md`، `2026-12-19-cls-layout-shift-debugging.md`.

دمج PR #194؛ العدد 123 مقالاً. اجتازت فحوص PR Site Quality وHugo وLighthouse. تحقق من نجاح نشر main قبل اعتمادها منشورة على الموقع.


## دفعة 2026-12-20 — DebugView وShipping Zones وWordPress Roles

تم اختيار ثلاثة موضوعات مختلفة النية بعد فحص جرد المحتوى الحالي:

1. **GA4 DebugView والتحقق من الأحداث:** سير عمل لاختبار اسم الحدث ومعلماته وتوقيته وتكراره، ومراجعة وضع التصحيح والموافقة قبل النشر. يختلف عن خطة القياس وBigQuery لأن تركيزه هو QA المباشر لوسوم الموقع.
2. **WooCommerce Shipping Zones:** ترتيب المناطق الجغرافية، طرق Flat Rate وFree Shipping وLocal Pickup، وفئات الشحن واختبار عناوين العملاء. يختلف عن مقال اختبار الدفع والشحن العام لأنه يشرح منطق مطابقة المناطق وحساب السعر.
3. **WordPress Roles and Capabilities:** تصميم أدوار تحريرية محدودة وفحص الصلاحيات من جهة الخادم باستخدام current_user_can. يختلف عن إدارة الإضافات وإعداد الموقع لأنه يركز على تفويض المستخدمين وتقليل الامتياز.

الملفات:
- `2026-12-20-ga4-debugview-event-validation-workflow.md`
- `2026-12-20-woocommerce-shipping-zones-rates-free-shipping.md`
- `2026-12-20-wordpress-roles-capabilities-editorial-access.md`

تحديث العدد والتصنيفات والجرد إلى 126 مشروط بدمج الدفعة واجتياز فحوص الجودة والبناء والنشر.


## نتيجة دفعة GA4 DebugView وWooCommerce Shipping وWordPress Roles — PR #197

- دمج PR #197 إلى `main` بالـ commit `271dd77f3bbfb121463b8d3a4eebe1d2e7a07925`.
- أصبح العدد 126 مقالاً: أضيف QA لأحداث GA4 عبر DebugView، ومناطق الشحن في WooCommerce، وأدوار WordPress وصلاحياتها.
- نجحت فحوص Site Quality وHugo والتصنيف وLighthouse على PR؛ نجح نشر main في run 50558354355، وLighthouse الحي للهاتف 87 والحاسوب 99.
- أضيفت دفعة مستقلة مرشحة من ثلاثة موضوعات: Chrome DevTools Coverage، وGA4 Custom Dimensions/Metrics، وقيود كوبونات WooCommerce. لا تُسجل كمنشورة حتى دمجها.



## نتيجة دفعة Coverage وGA4 Custom Definitions وWooCommerce Coupons — PR #198

- دمج PR #198 إلى `main` بالـ commit `79a31f78f22b53fd6ebb366ff823ad47dad68e6b`.
- أصبح العدد 129 مقالاً: Coverage في Chrome DevTools، Custom Dimensions/Metrics في GA4، وقيود وحدود استخدام كوبونات WooCommerce.
- Site Quality وHugo والتصنيف والأرشيف وSEO/JSON-LD وAccessibility وLighthouse اجتازت فحوص PR.
- أضيفت اختبارات النشر الحي لمقالات PR #197 وPR #198 إلى workflow.

## دفعة 2026-12-20 — XML Sitemap وDNSSEC وWordPress REST API

تم اختيار موضوعات جديدة بعد مراجعة المقالات الحالية لتجنب تكرار SEO التقني العام وشرح DNS وWordPress roles:

1. **XML Sitemap:** بناء الخريطة والتحقق من الروابط وlastmod وSitemap Index وإرسال Search Console. يختلف عن تدقيق SEO لأنه يشرح صيغة الخريطة ودورة صيانتها.
2. **DNSSEC:** سلسلة الثقة بين DNSKEY وDS، وترتيب التفعيل والنقل والتحقق باستخدام dig. يختلف عن DNS troubleshooting العام لأنه يركز على التوقيعات وسجل DS.
3. **WordPress REST API Application Passwords:** مصادقة التكاملات بكلمات مرور مستقلة قابلة للإلغاء وHTTPS وأقل امتياز. يختلف عن مقال الأدوار لأنه يركز على اعتماد API واستخدامه.

الملفات:
- `2026-12-20-google-xml-sitemap-validation-indexing-workflow.md`
- `2026-12-20-dnssec-deployment-ds-record-validation.md`
- `2026-12-20-wordpress-rest-api-application-passwords-integration.md`

بعد الدمج يرتفع العدد من 129 إلى 132؛ الجرد الحالي في فرع المراجعة يعكس هذا العدد المرشح.


## نتيجة دفعة PR #198 — Coverage وGA4 Custom Definitions وWooCommerce Coupons

- دمج PR #198؛ أصبح عدد المقالات 129.
- Site Quality وHugo وtaxonomy/archive وSEO/JSON-LD وAccessibility وGitHub Pages وSmoke Tests وLighthouse: نجاح.
- Lighthouse الحي: الهاتف 89، الحاسوب 99؛ Accessibility وBest Practices وSEO = 100.
- فُحصت المقالات الثلاثة الجديدة عبر Search Console؛ Google لم يتعرف على عناوين URL عند آخر فحص.

## نتيجة دفعة PR #199 — XML Sitemap وDNSSEC وWordPress REST API

- دمج PR #199؛ أصبح عدد المقالات 132.
- Site Quality وHugo وtaxonomy/archive وSEO/JSON-LD وAccessibility وGitHub Pages وSmoke Tests وLighthouse: نجاح.
- Lighthouse الحي: الهاتف 88، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- فُحصت المقالات الثلاثة عبر Search Console؛ Google لم يتعرف على عناوين URL عند آخر فحص.

## دفعة 2026-12-20 — Pagination وCAA وWordPress Multisite

1. **Pagination SEO:** URL فريد لكل صفحة ترقيم، canonical متوافق، روابط قابلة للزحف، وسياسة للفلاتر؛ يختلف عن Sitemap وSEO audit.
2. **CAA DNS Records:** تقييد جهات إصدار شهادات TLS، والتحقق من الوراثة وسلاسل CNAME؛ يختلف عن DNSSEC.
3. **WordPress Multisite:** تخطيط الشبكة واختيار subdomains/subdirectories ومشاركة الموارد وإدارة Network Admin؛ يختلف عن REST API وRoles.

الملفات:
- `2026-12-20-google-seo-pagination-canonical-archive-pages.md`
- `2026-12-20-caa-dns-record-certificate-issuance-controls.md`
- `2026-12-20-wordpress-multisite-network-architecture-setup.md`

بعد الدمج يرتفع العدد من 132 إلى 135، رهناً باجتياز CI والنشر.


## نتيجة دفعة PR #200 — Pagination وCAA وWordPress Multisite

- دمج PR #200؛ أصبح عدد المقالات 135.
- Site Quality وHugo وtaxonomy/archive وSEO/JSON-LD وAccessibility وLighthouse اجتازت فحوص PR.
- فحوص نشر main في run 50560569758 كانت قيد التنفيذ عند تحديث السجل.

## دفعة 2026-12-20 — Local Overrides وGA4 Data Retention وWooCommerce CSV

1. **Chrome DevTools Local Overrides وRequest Blocking:** محاكاة استجابات API وترويسات HTTP وحظر الموارد وتقييدها محلياً؛ يختلف عن Coverage وNetwork Waterfall.
2. **GA4 Data Retention وData Deletion:** تمييز الاحتفاظ التلقائي عن حذف مستخدم أو حذف معلمة، مع إدارة نسخ BigQuery؛ يختلف عن DebugView وCustom Definitions.
3. **WooCommerce Product CSV Import/Export:** تصدير الكتالوج وتحديثه عبر ID/SKU ومطابقة المتغيرات وسجل الاستيراد؛ يختلف عن إدارة المخزون والمنتجات المتغيرة.

الملفات:
- `2026-12-20-chrome-devtools-local-overrides-request-blocking.md`
- `2026-12-20-ga4-data-retention-user-data-deletion.md`
- `2026-12-20-woocommerce-product-csv-import-export-workflow.md`

بعد الدمج يرتفع العدد من 135 إلى 138، رهناً باجتياز CI والنشر.


## نتيجة دفعة PR #200 — Pagination وCAA وWordPress Multisite

- دمج PR #200؛ أصبح عدد المقالات 135.
- Site Quality run 50560569774 وHugo build وGitHub Pages deployment وSmoke Tests وLighthouse run 50560569758: نجاح.
- Lighthouse الحي: الهاتف 91، الحاسوب 99؛ Accessibility وBest Practices وSEO = 100.
- فُحصت المقالات الثلاثة عبر Search Console؛ Google لم يتعرف على عناوين URL عند آخر فحص.

## نتيجة دفعة PR #201 — Local Overrides وGA4 Data Retention وWooCommerce CSV

- دمج PR #201؛ أصبح عدد المقالات 138.
- Site Quality run 50561241313 وHugo build وtaxonomy/archive وSEO/JSON-LD وAccessibility وGitHub Pages deployment وSmoke Tests وLighthouse run 50561241332: نجاح.
- Lighthouse الحي: الهاتف 87، الحاسوب 99؛ Accessibility وBest Practices وSEO = 100.
- فُحصت المقالات الثلاثة عبر Search Console؛ Google لم يتعرف على عناوين URL عند آخر فحص.

## دفعة 2026-12-20 — Memory Snapshots وConsent Mode v2 وWooCommerce Emails

1. **Chrome DevTools Memory:** مقارنة Heap Snapshots وتتبع Detached DOM وAllocation Timeline؛ يختلف عن Coverage وLocal Overrides.
2. **GA4 Consent Mode v2:** ترتيب default/update وإشارات ad_user_data وad_personalization وطرق Basic/Advanced والتحقق؛ يختلف عن DebugView وData Retention.
3. **WooCommerce Order Emails:** ربط إشعارات البريد بحالات الطلب وضبط القوالب وFrom/Reply-to وتشخيص wp_mail وSMTP؛ يختلف عن مصادقة نطاق البريد العامة.

الملفات:
- `2026-12-20-chrome-devtools-heap-snapshots-memory-leaks.md`
- `2026-12-20-ga4-consent-mode-v2-implementation-verification.md`
- `2026-12-20-woocommerce-order-emails-triggers-delivery-troubleshooting.md`

بعد الدمج يرتفع العدد من 138 إلى 141.


## نتيجة دفعة PR #202 — Memory Snapshots وConsent Mode v2 وWooCommerce Emails

- دمج PR #202؛ أصبح عدد المقالات 141.
- Site Quality وHugo وtaxonomy/archive وSEO/JSON-LD وAccessibility وGitHub Pages deployment وSmoke Tests: نجاح.
- Lighthouse على النطاق الحي: الهاتف 86، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- فُحصت المقالات الثلاثة عبر Search Console؛ Google لم يتعرف على عناوين URL عند آخر فحص.

## دفعة 2026-12-20 — Performance Monitor وUser-ID وProduct Reviews

1. **Chrome DevTools Performance Monitor:** مراقبة CPU وJS heap وDOM وListeners وLayout أثناء التفاعل؛ يختلف عن Flame Chart وHeap Snapshots.
2. **GA4 User-ID:** ربط نشاط المستخدم المسجل عبر معرف داخلي ثابت وغير كاشف للهوية، وإرساله كإعداد tag ومسحه عند logout؛ يختلف عن Consent Mode وData Retention.
3. **WooCommerce Product Reviews:** تفعيل Verified Owner والنجوم ومراجعة التعليقات والردود وسياسة spam؛ يختلف عن إدارة الطلبات ورسائل البريد.

الملفات:
- `2026-12-20-chrome-devtools-performance-monitor-runtime-metrics.md`
- `2026-12-20-ga4-user-id-cross-device-measurement-implementation.md`
- `2026-12-20-woocommerce-product-reviews-moderation-verified-owners.md`

بعد الدمج يرتفع العدد من 141 إلى 144.


## نتيجة دفعة PR #203 — Performance Monitor وUser-ID وProduct Reviews

- دمج PR #203؛ أصبح عدد المقالات 144.
- Site Quality وHugo وtaxonomy/archive وSEO/JSON-LD وAccessibility وGitHub Pages deployment وSmoke Tests: نجاح.
- Smoke Tests تحققت من 33 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف 79، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- فُحصت المقالات الثلاثة عبر Search Console؛ Google لم يتعرف على عناوين URL عند آخر فحص.

## دفعة 2026-12-20 — Recorder وAttribution وCustom Post Types

1. **Chrome DevTools Recorder:** تسجيل وإعادة تشغيل رحلات المستخدم، تعديل المحددات وإضافة Assertions وتصدير Puppeteer؛ يختلف عن Playwright وPerformance Monitor.
2. **GA4 Attribution:** مقارنة Data-Driven وLast Click وضبط القنوات وLookback Window؛ يختلف عن UTM وCross-Domain وUser-ID.
3. **WordPress Custom Post Types/Taxonomies:** بناء نموذج محتوى مستقل عبر register_post_type وregister_taxonomy، مع REST API والقوالب والصلاحيات؛ يختلف عن Multisite وRoles.

الملفات:
- `2026-12-20-chrome-devtools-recorder-user-flow-replay.md`
- `2026-12-20-ga4-attribution-models-key-event-credit.md`
- `2026-12-20-wordpress-custom-post-types-taxonomies-development.md`

بعد الدمج يرتفع العدد من 144 إلى 147.


## نتيجة دفعة PR #204 — Recorder وGA4 Attribution وWordPress CPT

- دمج PR #204؛ أصبح عدد المقالات 147.
- Site Quality run 50565917751: نجاح.
- Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse run 50565917628: نجاح.
- Smoke Tests تحققت من 36 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title، بما فيها المقالات الثلاثة الجديدة.
- Lighthouse: الهاتف median 76 (القياسات 73 و77 و76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- فُحص النشر الحي بعد نجاح خطوات GitHub Pages.

## دفعة 2026-12-20 — GA4 Audiences وCrawl Budget وWooCommerce HPOS

1. **GA4 Audiences وPredictive Metrics وAudience Triggers:** بناء جماهير سلوكية وشروط عضوية واستبعاد وتحويل أحداث الانضمام؛ يختلف عن Attribution وUser-ID وConsent Mode.
2. **Google Crawl Budget وServer Log Analysis:** تحليل Crawl Capacity/Demand، التحقق من Googlebot، وتجميع سجلات الخادم وربطها بتقارير Crawl Stats؛ يختلف عن XML Sitemap وPagination SEO.
3. **WooCommerce HPOS Migration:** ترحيل تخزين الطلبات عبر Compatibility Mode وAction Scheduler وWP-CLI، واختبار توافق الإضافات والتراجع؛ يختلف عن إدارة الطلبات وWebhooks.

الملفات:
- `2026-12-20-ga4-audiences-predictive-triggers-activation.md`
- `2026-12-20-google-crawl-budget-server-log-analysis.md`
- `2026-12-20-woocommerce-hpos-migration-compatibility-verification.md`

بعد الدمج يرتفع العدد من 147 إلى 150.


## نتيجة PR #205 — Audiences وCrawl Budget وHPOS

- دمج PR #205 بالـ commit `f15891a35e9cdcf0a349fd227e31a9cdb27f9107`; أصبح العدد 150 مقالاً على main.
- Site Quality run 50566426470: نجاح، وتحقق من 150 مقالاً عبر 8 محاور.
- Hugo build run 50566426379: نجاح، بما يشمل توليد الأغلفة، taxonomy/archive aliases، SEO/JSON-LD، Accessibility ورفع Pages artifact.
- Lighthouse في PR: الهاتف median 76 (64/76/77)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- Cloudflare Workers Builds: نجاح.
- Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse بعد الدمج run 50566671720: نجاح.
- Smoke Tests تحققت من 39 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 76 (76/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.

## دفعة 2026-12-20 — Rendering وHTTP/3 وWP-Cron

1. **Chrome DevTools Rendering panel:** Paint Flashing وLayout Shift Regions وLayer Borders وFrame Rendering Stats ومحاكاة CSS media؛ يختلف عن Performance panel وPerformance Monitor.
2. **HTTP/3 وQUIC:** فهم Alt-Svc وUDP 443 وTLS 1.3، وتفعيل Cloudflare HTTP/3 والتحقق من بروتوكول العميل؛ يختلف عن TLS certificate troubleshooting وHTTP caching.
3. **WordPress WP-Cron:** منع جدولة الأحداث المكررة، وتصميم مهام Idempotent، واستخدام WP-CLI وSystem Cron؛ يختلف عن إعداد WordPress وAction Scheduler داخل WooCommerce.

الملفات:
- `2026-12-20-chrome-devtools-rendering-panel-paint-layout-diagnostics.md`
- `2026-12-20-http3-quic-enable-verify-performance.md`
- `2026-12-20-wordpress-cron-scheduling-reliable-jobs.md`

بعد الدمج يرتفع العدد من 150 إلى 153.


## نتيجة PR #206 — Rendering وHTTP/3 وWP-Cron

- دمج PR #206 بالـ commit `3dbe00d7f092afe2a22500568c76a2541de8e13a`; أصبح العدد 153 مقالاً على main.
- Site Quality run 50567721062: نجاح.
- Hugo build وGitHub Pages deployment وSmoke Tests وLighthouse run 50567721027: نجاح.
- Smoke Tests تحققت من 42 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 76 (77/76/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- فحوص PR: Site Quality وHugo وtaxonomy/archive وSEO/JSON-LD وAccessibility وLighthouse وCloudflare Workers Builds نجحت.
- Lighthouse في PR: الهاتف median 76 (77/76/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.

## دفعة 2026-12-20 — GA4 Channel Groups وSearch Console Regex وCart Fragments

1. **GA4 Custom Channel Groups:** تصميم قواعد تصنيف مصادر الزيارات، وترتيب القنوات، وفهم أثر Primary Channel Group؛ يختلف عن Attribution وUTM.
2. **Search Console Regex Filters:** استخدام RE2 لتجميع Queries وPages وفصل Brand/Non-Brand وتحليل المجلدات؛ يختلف عن Sitemap وCrawl Budget.
3. **WooCommerce Cart Fragments:** تشخيص wc-cart-fragments وget_refreshed_fragments وتحسين Mini Cart وCache؛ يختلف عن HPOS وإدارة الطلبات.

الملفات:
- `2026-12-20-ga4-custom-channel-groups-traffic-classification.md`
- `2026-12-20-search-console-regex-filters-query-page-analysis.md`
- `2026-12-20-woocommerce-cart-fragments-mini-cart-performance.md`

بعد الدمج يرتفع العدد من 153 إلى 156.


## نتيجة PR #207 — GA4 Channels وSearch Console Regex وCart Fragments

- دمج PR #207 بالـ commit `9f35a9defa3ddcda6c895710d027822fbd70d855`; أصبح العدد 156 مقالاً على main.
- Site Quality run 50568426161: نجاح.
- Hugo build run 50568426126: نجاح.
- GitHub Pages deployment وSmoke Tests وLighthouse بعد الدمج run 50568426126: نجاح.
- Smoke Tests تحققت من 45 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 76 (68/76/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- فحوص PR: Site Quality وHugo وtaxonomy/archive وSEO/JSON-LD وAccessibility وLighthouse وCloudflare Workers Builds نجحت.
- Lighthouse في PR: الهاتف median 76 (77/76/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.

## دفعة 2026-12-20 — Application Panel وChild Themes وData API

1. **Chrome DevTools Application panel:** فحص Manifest وService Workers وCookies وLocal Storage وIndexedDB وCache Storage؛ يختلف عن Network وRendering.
2. **WordPress Child Themes:** بناء تخصيصات قابلة للتحديث وفهم functions.php وTemplate Hierarchy وtheme.json؛ يختلف عن Custom Post Types وMultisite.
3. **GA4 Data API:** إدارة PropertyQuota وTokens و429 وrunReport وPagination وBatch Requests؛ يختلف عن BigQuery SQL وChannel Groups.

الملفات:
- `2026-12-20-chrome-devtools-application-panel-storage-service-workers.md`
- `2026-12-20-wordpress-child-themes-template-hierarchy-customization.md`
- `2026-12-20-ga4-data-api-quotas-report-optimization.md`

بعد الدمج يرتفع العدد من 156 إلى 159.


## نتيجة PR #208 — Application Panel وChild Themes وGA4 Data API

- دمج PR #208 بالـ commit `8aaf6d610d0fc978e9fde8409e4eec90d2435e9e`; أصبح العدد 159 مقالاً على main.
- Site Quality run 50569517972: نجاح.
- Hugo build run 50569517945: نجاح، بما يشمل التحقق من اكتشاف 159 مقالاً في أرشيف المدونة.
- Lighthouse في PR: الهاتف median 76 (76/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- Cloudflare Workers Builds: نجاح.
- GitHub Pages deployment وSmoke Tests وLighthouse بعد الدمج run 50569517945: نجاح.
- Smoke Tests تحققت من 48 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 77 (77/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.

## دفعة 2026-12-20 — Reporting Identity وClicks vs Sessions وStock Reservations

1. **GA4 Reporting Identity:** مقارنة Blended وObserved وDevice-Based، وفهم User-ID وDevice ID وModeling وData Thresholds؛ يختلف عن User-ID implementation وحده.
2. **Search Console Clicks vs GA4 Sessions:** مطابقة تعريف المقاييس والفترة الزمنية وTimezone وCanonical وConsent؛ يختلف عن Regex query analysis.
3. **WooCommerce Stock Reservations:** ضبط Hold Stock وBackorders وLow Stock Threshold والإشعارات ومنع Overselling؛ يختلف عن إدارة المنتجات المتغيرة وHPOS.

الملفات:
- `2026-12-20-ga4-reporting-identity-blended-observed-device.md`
- `2026-12-20-search-console-clicks-vs-ga4-sessions-reconciliation.md`
- `2026-12-20-woocommerce-stock-reservations-backorders-management.md`

بعد الدمج يرتفع العدد من 159 إلى 162.


## دفعة 2026-12-20 — Playwright Trace Viewer وGA4 Measurement Protocol

1. **Playwright Trace Viewer:** تسجيل Trace عند أول Retry، وقراءة Actions وTimeline وDOM snapshots وNetwork وConsole، وحفظ Artifacts من CI مع ضوابط الخصوصية. يختلف عن كتابة اختبارات E2E الأساسية وVisual Regression.
2. **GA4 Measurement Protocol:** إرسال أحداث خادمية مرتبطة بجلسة الويب باستخدام client_id وsession_id، والتحقق عبر /debug/mp/collect، وحماية API Secret ومنع التكرار. يختلف عن GA4 Data API وBigQuery وDebugView.

الملفات:
- `2026-12-20-playwright-trace-viewer-flaky-test-debugging.md`
- `2026-12-20-ga4-measurement-protocol-server-side-event-validation.md`

بعد الدمج يرتفع العدد من 162 إلى 164، ويكتمل الحد الأدنى المستهدف (20 مقالاً) في المحاور الثمانية. يظل هذا التحديث تخطيطاً على الفرع حتى اكتمال الفحوص والدمج والنشر.


## 2026-12-20 — Lighthouse CI ودمج موضوع GA4 المتكرر

- أضيف دليل Lighthouse CI وPerformance Budgets ضمن أدوات المطورين، مع شرح collect/assert/upload وقياسات median وحدود الموارد ودمج GitHub Actions.
- لم يُضف مقال GA4 Measurement Protocol الثاني كصفحة مستقلة؛ لأن `main` يحتوي بالفعل دليلاً شاملاً بالموضوع نفسه. احتُفظ بمسار المقال المقترح في PR #210 كـ alias للمقال الأساسي لتفادي تكرار المحتوى وكسر الروابط.
- بعد التحديث يصبح عدد المقالات 165: أدوات المطورين 21، الأمن 24، وبقية المحاور 20 لكل محور.


## الدفعة المعتمدة — الذكاء الاصطناعي والتسويق الرقمي (2026-12-21)

اعتمد توسيع التصنيف التحريري من ثمانية إلى عشرة محاور بإضافة «الذكاء الاصطناعي» و«التسويق الرقمي» كأرشيفين مستقلين. لا تُنقل المقالات التقنية أو التحليلية القديمة تلقائياً؛ تبقى تصنيفاتها وروابطها كما هي.

### الذكاء الاصطناعي — خمسة موضوعات
1. أتمتة المهام وسير العمل مع مراجعة بشرية وحدود تنفيذ.
2. مساعد معرفة يعتمد على الملفات باستخدام RAG والاسترجاع الدلالي.
3. وكلاء AI Agents واختيار الأدوات وضبط الصلاحيات.
4. تقييم جودة مخرجات النماذج والاسترجاع والاختبارات الانحدارية.
5. حوكمة البيانات والخصوصية عند استخدام أدوات الذكاء الاصطناعي.

### التسويق الرقمي — خمسة موضوعات
1. استراتيجية تسويق رقمي لمشروع صغير وميزانية محدودة.
2. التسويق بالبريد الإلكتروني والموافقة والتسليم والقياس.
3. استراتيجية الفيديو القصير وإعادة إنتاج الفكرة للمنصات.
4. تحسين صفحات الهبوط والتحويلات وتجربة النماذج.
5. الاحتفاظ بالعملاء وتجربة ما بعد الشراء والشراء المتكرر.

### حدود التداخل التحريري
- تختلف مقالات AI Agents وRAG عن دليل Model Context Protocol؛ الأولى تشرح منطق الوكيل والاسترجاع، والثاني يشرح بروتوكول ربط الأدوات.
- يختلف مقال استراتيجية التسويق عن تقويم المحتوى الموجود؛ فهو يغطي السوق والعرض والقنوات والميزانية والقياس.
- يختلف تحسين صفحة الهبوط عن تحليل صفحة الهبوط الموجود؛ الأول يركز على الرسالة وتجربة التحويل، والثاني على القياس والتحليل.
- تركز مقالة البريد على بناء قائمة بموافقة وتسليم الرسائل، ولا تعيد شرح إعداد سجلات مصادقة النطاق بالتفصيل.

الحالة: أضيفت المقالات العشرة والمخططات إلى فرع العمل؛ يلزم اجتياز فحوص الجودة والبناء والأرشيف قبل الدمج والنشر.


## الدفعة التجريبية — الذكاء الاصطناعي والتسويق الرقمي (2026-12-21)

بعد إضافة خمسة مقالات تأسيسية لكل محور، نُفذت دفعة تجريبية من ستة موضوعات متقدمة لا تتكرر مع المقالات المنشورة:

**الذكاء الاصطناعي:**
1. حماية وكلاء الذكاء الاصطناعي من Prompt Injection.
2. مراقبة تطبيقات الذكاء الاصطناعي وقياس الجودة والتكلفة.
3. سير عمل آمن لوكلاء البرمجة ومراجعة الكود.

**التسويق الرقمي:**
1. الإعلانات المدفوعة وقياس ROAS.
2. التسويق عبر المؤثرين وصناع المحتوى.
3. أتمتة رحلات العميل التسويقية.

أضيف لكل مقال مخطط SVG تعليمي داخل المتن، وروابط داخلية سياقية، ومراجع رسمية أو تنظيمية، وجدولاً عملياً. القرار التحريري التالي هو مراجعة نتائج البحث والأداء وتحديد الدفعة التالية بعد تدقيق الفجوات، لا نشر موضوعات متشابهة لمجرد بلوغ العدد المستهدف.


## الدفعة الثانية — الذكاء الاصطناعي والتسويق الرقمي (2026-12-21)

اختيرت أربعة موضوعات بعد فحص عناوين المقالات الثمانية المنشورة في كل محور، مع استبعاد التكرار مع الأدلة التأسيسية والدفعة المتقدمة السابقة:

**الذكاء الاصطناعي**
1. **بروتوكول A2A والتشغيل البيني بين الوكلاء:** Agent Cards واكتشاف القدرات ودورة المهمة والبث والمصادقة؛ يختلف عن دليل AI Agents العام الذي يشرح بناء الوكيل وأدواته، وعن MCP الذي يربط النموذج بالأدوات والسياق.
2. **Agentic AI Control Plane:** سجل الوكلاء والهويات والسياسات والموافقات والمراقبة والتقييم؛ يركز على الحوكمة التشغيلية على مستوى المنظومة لا على سير عمل وكيل واحد أو Prompt Injection.

**التسويق الرقمي**
1. **Retail Media وقياس Incrementality:** شبكات إعلانات التجزئة وتعريفات المبيعات وطرق الاختبار السببي؛ يختلف عن دليل Paid Ads الذي يشرح إعداد الحملات ومؤشر ROAS العام.
2. **First-Party Data والخصوصية:** جمع البيانات من القنوات المملوكة وإدارة الأذونات والتفضيلات وتقليل البيانات وتفعيلها؛ يختلف عن التسويق بالبريد الذي يركز على بناء القائمة وتسليم الرسائل.

المراجع التحريرية الأساسية: مواصفة A2A 1.0.0، ومرجع CSA لمعمارية الوكلاء وControl Plane، وإرشادات IAB للقياس الإضافي في Commerce Media، وإرشادات IAB Tech Lab حول بيانات الطرف الأول والموافقة، مع توضيح أن المتطلبات القانونية تختلف بحسب الولاية القضائية.

أضيف لكل مقال مخطط SVG تعليمي وجدولاً عملياً وثلاثة روابط داخلية على الأقل ومصادر رسمية. أضيفت أيضاً أنماط جداول محصورة داخل متن المقالات، وفحص Lighthouse للهاتف لعشر صفحات حديثة (الست السابقة والأربع الجديدة) في CI. لا تتغير قوالب HTML أو JavaScript أو وظائف الموقع بسبب تنسيق الجداول.

الحالة: تنتظر الدفعة اجتياز فحوص الجودة والتصنيف وبناء Hugo وفحوص الأداء وSmoke Tests قبل الدمج والنشر.


## الدفعة الثالثة — الذكاء الاصطناعي والتسويق الرقمي (2026-12-21)

اختيرت ستة موضوعات بعد مطابقة عناوين المحورين ومراجعة النية التحريرية للمقالات المنشورة:

**الذكاء الاصطناعي**
1. **LLM Model Routing وFallback:** اختيار النموذج بحسب نوع المهمة والجودة والتكلفة والكمون والخصوصية؛ لا يعيد شرح مراقبة LLM أو تقييم المخرجات.
2. **Structured Outputs وJSON Schema:** ضبط شكل البيانات والتحقق البنيوي وقواعد العمل والحالات الاستثنائية؛ يختلف عن إطار تقييم الجودة الذي يقيس صحة الإجابة ومعناها.
3. **AI Red Teaming:** اختبار أمني مستمر للنموذج والاسترجاع والأدوات والصلاحيات؛ يكمل مقال Prompt Injection الذي يركز على أساليب الحماية.

**التسويق الرقمي**
1. **Account-Based Marketing (ABM):** اختيار حسابات B2B ولجان الشراء وتنسيق التسويق والمبيعات وقياس خط المبيعات؛ يختلف عن استراتيجية التسويق العامة.
2. **WhatsApp Business Marketing:** تصميم رسائل وموافقات وتفضيلات وقوالب متوافقة مع سياسات Meta؛ يختلف عن التسويق بالبريد وأتمتة الرحلات العامة.
3. **Marketing Mix Modeling (MMM):** تحليل مساهمة القنوات والعوامل الخارجية ومنحنيات الاستجابة وتوزيع الميزانية؛ يختلف عن ROAS على مستوى الحملة وIncrementality في Retail Media.

أضيف لكل مقال مخطط SVG أصلي داخل المتن، وجدول عملي، وثلاثة روابط داخلية، ومصدرين موثوقين على الأقل. بعد الدفعة أصبح عدد المقالات 203، وفي كل محور من المحورين 13 مقالاً؛ تبقى سبعة مقالات لكل محور للوصول إلى الهدف التخطيطي 20.

## تحسين أداء صفحات المقالات — 2026-12-21

أظهر Lighthouse على عينة المقالات العشرة السابقة متوسطاً ثابتاً يقارب 76/100 للهاتف، وLCP يقارب 5.1 ثوانٍ، وCLS صفراً. كان عنصر LCP هو غلاف المقال؛ نحو 69% من زمن LCP جاء من Render Delay، مع تقدير توفير يقارب 450ms من الموارد المانعة للرسم، و57KiB من CSS غير المستخدم في العينة.

الإجراءات المحدودة المضافة في هذه الدفعة:
- خفض أولوية preload لخط Font Awesome Solid وإزالة preload المسبق لخط Brands حتى لا ينافس غلاف المقال على الشبكة؛ تبقى ورقة الأيقونات نفسها وسلوك الأيقونات دون تغيير.
- ضبط `sizes` لصورة غلاف المقال على عرض الحاوية الفعلي (100vw حتى 900px ثم 800px) بدلاً من مقاس بطاقات المقالات؛ مع الإبقاء على eager وfetchpriority=high للغلاف.
- إضافة `content-visibility: auto` لأقسام التوصيات أسفل المقال مع حجم داخلي تقديري لتقليل عمل الرسم خارج الشاشة.
- لم تُحذف قواعد CSS العامة، ولم يتغير JavaScript أو سلوك التنقل أو محتوى الجداول.

الحالة: ينتظر التغيير فحوص الجودة والبناء وقياس Lighthouse الجديد قبل الدمج والنشر.
