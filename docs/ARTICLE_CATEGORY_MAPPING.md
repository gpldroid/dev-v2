# خريطة إسناد المقالات — ثمانية أقسام

**المصدر:** مخرجات مولّد التصنيفات في GitHub Actions، commit `e5bd3a8c0fb176dcc95c6cebc7f075d159422a10`.
**الحالة:** خريطة كاملة للمراجعة قبل الدمج. أُضيفت قواعد إسناد تحريرية صريحة للعناوين الملتبسة. روابط المقالات وcanonical URLs محفوظة.

- المقالات المدرجة: **243**
- الأقسام الرئيسية: **8**
- التصنيفات الفرعية المستخدمة: **29**
- الوسوم النشطة بعد التنظيف: **29 معرفاً فرعياً**؛ لكل مقال وسم فرعي واحد متوافق مع قسمه الرئيسي.
- حُفظت وجهات الوسوم التاريخية في `data/legacy_tag_redirects.json` لإنشاء تحويلات noindex دون إبقائها ضمن بيانات المقالات النشطة.
- وُحّد «بايثون» إلى `Python` في 36 ملفاً، مع إزالة 40 استخداماً مكرراً.

## توزيع المقالات حسب القسم

| القسم | عدد المقالات |
|---|---:|
| البرمجة (`programming`) | 44 |
| تطوير الويب (`web-development`) | 12 |
| أدوات المطورين (`developer-tools`) | 22 |
| الأمن السيبراني (`web-security`) | 24 |
| البنية التحتية (`hosting-infrastructure`) | 31 |
| إدارة المحتوى (`content-management`) | 19 |
| الذكاء الاصطناعي (`artificial-intelligence`) | 14 |
| SEO والتسويق الرقمي (`digital-marketing`) | 77 |

## خريطة كل مقال

| المسار | عنوان المقال | القسم الرئيسي | التصنيف الفرعي |
|---|---|---|---|
| `web-development/2026-12-19-nodejs-async-error-handling.md` | معالجة الأخطاء غير المتزامنة في Node.js | البرمجة | Programming (`programming-languages`) |
| `web-development/2026-12-19-nodejs-streams-backpressure.md` | استخدام Streams في Node.js دون استنزاف الذاكرة | البرمجة | Programming (`programming-languages`) |
| `web-development/2026-12-19-nodejs-worker-threads-cpu-tasks.md` | استخدام Worker Threads للمهام الثقيلة في Node.js | البرمجة | Programming (`programming-languages`) |
| `web-development/php-application-architecture-planning.md` | تخطيط تطبيق PHP قبل تصميم قاعدة البيانات | البرمجة | Programming (`programming-languages`) |
| `python/01-python-installation-first-program.md` | البدء مع Python: التثبيت وكتابة أول برنامج | البرمجة | Python (`python-development`) |
| `python/02-python-variables-data-types.md` | المتغيرات وأنواع البيانات في Python | البرمجة | Python (`python-development`) |
| `python/03-python-operators-conditionals.md` | المعاملات والشروط واتخاذ القرار في Python | البرمجة | Python (`python-development`) |
| `python/04-python-loops.md` | الحلقات التكرارية في Python: for وwhile | البرمجة | Python (`python-development`) |
| `python/05-python-collections.md` | القوائم والقواميس والمجموعات والصفوف الثابتة في Python | البرمجة | Python (`python-development`) |
| `python/06-python-functions-modules.md` | الدوال والوحدات وتنظيم الكود في Python | البرمجة | Python (`python-development`) |
| `python/07-python-files-json-errors.md` | التعامل مع الملفات وJSON والاستثناءات في Python | البرمجة | Python (`python-development`) |
| `python/08-python-oop.md` | البرمجة كائنية التوجه في Python: الأصناف والكائنات | البرمجة | Python (`python-development`) |
| `python/09-python-packages-venv-testing.md` | البيئات الافتراضية والحزم والاختبارات في Python | البرمجة | Python (`python-development`) |
| `python/10-python-project-api-data.md` | مشروع Python تطبيقي: جلب بيانات من API وتحليلها | البرمجة | Python (`python-development`) |
| `python/11-python-decorators.md` | Decorators في Python: بناء الدوال القابلة للتوسعة دون تعديل الكود الأصلي | البرمجة | Python (`python-development`) |
| `python/12-python-iterators-generators.md` | Iterators وGenerators في Python: معالجة البيانات بكفاءة باستخدام yield | البرمجة | Python (`python-development`) |
| `python/13-python-context-managers.md` | Context Managers في Python: إدارة الموارد باستخدام with وcontextlib | البرمجة | Python (`python-development`) |
| `python/14-python-type-hints.md` | Type Hints في Python: الأنواع الثابتة وGenerics والتحقق باستخدام أدوات الفحص | البرمجة | Python (`python-development`) |
| `python/15-python-dataclasses-enums.md` | Dataclasses وEnums في Python: تصميم نماذج بيانات واضحة وموثوقة | البرمجة | Python (`python-development`) |
| `python/16-python-logging.md` | Logging في Python: بناء نظام تسجيل وتتبع للأخطاء في التطبيقات | البرمجة | Python (`python-development`) |
| `python/17-python-asyncio.md` | Asyncio في Python: البرمجة غير المتزامنة باستخدام async وawait | البرمجة | Python (`python-development`) |
| `python/18-python-multithreading.md` | Multithreading في Python: تنفيذ المهام المتزامنة باستخدام Threads | البرمجة | Python (`python-development`) |
| `python/19-python-multiprocessing.md` | Multiprocessing في Python: الاستفادة من المعالجات المتعددة للمهام الثقيلة | البرمجة | Python (`python-development`) |
| `python/20-python-performance-profiling.md` | تحسين أداء Python: قياس زمن التنفيذ واستهلاك الذاكرة واكتشاف الاختناقات | البرمجة | Python (`python-development`) |
| `python/21-python-sqlite.md` | SQLite مع Python: تصميم قواعد البيانات وتنفيذ الاستعلامات والمعاملات | البرمجة | Python (`python-development`) |
| `python/22-python-cli-argparse.md` | بناء أدوات CLI باستخدام Python: إنشاء واجهات سطر أوامر احترافية مع argparse | البرمجة | Python (`python-development`) |
| `python/23-python-packaging-pypi.md` | Python Packaging: بناء الحزم باستخدام pyproject.toml وتجهيزها للنشر على PyPI | البرمجة | Python (`python-development`) |
| `python/24-python-application-security.md` | أمان تطبيقات Python: إدارة الأسرار والتحقق من المدخلات وحماية البيانات | البرمجة | Python (`python-development`) |
| `python/25-python-integrated-project.md` | مشروع Python متكامل: بناء تطبيق لإدارة البيانات باستخدام SQLite وCLI وLogging | البرمجة | Python (`python-development`) |
| `python/26-python-solid-principles.md` | مبادئ SOLID في Python: تصميم كود مرن وقابل للصيانة | البرمجة | Python (`python-development`) |
| `python/27-python-design-patterns.md` | أنماط التصميم في Python: تطبيق Design Patterns في المشاريع الحقيقية | البرمجة | Python (`python-development`) |
| `python/28-python-abstract-classes-protocols.md` | Abstract Classes وProtocols في Python: تصميم واجهات واضحة بين مكونات التطبيق | البرمجة | Python (`python-development`) |
| `python/29-python-properties-descriptors.md` | Properties وDescriptors في Python: التحكم المتقدم في خصائص الكائنات | البرمجة | Python (`python-development`) |
| `python/30-python-metaclasses.md` | Metaclasses في Python: فهم آلية إنشاء الأصناف وتخصيص سلوكها | البرمجة | Python (`python-development`) |
| `python/31-python-pytest.md` | Pytest في Python: بناء اختبارات احترافية وضمان جودة التطبيقات | البرمجة | Python (`python-development`) |
| `python/32-python-mocking.md` | Mocking في Python: اختبار قواعد البيانات والخدمات الخارجية بفعالية | البرمجة | Python (`python-development`) |
| `python/33-python-test-driven-development.md` | Test-Driven Development في Python: تطوير التطبيقات بمنهجية الاختبار أولاً | البرمجة | Python (`python-development`) |
| `python/34-python-memory-management.md` | إدارة الذاكرة في Python: فهم المراجع وGarbage Collection وتحسين استهلاك الذاكرة | البرمجة | Python (`python-development`) |
| `python/35-python-regular-expressions.md` | Regular Expressions في Python: معالجة النصوص واستخراج البيانات بكفاءة | البرمجة | Python (`python-development`) |
| `python/36-python-datetime-timezones.md` | Date وTime في Python: التعامل الاحترافي مع التواريخ والمناطق الزمنية | البرمجة | Python (`python-development`) |
| `python/37-python-http-requests.md` | HTTP وRequests في Python: بناء عملاء للتعامل مع خدمات الويب | البرمجة | Python (`python-development`) |
| `python/38-python-fastapi-rest-api.md` | FastAPI في Python: بناء واجهات REST API احترافية وقابلة للتوسع | البرمجة | Python (`python-development`) |
| `python/39-python-api-authentication-authorization.md` | Authentication وAuthorization في Python: بناء نظام آمن لإدارة الهوية والصلاحيات | البرمجة | Python (`python-development`) |
| `python/40-python-fastapi-integrated-project.md` | مشروع عملي متكامل: بناء REST API باستخدام FastAPI وقاعدة البيانات والاختبارات | البرمجة | Python (`python-development`) |
| `web-development/2026-12-18-mysql-query-optimization-indexes-explain.md` | تحسين استعلامات MySQL باستخدام Indexes وEXPLAIN | تطوير الويب | Backend (`backend-apis-databases`) |
| `web-development/2026-12-18-nodejs-rest-api-design-validation-errors.md` | تصميم REST API باستخدام Node.js وExpress من المسار إلى الاستجابة | تطوير الويب | Backend (`backend-apis-databases`) |
| `web-development/2026-12-19-nodejs-graceful-shutdown.md` | الإيقاف الآمن لتطبيقات Node.js دون فقد الطلبات | تطوير الويب | Backend (`backend-apis-databases`) |
| `web-development/mysql-schema-relational-data-design.md` | تصميم جداول MySQL وعلاقات تحافظ على سلامة البيانات | تطوير الويب | Backend (`backend-apis-databases`) |
| `web-development/2026-12-14-website-forms-accessibility-validation.md` | نماذج المواقع: تحسين سهولة الاستخدام والتحقق من المدخلات | تطوير الويب | Frontend (`frontend-development`) |
| `web-development/2026-12-18-css-architecture-cascade-specificity-variables.md` | تنظيم CSS في المشاريع الكبيرة: Cascade وSpecificity وCSS Variables | تطوير الويب | Frontend (`frontend-development`) |
| `web-development/2026-12-18-css-container-queries-responsive-components.md` | CSS Container Queries: تصميم مكونات تتكيف مع مساحة الحاوية | تطوير الويب | Frontend (`frontend-development`) |
| `web-development/2026-12-21-view-transitions-api-progressive-enhancement.md` | View Transitions API: انتقالات سلسة بين صفحات ومكونات الويب | تطوير الويب | Frontend (`frontend-development`) |
| `web-development/2026-12-21-web-components-shadow-dom-reusable-ui.md` | بناء مكونات واجهة قابلة لإعادة الاستخدام باستخدام Web Components | تطوير الويب | Frontend (`frontend-development`) |
| `web-development/mobile-first-website-review.md` | تحسين تجربة الموقع على الهاتف دون إضعاف نسخة الحاسوب | تطوير الويب | Frontend (`frontend-development`) |
| `web-development/responsive-website-accessibility-checklist.md` | كيف تراجع سهولة استخدام موقعك على الهاتف وإمكانية الوصول؟ | تطوير الويب | Frontend (`frontend-development`) |
| `web-development/shadow-animated.md` | مكتبة حركات الظل والتوهج: 9 تأثيرات CSS وJavaScript وJavaFX | تطوير الويب | Frontend (`frontend-development`) |
| `web-development/2026-12-14-website-launch-testing.md` | اختبار الموقع قبل الإطلاق: قائمة تحقق للمطور وصاحب المشروع | أدوات المطورين | Testing (`automated-testing`) |
| `web-development/2026-12-18-nodejs-rest-api-testing-node-test-supertest.md` | اختبار REST API في Node.js: بناء اختبارات موثوقة للمسارات والاستجابات | أدوات المطورين | Testing (`automated-testing`) |
| `web-development/2026-12-20-chrome-devtools-local-overrides-request-blocking.md` | اختبار الواجهات وواجهات API باستخدام Chrome DevTools Local Overrides | أدوات المطورين | Testing (`automated-testing`) |
| `web-development/2026-12-20-playwright-trace-viewer-flaky-test-debugging.md` | تشخيص اختبارات Playwright المتقطعة باستخدام Trace Viewer | أدوات المطورين | Testing (`automated-testing`) |
| `web-development/axe-core-playwright-accessibility-testing.md` | اختبار إمكانية الوصول آلياً باستخدام axe-core وPlaywright | أدوات المطورين | Testing (`automated-testing`) |
| `web-development/playwright-end-to-end-testing-stable-tests.md` | اختبارات End-to-End باستخدام Playwright: بناء سيناريوهات مستقرة | أدوات المطورين | Testing (`automated-testing`) |
| `web-development/playwright-visual-regression-testing.md` | اختبار التغييرات البصرية باستخدام Playwright Visual Comparisons | أدوات المطورين | Testing (`automated-testing`) |
| `web-development/2026-12-14-chrome-devtools-network-waterfall-debugging.md` | تحليل Network Waterfall في Chrome DevTools لتشخيص بطء الموقع | أدوات المطورين | DevTools (`chrome-devtools`) |
| `web-development/2026-12-14-developer-tools-browser-workflow.md` | أدوات المطورين في المتصفح: سير عمل أسرع لفحص الأكواد والبيانات | أدوات المطورين | DevTools (`chrome-devtools`) |
| `web-development/2026-12-18-javascript-debugging-chrome-devtools-console-breakpoints.md` | تشخيص أخطاء JavaScript باستخدام Console وBreakpoints في Chrome DevTools | أدوات المطورين | DevTools (`chrome-devtools`) |
| `web-development/2026-12-19-chrome-devtools-performance-flame-chart.md` | تشخيص بطء JavaScript والرسم باستخدام Chrome DevTools Performance | أدوات المطورين | DevTools (`chrome-devtools`) |
| `web-development/2026-12-19-chrome-devtools-source-maps-production-debugging.md` | تصحيح أخطاء JavaScript في الإنتاج باستخدام Source Maps | أدوات المطورين | DevTools (`chrome-devtools`) |
| `web-development/2026-12-19-nodejs-performance-event-loop-memory.md` | تشخيص بطء تطبيقات Node.js واستهلاك الذاكرة | أدوات المطورين | DevTools (`chrome-devtools`) |
| `web-development/2026-12-20-chrome-devtools-application-panel-storage-service-workers.md` | استخدام Chrome DevTools Application لفحص Storage وService Workers | أدوات المطورين | DevTools (`chrome-devtools`) |
| `web-development/2026-12-20-chrome-devtools-coverage-unused-code-audit.md` | تحليل JavaScript وCSS غير المستخدم باستخدام Chrome DevTools Coverage | أدوات المطورين | DevTools (`chrome-devtools`) |
| `web-development/2026-12-20-chrome-devtools-heap-snapshots-memory-leaks.md` | تشخيص تسرب الذاكرة في JavaScript باستخدام Chrome DevTools Heap Snapshots | أدوات المطورين | DevTools (`chrome-devtools`) |
| `web-development/2026-12-20-chrome-devtools-performance-monitor-runtime-metrics.md` | مراقبة CPU وDOM وJavaScript في Chrome DevTools Performance Monitor | أدوات المطورين | DevTools (`chrome-devtools`) |
| `web-development/2026-12-20-chrome-devtools-recorder-user-flow-replay.md` | تسجيل وإعادة تشغيل رحلات المستخدم باستخدام Chrome DevTools Recorder | أدوات المطورين | DevTools (`chrome-devtools`) |
| `web-development/2026-12-20-chrome-devtools-rendering-panel-paint-layout-diagnostics.md` | تشخيص Repaints وLayers وRendering باستخدام Chrome DevTools | أدوات المطورين | DevTools (`chrome-devtools`) |
| `web-development/2026-12-21-nodejs-heap-profiling-production-memory.md` | تحليل استهلاك الذاكرة في Node.js باستخدام Heap Profiles | أدوات المطورين | DevTools (`chrome-devtools`) |
| `web-development/2026-12-14-github-actions-hugo-quality-gates.md` | بناء بوابة جودة لموقع Hugo باستخدام GitHub Actions | أدوات المطورين | CI/CD (`ci-cd-quality`) |
| `web-development/2026-12-20-chrome-lighthouse-ci-performance-budgets-github-actions.md` | أتمتة Lighthouse CI ووضع Performance Budgets في GitHub Actions | أدوات المطورين | CI/CD (`ci-cd-quality`) |
| `web-development/2026-12-14-cloudflare-worker-security-headers-github-pages.md` | إضافة ترويسات الأمان إلى GitHub Pages عبر Cloudflare Worker | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/2026-12-14-website-security-basics.md` | أساسيات حماية موقع الشركة: إجراءات لا ينبغي تأجيلها | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/2026-12-18-cloudflare-waf-rate-limiting-practical.md` | إعداد Cloudflare WAF وRate Limiting لحماية المواقع | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/2026-12-18-content-security-policy-csp-report-only-nonce.md` | تطبيق Content Security Policy في الموقع باستخدام Report-Only وNonces | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/2026-12-18-php-pdo-prepared-statements-transactions.md` | التعامل الآمن مع قواعد البيانات في PHP باستخدام PDO | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/2026-12-18-rest-api-security-auth-cors-rate-limiting.md` | تأمين REST API: المصادقة والصلاحيات وCORS وحدود الطلبات | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/2026-12-19-csrf-protection-web-applications.md` | حماية تطبيقات الويب من CSRF | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/2026-12-19-dependency-supply-chain-security.md` | تأمين اعتماديات المشروع البرمجية | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/2026-12-19-preventing-id-or-id-authorization-flaws.md` | منع ثغرات IDOR في التطبيقات | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/2026-12-19-secure-file-upload-validation-storage.md` | تأمين رفع الملفات في تطبيقات الويب | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/2026-12-19-ssrf-prevention-server-side-requests.md` | الوقاية من هجمات SSRF | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/2026-12-21-browser-extension-security-review.md` | مراجعة أمان إضافات المتصفح قبل تثبيتها أو تطويرها | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/github-pages-cloudflare-security-headers.md` | إضافة ترويسات الأمان إلى موقع GitHub Pages عبر Cloudflare Worker | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/secure-php-forms-input-validation.md` | حماية نماذج PHP من SQL Injection وCSRF | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/website-secrets-api-key-rotation.md` | إدارة أسرار الموقع وتدوير مفاتيح API دون تعطيل الخدمة | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/website-security-baseline.md` | تأمين موقع ويب بخطوات دفاعية قابلة للتحقق | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/website-security-update-backup-routine.md` | روتين أمان وصيانة للمواقع: التحديثات والنسخ الاحتياطي ومراجعة الصلاحيات | الأمن السيبراني | App Security (`application-api-security`) |
| `web-development/2026-12-18-php-sessions-authentication-authorization.md` | إدارة جلسات PHP والمصادقة والصلاحيات بطريقة آمنة | الأمن السيبراني | Authentication (`identity-authentication`) |
| `web-development/2026-12-18-wordpress-login-roles-hardening.md` | تأمين WordPress: حماية تسجيل الدخول والصلاحيات وتقليل سطح الهجوم | الأمن السيبراني | Authentication (`identity-authentication`) |
| `web-development/2026-12-20-wordpress-rest-api-application-passwords-integration.md` | ربط WordPress REST API باستخدام Application Passwords بأمان | الأمن السيبراني | Authentication (`identity-authentication`) |
| `web-development/2026-12-21-github-actions-oidc-keyless-deployments.md` | GitHub Actions OIDC: نشر آمن دون مفاتيح وصول طويلة الأجل | الأمن السيبراني | Authentication (`identity-authentication`) |
| `web-development/2026-12-21-passkeys-webauthn-website-authentication.md` | Passkeys وWebAuthn: بناء تسجيل دخول حديث دون كلمات مرور | الأمن السيبراني | Authentication (`identity-authentication`) |
| `web-development/2026-12-21-dmarc-bimi-email-domain-authentication.md` | تأمين هوية البريد الإلكتروني باستخدام SPF وDKIM وDMARC وBIMI | الأمن السيبراني | Privacy (`privacy-email-security`) |
| `web-development/hostinger-email-domain-authentication.md` | إعداد مصادقة البريد للنطاق مع Hostinger Mail: SPF وDKIM وDMARC | الأمن السيبراني | Privacy (`privacy-email-security`) |
| `web-development/cloudflare-cache-rules-practical.md` | ضبط Cloudflare Cache للمحتوى الثابت والديناميكي | البنية التحتية | Cloudflare (`cloudflare-cdn`) |
| `web-development/cloudflare-ssl-mode-origin-security.md` | اختيار إعدادات SSL في Cloudflare وفهم وضع الاتصال | البنية التحتية | Cloudflare (`cloudflare-cdn`) |
| `web-development/2026-12-19-dns-troubleshooting-dig-nslookup.md` | تشخيص مشكلات DNS باستخدام dig وnslookup خطوة بخطوة | البنية التحتية | DNS (`dns-domains`) |
| `web-development/2026-12-20-dnssec-deployment-ds-record-validation.md` | تفعيل DNSSEC والتحقق من DS Record دون تعطيل النطاق | البنية التحتية | DNS (`dns-domains`) |
| `web-development/blogger-custom-domain-dns-setup.md` | ربط نطاق خاص بمدونة Blogger والتحقق من DNS | البنية التحتية | DNS (`dns-domains`) |
| `web-development/cloudflare-dns-zone-setup.md` | إعداد DNS في Cloudflare دون تعطيل خدمات النطاق | البنية التحتية | DNS (`dns-domains`) |
| `web-development/dns-management-multiple-services.md` | إدارة منطقة DNS عند استخدام أكثر من خدمة | البنية التحتية | DNS (`dns-domains`) |
| `web-development/dns-records-explained-for-site-owners.md` | فهم سجلات DNS قبل تعديل النطاق | البنية التحتية | DNS (`dns-domains`) |
| `web-development/2026-12-14-web-hosting-selection.md` | كيف تختار استضافة موقعك؟ معايير الأداء والأمان والتكلفة | البنية التحتية | Hosting (`hosting-deployment`) |
| `web-development/2026-12-14-website-uptime-monitoring-incident-runbook.md` | مراقبة توفر الموقع: إعداد التنبيهات وخطة التعامل مع الانقطاع | البنية التحتية | Hosting (`hosting-deployment`) |
| `web-development/choose-web-hosting-plan.md` | اختيار استضافة ويب بناءً على احتياجات الموقع الفعلية | البنية التحتية | Hosting (`hosting-deployment`) |
| `web-development/github-pages-custom-domain-dns.md` | ربط نطاق مخصص بموقع GitHub Pages | البنية التحتية | Hosting (`hosting-deployment`) |
| `web-development/github-pages-missing-assets-paths.md` | حل مشكلة ظهور GitHub Pages دون CSS أو JavaScript | البنية التحتية | Hosting (`hosting-deployment`) |
| `web-development/github-pages-static-site-deployment.md` | نشر موقع HTML ثابت على GitHub Pages خطوة بخطوة | البنية التحتية | Hosting (`hosting-deployment`) |
| `web-development/pre-migration-hosting-checklist.md` | قائمة تجهيز موقع قبل تغيير مزود الاستضافة | البنية التحتية | Hosting (`hosting-deployment`) |
| `web-development/shared-hosting-vps-managed-hosting.md` | مقارنة استضافة مشتركة وVPS وخدمات الاستضافة المُدارة | البنية التحتية | Hosting (`hosting-deployment`) |
| `web-development/website-backup-and-restore-plan.md` | تصميم سياسة نسخ احتياطي يمكن استعادتها فعلاً | البنية التحتية | Hosting (`hosting-deployment`) |
| `web-development/website-hosting-migration-checklist.md` | نقل موقع إلى استضافة جديدة مع تقليل الانقطاع | البنية التحتية | Hosting (`hosting-deployment`) |
| `web-development/website-maintenance-schedule.md` | جدولة صيانة الموقع دون تعطيل الزوار | البنية التحتية | Hosting (`hosting-deployment`) |
| `web-development/2026-12-19-tls-certificate-chain-openssl-diagnostics.md` | تشخيص سلسلة شهادات TLS باستخدام OpenSSL | البنية التحتية | HTTPS (`https-tls`) |
| `web-development/2026-12-20-caa-dns-record-certificate-issuance-controls.md` | إعداد سجلات CAA لتقييد جهات إصدار شهادات TLS | البنية التحتية | HTTPS (`https-tls`) |
| `web-development/https-certificate-installation-checklist.md` | تركيب شهادة HTTPS والتحقق من سلسلة الثقة | البنية التحتية | HTTPS (`https-tls`) |
| `web-development/mixed-content-https-cleanup.md` | معالجة تحذير المحتوى المختلط بعد تفعيل HTTPS | البنية التحتية | HTTPS (`https-tls`) |
| `web-development/tls-certificate-renewal-monitoring.md` | فهم تجديد شهادات TLS ومراقبة تاريخ الانتهاء | البنية التحتية | HTTPS (`https-tls`) |
| `web-development/2026-12-14-blogger-speed-optimization.md` | تسريع مدونة Blogger: تحسين الصور والقالب والموارد الخارجية | البنية التحتية | Performance (`web-performance-reliability`) |
| `web-development/2026-12-14-website-performance-checklist.md` | تحسين سرعة الموقع: قائمة عملية قبل وبعد النشر | البنية التحتية | Performance (`web-performance-reliability`) |
| `web-development/2026-12-19-cls-layout-shift-debugging.md` | تشخيص تحولات التخطيط CLS ومنع قفز عناصر الصفحة | البنية التحتية | Performance (`web-performance-reliability`) |
| `web-development/2026-12-19-http-cache-control-etag-validation.md` | ضبط HTTP Cache-Control وETag لتسريع الموقع دون عرض محتوى قديم | البنية التحتية | Performance (`web-performance-reliability`) |
| `web-development/2026-12-19-inp-interaction-responsiveness-diagnostics.md` | تشخيص بطء التفاعل في المواقع وتحسين INP | البنية التحتية | Performance (`web-performance-reliability`) |
| `web-development/2026-12-19-lcp-image-priority-responsive-loading.md` | تحسين LCP لصورة الصفحة الرئيسية وأولوية تحميل الصور | البنية التحتية | Performance (`web-performance-reliability`) |
| `web-development/2026-12-20-http3-quic-enable-verify-performance.md` | تفعيل HTTP/3 وQUIC والتحقق من بروتوكول الاتصال بالموقع | البنية التحتية | Performance (`web-performance-reliability`) |
| `web-development/2026-12-14-blogger-template-backup-safe-update.md` | تحديث قالب Blogger بأمان: النسخ الاحتياطي واختبار التغييرات | إدارة المحتوى | Blogger (`blogger`) |
| `web-development/blogger-editorial-blog-setup.md` | إنشاء مدونة Blogger بهوية تحريرية واضحة | إدارة المحتوى | Blogger (`blogger`) |
| `web-development/2026-12-14-static-site-or-cms.md` | موقع ثابت أم نظام إدارة محتوى؟ كيف تختار التقنية المناسبة لمشروعك | إدارة المحتوى | Content (`content-architecture`) |
| `web-development/choose-content-management-system.md` | اختيار نظام إدارة محتوى يناسب فريقك وميزانيتك | إدارة المحتوى | Content (`content-architecture`) |
| `web-development/content-taxonomy-editorial-structure.md` | بناء تصنيفات ومجموعات محتوى تمنع الفوضى | إدارة المحتوى | Content (`content-architecture`) |
| `web-development/editorial-content-update-workflow.md` | سير عمل لتحديث المقالات القديمة دون إرباك الأرشيف | إدارة المحتوى | Content (`content-architecture`) |
| `web-development/website-content-migration-without-url-loss.md` | ترحيل محتوى موقع مع الحفاظ على الروابط والبيانات | إدارة المحتوى | Content (`content-architecture`) |
| `web-development/website-information-architecture.md` | اختيار بنية صفحات الموقع بما يخدم الزائر ومحركات البحث | إدارة المحتوى | Content (`content-architecture`) |
| `web-development/2026-12-14-wordpress-staging-release-rollback.md` | تحديث WordPress عبر بيئة Staging: الاختبار والنشر والتراجع | إدارة المحتوى | WordPress (`wordpress`) |
| `web-development/2026-12-19-wordpress-responsive-images-webp-media-optimization.md` | تحسين صور WordPress باستخدام WebP وsrcset وأحجام responsive | إدارة المحتوى | WordPress (`wordpress`) |
| `web-development/2026-12-20-wordpress-child-themes-template-hierarchy-customization.md` | إنشاء WordPress Child Theme وتخصيص Template Hierarchy بأمان | إدارة المحتوى | WordPress (`wordpress`) |
| `web-development/2026-12-20-wordpress-cron-scheduling-reliable-jobs.md` | إدارة WP-Cron وجدولة المهام في WordPress باستخدام System Cron | إدارة المحتوى | WordPress (`wordpress`) |
| `web-development/2026-12-20-wordpress-custom-post-types-taxonomies-development.md` | بناء Custom Post Types وTaxonomies مخصصة في WordPress | إدارة المحتوى | WordPress (`wordpress`) |
| `web-development/2026-12-20-wordpress-multisite-network-architecture-setup.md` | تصميم شبكة WordPress Multisite وإعداد المواقع الفرعية | إدارة المحتوى | WordPress (`wordpress`) |
| `web-development/2026-12-20-wordpress-roles-capabilities-editorial-access.md` | إدارة أدوار WordPress وصلاحيات المستخدمين وفق مبدأ أقل امتياز | إدارة المحتوى | WordPress (`wordpress`) |
| `web-development/2026-12-21-wordpress-interactivity-api-block-themes.md` | WordPress Interactivity API: بناء تفاعلات حديثة لكتل Gutenberg | إدارة المحتوى | WordPress (`wordpress`) |
| `web-development/wordpress-performance-diagnostics.md` | تشخيص بطء WordPress من القياس إلى السبب | إدارة المحتوى | WordPress (`wordpress`) |
| `web-development/wordpress-plugin-management.md` | إدارة إضافات WordPress بأقل تعارض ومخاطر | إدارة المحتوى | WordPress (`wordpress`) |
| `web-development/wordpress-site-setup-structure.md` | إعداد موقع WordPress بهيكل يسهل إدارته لاحقاً | إدارة المحتوى | WordPress (`wordpress`) |
| `artificial-intelligence/2026-12-21-ai-a2a-agent-interoperability-guide.md` | بروتوكول A2A: كيف تتواصل وكلاء الذكاء الاصطناعي وتتعاون بأمان؟ | الذكاء الاصطناعي | AI Agents (`ai-agents`) |
| `artificial-intelligence/2026-12-21-ai-agent-control-plane-governance.md` | البنية التشغيلية لوكلاء الذكاء الاصطناعي: بناء Control Plane للحوكمة والمراقبة | الذكاء الاصطناعي | AI Agents (`ai-agents`) |
| `artificial-intelligence/2026-12-21-ai-agents-practical-guide.md` | وكلاء الذكاء الاصطناعي AI Agents: متى تستخدمهم وكيف تضبط صلاحياتهم؟ | الذكاء الاصطناعي | AI Agents (`ai-agents`) |
| `artificial-intelligence/2026-12-21-ai-coding-agents-safe-workflow.md` | وكلاء البرمجة بالذكاء الاصطناعي: سير عمل آمن لمراجعة الكود ودمجه | الذكاء الاصطناعي | AI Agents (`ai-agents`) |
| `artificial-intelligence/2026-12-21-ai-observability-monitoring.md` | مراقبة تطبيقات الذكاء الاصطناعي: تتبع الطلبات وجودة الإجابات والتكلفة | الذكاء الاصطناعي | AI Evaluation (`ai-evaluation-observability`) |
| `artificial-intelligence/2026-12-21-ai-output-evaluation-framework.md` | كيف تختبر جودة إجابات الذكاء الاصطناعي قبل الاعتماد عليها؟ | الذكاء الاصطناعي | AI Evaluation (`ai-evaluation-observability`) |
| `artificial-intelligence/2026-12-21-ai-data-privacy-governance.md` | حماية البيانات والخصوصية عند استخدام أدوات الذكاء الاصطناعي | الذكاء الاصطناعي | AI Security (`ai-security-governance`) |
| `artificial-intelligence/2026-12-21-ai-prompt-injection-defense.md` | حماية وكلاء الذكاء الاصطناعي من Prompt Injection: ضوابط عملية للتطبيقات | الذكاء الاصطناعي | AI Security (`ai-security-governance`) |
| `artificial-intelligence/2026-12-21-ai-red-teaming-continuous-security-testing.md` | اختبار الاختراق للذكاء الاصطناعي: بناء برنامج AI Red Teaming مستمر | الذكاء الاصطناعي | AI Security (`ai-security-governance`) |
| `artificial-intelligence/2026-12-21-ai-workflow-automation.md` | أتمتة المهام بالذكاء الاصطناعي: بناء سير عمل عملي وآمن | الذكاء الاصطناعي | AI Automation (`ai-workflow-automation`) |
| `artificial-intelligence/2026-12-21-llm-model-routing-fallback-architecture.md` | توجيه طلبات النماذج اللغوية: بناء Model Router يوازن الجودة والتكلفة | الذكاء الاصطناعي | LLMs (`llm-prompt-engineering`) |
| `artificial-intelligence/2026-12-21-llm-structured-outputs-json-schema.md` | Structured Outputs في تطبيقات الذكاء الاصطناعي: ضبط المخرجات باستخدام JSON Schema | الذكاء الاصطناعي | LLMs (`llm-prompt-engineering`) |
| `web-development/2026-12-21-model-context-protocol-developer-workflows.md` | Model Context Protocol (MCP): ربط أدوات المطورين بالمساعدات الذكية بأمان | الذكاء الاصطناعي | LLMs (`llm-prompt-engineering`) |
| `artificial-intelligence/2026-12-21-rag-private-knowledge-assistant.md` | كيف تبني مساعد معرفة يعتمد على ملفاتك باستخدام RAG؟ | الذكاء الاصطناعي | RAG (`rag-knowledge-assistants`) |
| `digital-marketing/2026-12-19-ga4-utm-campaign-naming-governance.md` | تنظيم UTM وقياس الحملات التسويقية في GA4 | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/2026-12-20-ga4-attribution-models-key-event-credit.md` | فهم نماذج Attribution في GA4 وتوزيع رصيد Key Events | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/2026-12-20-ga4-audiences-predictive-triggers-activation.md` | إنشاء Audiences في GA4 واستخدام Predictive Metrics وAudience Triggers | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/2026-12-20-ga4-consent-mode-v2-implementation-verification.md` | تطبيق Consent Mode v2 في GA4 والتحقق من إشارات الموافقة | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/2026-12-20-ga4-custom-channel-groups-traffic-classification.md` | إنشاء Custom Channel Groups في GA4 لتصنيف مصادر الزيارات | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/2026-12-20-ga4-custom-dimensions-metrics-scope-setup.md` | إعداد الأبعاد والمقاييس المخصصة في GA4 واختيار Scope الصحيح | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/2026-12-20-ga4-data-api-quotas-report-optimization.md` | إدارة GA4 Data API Quotas وتحسين تقارير runReport | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/2026-12-20-ga4-data-retention-user-data-deletion.md` | إدارة مدة الاحتفاظ بالبيانات وطلبات الحذف في GA4 | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/2026-12-20-ga4-debugview-event-validation-workflow.md` | التحقق من أحداث GA4 باستخدام DebugView قبل إطلاق التتبع | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/2026-12-20-ga4-measurement-protocol-server-side-event-validation.md` | تنفيذ GA4 Measurement Protocol لإرسال الأحداث من الخادم | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/2026-12-20-ga4-reporting-identity-blended-observed-device.md` | اختيار Reporting Identity في GA4: Blended وObserved وDevice-Based | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/2026-12-20-ga4-user-id-cross-device-measurement-implementation.md` | تطبيق GA4 User-ID لربط رحلة المستخدم بين الأجهزة | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/2026-12-21-marketing-mix-modeling-budget-allocation.md` | Marketing Mix Modeling: قياس أثر القنوات وتوزيع ميزانية التسويق بذكاء | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/2026-12-21-retail-media-incrementality-measurement.md` | Retail Media Networks في 2026: قياس المبيعات والأثر الإضافي للحملات | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/ga4-bigquery-export-sql-event-analysis.md` | تصدير GA4 إلى BigQuery وتحليل الأحداث باستخدام SQL | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/ga4-cross-domain-measurement-referral-attribution.md` | قياس رحلة الزائر بين نطاقات متعددة في GA4 دون تشويه مصدر الزيارة | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/ga4-ecommerce-events-purchase-refund-tracking.md` | قياس التجارة الإلكترونية في GA4: أحداث المنتجات والشراء والاسترداد | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/ga4-funnel-exploration-conversion-dropoff.md` | تحليل مسار التحويل في GA4 باستخدام Funnel Exploration | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/ga4-internal-traffic-filter-safe-rollout.md` | استبعاد الزيارات الداخلية في GA4 دون إفساد بيانات التحليل | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/ga4-measurement-plan-events.md` | إعداد GA4 لقياس أحداث مفيدة بدل جمع زيارات فقط | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/landing-page-analytics-analysis.md` | تحليل صفحات الهبوط من مصدر الزيارة إلى الإجراء | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/looker-studio-ga4-dashboard-guide.md` | إنشاء لوحة GA4 في Looker Studio لمتابعة مؤشرات الموقع | SEO والتسويق الرقمي | Analytics (`analytics-measurement`) |
| `digital-marketing/2026-12-14-content-calendar-for-small-business.md` | خطة محتوى لموقع شركة صغيرة: من أسئلة العملاء إلى جدول نشر | SEO والتسويق الرقمي | Content Strategy (`content-internal-linking`) |
| `digital-marketing/2026-12-14-content-refresh-prioritization-audit.md` | تحديث المحتوى القديم: كيف تحدد الصفحات التي تستحق المراجعة؟ | SEO والتسويق الرقمي | Content Strategy (`content-internal-linking`) |
| `digital-marketing/2026-12-21-ai-search-content-readiness.md` | تهيئة المحتوى للبحث المدعوم بالذكاء الاصطناعي دون مطاردة الحيل | SEO والتسويق الرقمي | Content Strategy (`content-internal-linking`) |
| `digital-marketing/2026-12-21-landing-page-conversion-optimization.md` | تحسين صفحات الهبوط لزيادة التحويلات: من الزيارة إلى طلب الخدمة | SEO والتسويق الرقمي | Content Strategy (`content-internal-linking`) |
| `digital-marketing/2026-12-21-multimodal-search-content-optimization.md` | البحث متعدد الوسائط: كيف تهيئ محتوى الصور والنص والفيديو للاكتشاف | SEO والتسويق الرقمي | Content Strategy (`content-internal-linking`) |
| `digital-marketing/2026-12-21-short-form-video-content-strategy.md` | استراتيجية الفيديو القصير: تحويل فكرة واحدة إلى محتوى متعدد المنصات | SEO والتسويق الرقمي | Content Strategy (`content-internal-linking`) |
| `digital-marketing/2026-12-14-ecommerce-store-readiness.md` | قبل إنشاء متجر إلكتروني: المتطلبات التقنية والتشغيلية الأساسية | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/2026-12-19-woocommerce-webhooks-idempotency-signatures.md` | تأمين Webhooks في WooCommerce ومنع معالجة الطلب مرتين | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/2026-12-20-woocommerce-cart-fragments-mini-cart-performance.md` | تحسين WooCommerce Cart Fragments وأداء Mini Cart | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/2026-12-20-woocommerce-coupon-restrictions-usage-limits.md` | إعداد كوبونات WooCommerce وشروط الخصم وحدود الاستخدام | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/2026-12-20-woocommerce-hpos-migration-compatibility-verification.md` | ترحيل WooCommerce إلى HPOS والتحقق من توافق الإضافات والطلبات | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/2026-12-20-woocommerce-order-emails-triggers-delivery-troubleshooting.md` | إعداد رسائل WooCommerce للطلبات وتشخيص فشل التسليم | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/2026-12-20-woocommerce-product-csv-import-export-workflow.md` | استيراد وتصدير منتجات WooCommerce باستخدام CSV بأمان | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/2026-12-20-woocommerce-product-reviews-moderation-verified-owners.md` | إدارة تقييمات WooCommerce ومراجعات المنتجات والتحقق من المشتري | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/2026-12-20-woocommerce-shipping-zones-rates-free-shipping.md` | إعداد مناطق الشحن في WooCommerce وحساب الأسعار المجانية والثابتة | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/2026-12-20-woocommerce-stock-reservations-backorders-management.md` | إدارة مخزون WooCommerce وHold Stock وBackorders دون Overselling | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/2026-12-21-woocommerce-checkout-blocks-customization.md` | تخصيص WooCommerce Checkout Blocks وتحسين تجربة إتمام الطلب | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/checkout-optimization-checklist.md` | تقليل خطوات إتمام الطلب ومعالجة أسباب ترك السلة | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/ecommerce-launch-plan.md` | خطة إطلاق متجر إلكتروني من الكتالوج إلى أول طلب | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/ecommerce-product-catalog-structure.md` | تنظيم كتالوج المنتجات لتسهيل البحث والمقارنة | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/google-merchant-center-product-feed-quality.md` | إعداد Product Feed لمتجر Google Merchant Center دون أخطاء بيانات | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/woocommerce-inventory-variable-products.md` | إدارة مخزون WooCommerce والمنتجات المتغيرة | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/woocommerce-order-management-refunds-workflow.md` | إدارة طلبات WooCommerce من الدفع إلى الشحن والاسترداد | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/woocommerce-payment-shipping-testing.md` | فحص بوابة الدفع والشحن قبل نشر متجر WooCommerce | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/woocommerce-product-page-content.md` | كتابة صفحة منتج تساعد العميل على الاختيار في WooCommerce | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/woocommerce-store-configuration.md` | إعداد WooCommerce من المنتجات إلى إعدادات المتجر | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/woocommerce-subscriptions-renewal-management.md` | إدارة اشتراكات WooCommerce والتجديدات والمدفوعات المتعثرة | SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) |
| `digital-marketing/2026-12-21-account-based-marketing-b2b-abm.md` | التسويق القائم على الحسابات ABM: خطة عملية لاستهداف عملاء B2B ذوي القيمة العالية | SEO والتسويق الرقمي | Marketing (`marketing-strategy-campaigns`) |
| `digital-marketing/2026-12-21-customer-retention-marketing-strategy.md` | التسويق للاحتفاظ بالعملاء: كيف تجعل العميل يعود مرة أخرى؟ | SEO والتسويق الرقمي | Marketing (`marketing-strategy-campaigns`) |
| `digital-marketing/2026-12-21-digital-marketing-plan-small-business.md` | كيف تبني استراتيجية تسويق رقمي لمشروع صغير بميزانية محدودة؟ | SEO والتسويق الرقمي | Marketing (`marketing-strategy-campaigns`) |
| `digital-marketing/2026-12-21-email-marketing-permission-deliverability.md` | التسويق عبر البريد الإلكتروني: بناء قائمة مشتركين وتحويلها إلى عملاء | SEO والتسويق الرقمي | Marketing (`marketing-strategy-campaigns`) |
| `digital-marketing/2026-12-21-first-party-data-privacy-first-marketing.md` | بيانات الطرف الأول في التسويق الرقمي: استراتيجية عملية تحترم الخصوصية | SEO والتسويق الرقمي | Marketing (`marketing-strategy-campaigns`) |
| `digital-marketing/2026-12-21-influencer-marketing-campaigns.md` | التسويق عبر المؤثرين وصناع المحتوى: اختيار الشريك وقياس العائد | SEO والتسويق الرقمي | Marketing (`marketing-strategy-campaigns`) |
| `digital-marketing/2026-12-21-marketing-automation-workflows.md` | أتمتة التسويق الرقمي: بناء رحلات العميل من التسجيل إلى التحويل | SEO والتسويق الرقمي | Marketing (`marketing-strategy-campaigns`) |
| `digital-marketing/2026-12-21-paid-advertising-roas-guide.md` | الإعلانات المدفوعة في 2026: بناء الحملات وقياس ROAS وتقليل الهدر | SEO والتسويق الرقمي | Marketing (`marketing-strategy-campaigns`) |
| `digital-marketing/2026-12-21-whatsapp-business-marketing-consent-workflows.md` | التسويق عبر WhatsApp Business: بناء حملات مفيدة تحترم الموافقة وسياسات Meta | SEO والتسويق الرقمي | Marketing (`marketing-strategy-campaigns`) |
| `web-development/planning-business-website.md` | تخطيط موقع شركة قبل كتابة أول سطر برمجي | SEO والتسويق الرقمي | Marketing (`marketing-strategy-campaigns`) |
| `digital-marketing/2026-12-14-blogger-custom-robots-meta-tags.md` | إعداد علامات Robots في Blogger دون منع فهرسة المقالات | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/2026-12-14-blogger-seo-setup.md` | إعداد SEO لمدونة Blogger: العناوين والوصف والروابط والفهرسة | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/2026-12-14-internal-linking-strategy.md` | بناء الروابط الداخلية: كيف تنظم المقالات وتوزع قيمة الصفحات | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/2026-12-14-local-seo-service-area-pages.md` | SEO المحلي: بناء صفحات الخدمات والمناطق دون تكرار المحتوى | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/2026-12-14-structured-data-practical-guide.md` | البيانات المنظمة Schema: متى تستخدمها وكيف تختبرها | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/2026-12-14-technical-seo-audit.md` | فحص SEO التقني للموقع: خطوات مرتبة لاكتشاف المشاكل | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/2026-12-19-hreflang-multilingual-seo-implementation.md` | تنفيذ hreflang للمواقع متعددة اللغات دون إرباك الفهرسة | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/2026-12-20-google-crawl-budget-server-log-analysis.md` | تحليل Crawl Budget في Google باستخدام Server Logs وSearch Console | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/2026-12-20-google-seo-pagination-canonical-archive-pages.md` | تحسين صفحات Pagination وCanonical لأرشيفات المواقع | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/2026-12-20-google-xml-sitemap-validation-indexing-workflow.md` | إنشاء Sitemap XML والتحقق منها وإرسالها إلى Google Search Console | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/2026-12-20-search-console-clicks-vs-ga4-sessions-reconciliation.md` | لماذا تختلف Clicks في Search Console عن Sessions في GA4؟ | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/2026-12-20-search-console-regex-filters-query-page-analysis.md` | استخدام Regex في Google Search Console لتحليل Queries وPages | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/blogger-archive-internal-links.md` | تحسين أرشيف Blogger والروابط الداخلية | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/google-search-console-performance-analysis.md` | قراءة Search Console لتحويل تقارير البحث إلى قرارات | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/internal-linking-strategy-for-content.md` | بناء روابط داخلية تساعد القارئ على اكتشاف الموضوعات | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/search-console-content-performance-review.md` | تحليل أداء المقالات في Google Search Console وتحويل البيانات إلى قرارات | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/search-console-property-verification.md` | إضافة موقع إلى Google Search Console والتحقق من الملكية | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |
| `digital-marketing/technical-seo-audit-workflow.md` | مراجعة SEO تقنية تبدأ بالزحف والفهرسة لا بالتخمين | SEO والتسويق الرقمي | SEO (`seo-search-visibility`) |

## أعداد التصنيفات الفرعية

| القسم | التصنيف الفرعي | عدد المقالات |
|---|---|---:|
| البرمجة | Programming (`programming-languages`) | 4 |
| البرمجة | Python (`python-development`) | 40 |
| تطوير الويب | Backend (`backend-apis-databases`) | 4 |
| تطوير الويب | Frontend (`frontend-development`) | 8 |
| أدوات المطورين | Testing (`automated-testing`) | 7 |
| أدوات المطورين | DevTools (`chrome-devtools`) | 13 |
| أدوات المطورين | CI/CD (`ci-cd-quality`) | 2 |
| الأمن السيبراني | App Security (`application-api-security`) | 17 |
| الأمن السيبراني | Authentication (`identity-authentication`) | 5 |
| الأمن السيبراني | Privacy (`privacy-email-security`) | 2 |
| البنية التحتية | Cloudflare (`cloudflare-cdn`) | 2 |
| البنية التحتية | DNS (`dns-domains`) | 6 |
| البنية التحتية | Hosting (`hosting-deployment`) | 11 |
| البنية التحتية | HTTPS (`https-tls`) | 5 |
| البنية التحتية | Performance (`web-performance-reliability`) | 7 |
| إدارة المحتوى | Blogger (`blogger`) | 2 |
| إدارة المحتوى | Content (`content-architecture`) | 6 |
| إدارة المحتوى | WordPress (`wordpress`) | 11 |
| الذكاء الاصطناعي | AI Agents (`ai-agents`) | 4 |
| الذكاء الاصطناعي | AI Evaluation (`ai-evaluation-observability`) | 2 |
| الذكاء الاصطناعي | AI Security (`ai-security-governance`) | 3 |
| الذكاء الاصطناعي | AI Automation (`ai-workflow-automation`) | 1 |
| الذكاء الاصطناعي | LLMs (`llm-prompt-engineering`) | 3 |
| الذكاء الاصطناعي | RAG (`rag-knowledge-assistants`) | 1 |
| SEO والتسويق الرقمي | Analytics (`analytics-measurement`) | 22 |
| SEO والتسويق الرقمي | Content Strategy (`content-internal-linking`) | 6 |
| SEO والتسويق الرقمي | E-commerce (`ecommerce-woocommerce`) | 21 |
| SEO والتسويق الرقمي | Marketing (`marketing-strategy-campaigns`) | 10 |
| SEO والتسويق الرقمي | SEO (`seo-search-visibility`) | 18 |

> هذه الخريطة هي مرجع المراجعة الصريحة قبل دمج PR #343. أي تعديل على إسناد مقال يُنفّذ على الفرع ويُعاد توليد الخريطة قبل الدمج.
