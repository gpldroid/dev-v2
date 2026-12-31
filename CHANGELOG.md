## [2026-12-31] — تنظيم التصنيفات الموضوعية والتنقل

- إضافة دليل أقسام هرمي يجمع التصنيفات الحالية ضمن مجالات رئيسية وتفرعات أدق، مع الحفاظ على صفحات وروابط التصنيفات المنشورة.
- توضيح الفصل بين التصنيف الموضوعي والوسوم: التصنيفات تحدد المجال والتفرع، والوسوم روابط أفقية تجمع موضوعات متشابهة عبر الأقسام.
- إظهار الوسوم على صفحات المقالات وربطها بأرشيف الوسم، وتحسين صفحة أرشيف التصنيفات لتمييزها عن أرشيف الوسوم.
- تحديث قائمة التنقل على سطح المكتب والهاتف لتسمية «الأقسام» وإضافة رابط «دليل الأقسام والتصنيفات»، مع الإبقاء على الأيقونات والألوان ونظام القائمة الحالي.
- توسيع مدقق مخرجات Hugo للتحقق من صفحة دليل الأقسام ووسومها الأساسية وإدراج رابطها القانوني في قائمة صفحات sitemap المتوقعة.
- إنشاء صفحة دليل الأقسام بتصميم متجاوب يعيد استخدام ألوان الموقع وخطوطه، دون تغيير الهوية البصرية.
- الملفات: `content/topics/`، `content/categories/python/_index.md`، `layouts/topics/list.html`، `layouts/taxonomy.html`، `layouts/partials/header.html`، `layouts/_default/single.html`، و`assets/css/style.css`.

## [2026-12-31] — إضافة الدفعة الاحترافية الثالثة من سلسلة Python

- إضافة 15 مقالاً من `26-python-solid-principles.md` إلى `40-python-fastapi-integrated-project.md` تغطي SOLID وأنماط التصميم والعقود المتقدمة وDescriptors وMetaclasses والاختبارات وTDD وإدارة الذاكرة وRegex والتوقيت وHTTP وFastAPI وأمن الهوية ومشروع REST API.
- توحيد بنية المقالات إلى H1 واحد وستة أقسام H2 بالضبط، مع بيانات Hugo وروابط داخلية ومراجع رسمية وجداول وأمثلة Python.
- اعتماد صياغة عربية تقنية عملية، مع توضيح حدود الأمثلة التعليمية واعتبارات التشغيل والأمان.
- تحديث فهرس سلسلة Python لإضافة المسار الاحترافي (26–40).

## [2026-12-31] — إضافة الدفعة المتقدمة الثانية من سلسلة Python

- إضافة 15 مقالاً جديداً من `11-python-decorators.md` إلى `25-python-integrated-project.md` تغطي Decorators وGenerators وContext Managers والأنواع والنماذج والسجلات والبرمجة غير المتزامنة والمتوازية وتحليل الأداء وSQLite وCLI والتغليف والأمان.
- إضافة مشروع تطبيقي متكامل يجمع SQLite وCLI وLogging، مع روابط داخلية ومراجع رسمية لكل موضوع.
- توحيد بنية المقالات إلى H1 واحد وستة أقسام H2 بالضبط، وإضافة بيانات Hugo وSEO والكاتب والتصنيفات.
- تحديث فهرس سلسلة Python لإظهار المسار المتقدم.

## [2026-12-30] — إعادة تحرير دروس Python العشرة تحريراً تعليمياً شاملاً
- توحيد وسم كتل أمثلة Python في الدروس العشرة إلى `python` لتمكين فاحص CI من اكتشاف الأمثلة وفحص سلامة صياغتها البرمجية.


- إعادة بناء محتوى الدروس العشرة ليقدم شرحاً مفاهيمياً متدرجاً وأمثلة قابلة للتنفيذ ونواتج متوقعة وأخطاء شائعة وتطبيقات عملية.
- توحيد بنية كل مقال إلى عنوان H1 واحد وستة أقسام H2 بالضبط، مع عناوين H3 عند الحاجة.
- إضافة روابط داخلية سياقية متبادلة بين الدروس، وجداول مقارنة عملية، ومراجع رسمية متخصصة.
- استكمال بيانات الكاتب والوسوم وتوثيق عدم الحاجة إلى صورة تعليمية عندما لا تضيف قيمة معرفية.
- الملفات: `content/python/01-python-installation-first-program.md` إلى `content/python/10-python-project-api-data.md`.

## [2026-12-30] — تحرير سلسلة تعلم Python وتحسين بنيتها التحريرية

- مراجعة الدروس العشرة في `content/python/` وإزالة الخلاصات العامة المتكررة واستبدالها بخلاصات مرتبطة بمحتوى كل درس.
- إضافة جداول مقارنة عملية ومراجع رسمية متخصصة وروابط داخلية متسلسلة بين الدروس وصفحة السلسلة.
- تصحيح استيراد `pathlib.Path` في درس الدوال والوحدات، وتحسين تسمية درس هياكل البيانات.
- الحفاظ على روابط الدروس الدائمة وبيانات Front Matter لتجنب كسر الروابط المنشورة.
- الملفات: `content/python/01-python-installation-first-program.md` إلى `content/python/10-python-project-api-data.md`.

## [2026-12-29] — تحسين القوائم ومكتبة الفيديوهات

- إضافة تمرير رأسي مستقل لقوائم «مقالات» و«خدمات» و«أدوات» في القائمة العلوية وقائمة الهاتف، مع حد أقصى للارتفاع وشريط تمرير واضح.
- عرض ستة فيديوهات مبدئياً في صفحة الفيديوهات وإضافة زر «مشاهدة المزيد» يكشف ستة فيديوهات إضافية في كل مرة.
- إزالة رابط «جميع المقالات ←» من القائمة الجانبية في الصفحة الرئيسية.
- إضافة اختبارات للتحقق من سلوك القوائم والتحميل التدريجي وإزالة رابط الأرشيف.

## [2026-12-29] — تنظيم قوائم التنقل وإزالة أيقونة GitHub

- توحيد ترتيب القائمة العلوية وقائمة الهاتف والشريط السفلي: الرئيسية، مقالات، كتب، فيديوهات، أدوات، خدمات، منصات.
- الإبقاء على أيقونات Font Awesome الحالية المناسبة لكل قسم وإظهار صفحة المنصات كرابط مستقل.
- إزالة رابط وأيقونة GitHub من روابط التواصل الاجتماعي.
- إزالة استدعاء شريط الهاتف القديم المكرر والاكتفاء بشريط تنقل واحد.
- ضبط الشريط السفلي على سبعة عناصر ليتطابق مع الترتيب المطلوب.

## [2026-12-29] — تشغيل تجريبي محدود لنمط الشخصيات المتحركة

- جعل دفعات الفيديو الناتجة عن تحديثات المحتوى على الفرع الرئيسي تقتصر على فيديو واحد للاختبار الأول؛ مع بقاء الحد الافتراضي للتشغيل اليدوي ثلاثة فيديوهات.

## [2026-12-29] — إضافة نمط الشخصيات المتحركة لإنتاج الفيديو

- اعتماد الصورة المرفقة مرجعاً بصرياً ثابتاً لشخصية المعلّم في `static/images/article-video-teacher.svg`.
- إضافة نمط `animated_characters` افتراضياً، مع حركة رأس خفيفة وإشارة كلام متحركة، والإبقاء على `classic` كخيار رجوع.
- إضافة اختيار النمط إلى تشغيل GitHub Actions اليدوي وتمريره إلى المولّد؛ دون تغيير استخراج المقال أو الصوت العربي أو الترجمة أو Readcheck أو صيغة Manifest وGitHub Releases.
- توثيق أن حركة الفم الحالية إشارة بصرية وليست مزامنة صوتية على مستوى الفونيمات.

## [2026-12-24] — تحسين تنسيق صفحات أدوات التنسيق

- إضافة إيقاع طباعي موحد لمقدمات صفحات الأدوات وأدلة الاستخدام، مع ضبط عرض الفقرات وارتفاع الأسطر والمسافات والعناوين والقوائم على الهاتف والحاسوب.
- ربط تنسيق صفحات الأدوات بنظام الطباعة العام وخط Tajawal دون إنشاء خطوط أو أحجام مستقلة عن هوية الموقع.
- استكمال بيانات الكاتب في صفحات HTML وCSS وJavaScript وTypeScript وJSON وMarkdown وYAML Formatter.
- الملفات: `assets/css/tools.css`، `layouts/_default/single.html`، وسبع صفحات ضمن `content/tools/`.

# Changelog

All notable changes to this project are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and releases use a version identifier with a corresponding Git tag.

## [Unreleased]

### Article and video production documentation

- تصحيح خط الأساس التشغيلي لخطة الفيديوهات وحالة المشروع وفق لقطة `data/article_videos.json` بتاريخ 2026-12-29: تسعة سجلات مكتملة الحقول تشير إلى ثلاثة إصدارات GitHub منشورة؛ تؤكد بيانات الإصدارات 36 أصلاً مرفوعاً (12 لكل إصدار).
- توضيح أن اكتمال بيانات Manifest لا يثبت وحده قابلية تنزيل الأصول أو نجاح التحقق من صفحات الموقع بعد النشر؛ يجب فحص GitHub Actions والأصول والصفحات قبل إعلان اكتمال أي دفعة.
- توحيد توثيق حجم الدفعة القياسي (حتى ثلاثة مقالات)، وحد الإدخال اليدوي (1–10)، والجدولة اليومية (02:35 UTC).
- الملفات: `docs/ARTICLE_VIDEO_PIPELINE.md`، `docs/PROJECT_STATUS.md`، و`CHANGELOG.md`.


### Content and video production workflow

- توحيد دورة إنتاج المقال والفيديو في خطة تشغيلية واحدة، وربطها بدليل المحتوى وسير GitHub Actions.
- توثيق بوابات التخطيط والبحث والتحرير والمراجعة والنشر ثم إنتاج الفيديو العربي، مع حد الدفعة وآلية الجدولة والتخزين والتحقق.
- تحديث README وإرشادات المساهمة والسياق وحالة المشروع وسجل العمل وخريطة المستودع لتوضيح المسار المعتمد.
- الملفات: `docs/ARTICLE_VIDEO_PIPELINE.md`، `README.md`، `CONTRIBUTING.md`، `docs/CONTENT_GUIDELINES.md`، وملفات حالة المشروع.

### Maintenance — repository cleanup

- Remove the empty stray `pages/1` file outside Hugo source directories.
- Retire completed one-off release workflows for v1.0.0, v2.0.0 and v2.0.1; existing tags and releases remain intact.
- Add a read-only duplicate-blob inventory and document retention of legacy archives and GitHub Pages as the production deployment target.

## [2.0.1] — 2026-12-25

### Changed

- تحديث بيانات الإصدار إلى 2.0.1 وتوضيح مسار إصدار الصيانة في README.
- استثناء مخرجات Hugo المحلية وملفات التخزين المؤقت من الإضافات الجديدة إلى Git.

### Validation

- نجحت فحوص جودة الموقع وبناء Hugo والنشر واختبارات المسارات بعد النشر على الفرع الرئيسي.
- نُشر [إصدار v2.0.1](https://github.com/gpldroid/dev-v2/releases/tag/v2.0.1) بعد نجاح سير عمل النشر.

## [2026-12-24] — تطوير أدوات تنسيق الأكواد وإضافة أدوات جديدة

- تحديث محرك Prettier إلى 3.10.3 وتثبيت إضافات HTML وPostCSS وBabel وTypeScript وMarkdown وYAML محلياً أثناء البناء.
- تحسين أدوات HTML وCSS وJSON وJavaScript، وإضافة أدوات مستقلة لتنسيق JavaScript وTypeScript وMarkdown وYAML.
- إضافة إعدادات عرض السطر والمسافة البادئة، ودعم CSS وSCSS وLess في أداة تنسيق الأنماط.
- توسيع أدلة الاستخدام لكل أداة تنسيق وإضافة مراجع رسمية وحدود واضحة لما تنفذه الأداة.
- تصحيح العناوين والوصف التي كانت توحي بوجود تصغير HTML/CSS غير منفذ فعلياً.
- إنشاء أغلفة أدوات SVG وبطاقات WebP بمقاس 1200×630 أثناء البناء مع تضمين شعار Larache Web Dev الأصلي؛ تستخدم WebP لمعاينات Open Graph وTwitter، وتستخدم SVG لبطاقات الأدوات.
- أضيفت اختبارات أولية لسجل المحللات؛ يلزم انتظار فحوص GitHub Actions ومراجعة مخرجات Hugo قبل الدمج أو النشر.



### Changed
- Refreshed the project README with setup, Hugo build, Decap CMS, repository structure, dependencies, validation, deployment, and licensing guidance.
- Aligned package metadata with the planned v2 release (2.0.0 package version).
- Corrected Decap CMS documentation to the self-hosted 3.20.0 bundle.
- Preserved the existing v1.0.0 release and its historical tag.

### Notes
- The v2 release is not published yet. Move these changes into a dated [2.0.0] section only after the release tag is created and validation is complete.
- No production deployment or end-to-end CMS authentication test is claimed by this preparation change.
- Earlier project history is retained below.

---

## [2026-12-21] — تقليل CSS غير المستخدم وإصلاح smoke test

- إضافة مرحلة محافظة لإزالة قواعد CSS غير المستخدمة عبر فحص جميع صفحات HTML وملفات JavaScript المنشورة، مع حماية محددات الحالة الديناميكية والمحددات غير المؤكدة.
- تشغيل المرحلة قبل تصغير CSS ضمن بناء Hugo، مع حد أمان يمنع نشر ملف فارغ أو تقليصاً مفرطاً.
- إصلاح نهاية حلقة فحص روابط المقالات في خطوة النشر بعد أن أظهر تشغيل GitHub Pages خطأً نحوياً رغم نجاح نشر الملفات.
- التغيير قيد مراجعة PR #228، ولم يتم دمجه بعد.

## [2026-12-21] — الدفعة الثالثة وتحسين أداء المقالات

- إضافة ستة مقالات عربية: LLM Model Routing، وStructured Outputs، وAI Red Teaming، وAccount-Based Marketing، وWhatsApp Business Marketing، وMarketing Mix Modeling.
- إضافة ستة مخططات SVG تعليمية أصلية وجداول وروابط داخلية ومراجع رسمية أو تنظيمية.
- تحسين أولوية تحميل خطوط Font Awesome، وضبط أحجام مصادر أغلفة المقالات المتجاوبة، وتقليل عمل الرسم خارج الشاشة لأقسام التوصيات.
- تحديث فاحص الجودة وسجل التصنيف والجرد وخارطة الطريق وفحوص Lighthouse وSmoke Tests للمقالات الجديدة.
- لم تتغير وظائف JavaScript أو قواعد CSS العامة؛ ينتظر التغيير نتائج CI قبل الدمج والنشر.

## [2026-12-21] — إضافة ستة مقالات تجريبية للذكاء الاصطناعي والتسويق الرقمي

- إضافة ثلاثة أدلة عن حماية تطبيقات LLM من Prompt Injection، ومراقبة تطبيقات الذكاء الاصطناعي، وسير عمل Coding Agents الآمن.
- إضافة ثلاثة أدلة عن الإعلانات المدفوعة وROAS، والتسويق عبر المؤثرين، وأتمتة رحلات العميل.
- إضافة ستة مخططات SVG أصلية داخل `static/images/posts/` وربطها بالمقالات مع نصوص ALT عربية.
- إضافة روابط داخلية سياقية ومراجع OWASP وNIST وGitHub وGoogle Ads وMeta وFTC وHubSpot.
- تحديث فاحص المصطلحات الدلالية وسجل التصنيفات والجرد وخارطة المحتوى.
- المسارات الجديدة: `content/blog/articles/2026-12-21-ai-prompt-injection-defense.md`، `2026-12-21-ai-observability-monitoring.md`، `2026-12-21-ai-coding-agents-safe-workflow.md`، `2026-12-21-paid-advertising-roas-guide.md`، `2026-12-21-influencer-marketing-campaigns.md`، `2026-12-21-marketing-automation-workflows.md`.
- لا يُعد التغيير منشوراً قبل اجتياز فحوص CI والدمج والنشر.

## [2026-12-21] — إضافة عشرة مقالات لمحوري الذكاء الاصطناعي والتسويق الرقمي

- إضافة خمسة مقالات عن أتمتة سير العمل وRAG ووكلاء الذكاء الاصطناعي وتقييم المخرجات وحوكمة الخصوصية.
- إضافة خمسة مقالات عن استراتيجية التسويق للمشروعات الصغيرة والبريد الإلكتروني والفيديو القصير وصفحات الهبوط والاحتفاظ بالعملاء.
- إنشاء عشرة مخططات SVG تعليمية أصلية وإدراجها داخل المقالات مع ALT عربي وصفي.
- إنشاء أرشيفي «الذكاء الاصطناعي» و«التسويق الرقمي» دون تغيير روابط التصنيفات الثمانية السابقة.
- تحديث فاحص التصنيفات وخريطة المقالات وخارطة الطريق.
- لم يُعلن الدمج أو النشر قبل اكتمال CI والتحقق من صفحات الأرشيف.

## [2026-12-21] — إضافة ستة أدلة تقنية حديثة مع مخططات تعليمية

- إضافة دليل Web Components وCustom Elements وShadow DOM.
- إضافة دليل تحليل ذاكرة Node.js باستخدام Heap Profiles.
- إضافة دليل البحث متعدد الوسائط وتحسين محتوى الصور والفيديو.
- إضافة دليل مصادقة البريد الإلكتروني SPF وDKIM وDMARC وBIMI.
- إضافة دليل مراجعة أمان إضافات المتصفح وManifest V3.
- إضافة دليل تخصيص WooCommerce Checkout Blocks وتوافق بوابات الدفع.
- إضافة ستة مخططات SVG أصلية داخل `static/images/posts/` وربط كل مخطط بالشرح المناسب مع ALT عربي وصفي.
- تحديث فاحص التغطية الدلالية ليتعرف إلى موضوعات الدفعة الجديدة.

## [2026-12-21] — توحيد معيار الصور التعليمية للمقالات

- تحديث دليل المحتوى ليُلزم بتقييم الحاجة إلى صورة تعليمية أو مخطط داخل كل مقال، مع السماح باستثناء تحريري معلل عند عدم وجود فائدة بصرية.
- توثيق قواعد الصور داخل المتن: الأصالة والدقة وALT العربي والأبعاد المتجاوبة وWebP/SVG والتحميل المناسب وحقوق الاستخدام.
- توسيع فاحص جودة المقالات للتحقق من وجود صورة داخل المتن أو استثناء معلل، ومن وجود ALT وصفي للصور المضمنة.
- تحديث إرشادات المساهمة وسياسة الصور للفصل بين أغلفة المقالات والرسوم التعليمية داخل المتن.

## [2026-12-21] — إضافة ستة أدلة تقنية حديثة

- إضافة دليل تهيئة المحتوى لتجارب البحث المدعومة بالذكاء الاصطناعي: `content/blog/articles/2026-12-21-ai-search-content-readiness.md`.
- إضافة دليل Model Context Protocol وربط أدوات المطورين بأمان: `content/blog/articles/2026-12-21-model-context-protocol-developer-workflows.md`.
- إضافة دليل Passkeys وWebAuthn للمصادقة دون كلمات مرور: `content/blog/articles/2026-12-21-passkeys-webauthn-website-authentication.md`.
- إضافة دليل GitHub Actions OIDC للنشر دون مفاتيح طويلة الأجل: `content/blog/articles/2026-12-21-github-actions-oidc-keyless-deployments.md`.
- إضافة دليل View Transitions API مع التحسين التدريجي وتقليل الحركة: `content/blog/articles/2026-12-21-view-transitions-api-progressive-enhancement.md`.
- إضافة دليل WordPress Interactivity API لكتل Gutenberg: `content/blog/articles/2026-12-21-wordpress-interactivity-api-block-themes.md`.
- إضافة روابط داخلية سياقية وثلاثة مراجع رسمية لكل مقال؛ وتحديث جرد المقالات وسجل التصنيف.

## [2026-12-20] — إضافة دليل Lighthouse CI وتوحيد GA4 Measurement Protocol

- إضافة دليل Lighthouse CI وPerformance Budgets ضمن أدوات المطورين.
- الحفاظ على رابط GA4 Measurement Protocol المقترح في PR #210 كـ alias للمقال الموجود مسبقاً، بدلاً من نشر محتوى مكرر.
- تحديث جرد المقالات وسجل التصنيفات إلى 165 مقالاً.

## [2026-12-20] — دمج PR #208

- دمج ثلاثة أدلة عن Chrome DevTools Application وWordPress Child Themes وGA4 Data API؛ أصبح العدد 159.
- Site Quality وHugo وtaxonomy/archive وSEO/JSON-LD وAccessibility وLighthouse وCloudflare Workers Builds في PR: نجاح.
- Lighthouse في PR: الهاتف median 76 (76/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- Site Quality وGitHub Pages deployment وSmoke Tests وCloudflare Workers Builds: نجاح.
- Smoke Tests تحققت من 48 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 77 (77/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.

## [2026-12-20] — دمج PR #207

- دمج ثلاثة أدلة عن GA4 Custom Channel Groups وSearch Console Regex وWooCommerce Cart Fragments؛ أصبح العدد 156.
- Site Quality وHugo وtaxonomy/archive وSEO/JSON-LD وAccessibility وLighthouse وCloudflare Workers Builds في PR: نجاح.
- Lighthouse في PR: الهاتف median 76 (77/76/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- Site Quality وGitHub Pages deployment وSmoke Tests وCloudflare Workers Builds: نجاح.
- Smoke Tests تحققت من 45 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 76 (68/76/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.

## [2026-12-20] — دمج PR #206

- دمج ثلاثة أدلة عن Chrome DevTools Rendering وHTTP/3 وWordPress WP-Cron؛ أصبح العدد 153.
- Site Quality وHugo وtaxonomy/archive وSEO/JSON-LD وAccessibility وLighthouse وCloudflare Workers Builds في PR: نجاح.
- Lighthouse في PR: الهاتف median 76 (77/76/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- Site Quality وGitHub Pages deployment وSmoke Tests وCloudflare Workers Builds: نجاح.
- Smoke Tests تحققت من 42 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 76 (77/76/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.

## [2026-12-20] — دمج PR #205 والتحقق من الجودة

- دمج ثلاثة أدلة جديدة عن GA4 Audiences وGoogle Crawl Budget وWooCommerce HPOS؛ أصبح العدد 150.
- Site Quality وHugo build وtaxonomy/archive وSEO/JSON-LD وAccessibility: نجاح.
- Lighthouse في PR: الهاتف median 76 (64/76/77)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- Cloudflare Workers Builds وGitHub Pages deployment وSmoke Tests: نجاح.
- Smoke Tests تحققت من 39 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Lighthouse الحي: الهاتف median 76 (76/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.

## [2026-12-20] — نشر PR #204 والتحقق من المسارات

- تأكد نشر 147 مقالاً بعد نجاح Hugo وGitHub Pages وSmoke Tests.
- Lighthouse: الهاتف median 76 (73/77/76)، الحاسوب 98؛ Accessibility وBest Practices وSEO = 100.
- اجتازت Smoke Tests فحص 36 مسار مقال حديث في Sitemap واستجابة الصفحات وعلامة recommended-title.
- Site Quality وإنشاء الإصدار: نجاح.

## [2026-12-20] — نشر PR #203 وفحص Search Console

- تأكد نشر 144 مقالاً بعد نجاح Hugo وGitHub Pages وSmoke Tests.
- Lighthouse الحي: الهاتف 79، الحاسوب 98؛ الوصول وأفضل الممارسات وSEO = 100.
- فُحصت المقالات الثلاثة من PR #203 عبر Search Console؛ Google لم يتعرف عليها عند آخر URL Inspection.
- Search Console ما زالت تعرض sitemap.php القديمة فقط؛ إرسال sitemap.xml يظل إجراءً يدوياً مطلوباً من مالك الموقع.

## [2026-12-20] — نشر PR #202 وفحص Search Console

- تأكد نشر 141 مقالاً بعد نجاح Hugo وGitHub Pages وSmoke Tests.
- Lighthouse الحي: الهاتف 86، الحاسوب 98؛ الوصول وأفضل الممارسات وSEO = 100.
- فُحصت المقالات الثلاثة من PR #202 عبر Search Console؛ Google لم يتعرف عليها عند آخر URL Inspection.
- Search Console ما زالت تعرض sitemap.php القديمة فقط؛ إرسال sitemap.xml يظل إجراءً يدوياً مطلوباً من مالك الموقع.

## [2026-12-20] — نشر PR #201 والتحقق من الفهرسة

- تأكد نشر 138 مقالاً بعد نجاح Hugo وGitHub Pages وSmoke Tests.
- Lighthouse الحي: الهاتف 87، الحاسوب 99؛ الوصول وأفضل الممارسات وSEO = 100.
- فُحصت المقالات الثلاثة من PR #201 عبر Search Console؛ Google لم يتعرف عليها عند آخر URL Inspection.
- Search Console ما زالت تعرض sitemap.php القديمة فقط؛ إرسال sitemap.xml يظل إجراءً يدوياً مطلوباً من مالك الموقع.

## [2026-12-20] — نشر PR #201 وفحص Search Console

- تأكد نشر 138 مقالاً بعد نجاح Hugo وGitHub Pages وSmoke Tests.
- Lighthouse الحي: الهاتف 87، الحاسوب 99؛ الوصول وأفضل الممارسات وSEO = 100.
- فُحصت المقالات الثلاثة من PR #201 عبر Search Console؛ Google لم يتعرف عليها عند آخر URL Inspection.
- Search Console ما زالت تعرض sitemap.php القديمة فقط؛ إرسال sitemap.xml يظل إجراءً يدوياً مطلوباً من مالك الموقع.

## [2026-12-20] — نشر PR #200 وفحص Search Console

- تأكد نشر 135 مقالاً بعد نجاح Hugo وGitHub Pages وSmoke Tests.
- Lighthouse الحي: الهاتف 91، الحاسوب 99؛ الوصول وأفضل الممارسات وSEO = 100.
- فُحصت المقالات الثلاثة من PR #200 عبر Search Console؛ Google لم يتعرف عليها عند آخر URL Inspection.
- Search Console ما زالت تعرض sitemap.php القديمة فقط؛ إرسال sitemap.xml يظل إجراءً يدوياً مطلوباً من مالك الموقع.

## [2026-12-20] — PR #200 وأدلة Local Overrides وGA4 Retention وWooCommerce CSV

- دمج PR #200 وإضافة ثلاثة أدلة: Pagination SEO، CAA DNS Records، WordPress Multisite.
- ارتفع العدد على main إلى 135؛ Site Quality وHugo وtaxonomy/archive وSEO/JSON-LD وAccessibility وLighthouse نجحت على PR.
- إعداد دفعة جديدة للمراجعة: Chrome DevTools Local Overrides/Request Blocking، GA4 Data Retention/Data Deletion، WooCommerce Product CSV Import/Export.
- العدد المرشح بعد الدفعة 138، رهناً باجتياز CI والدمج.

## [2026-12-20] — نشر PR #199 وفحص Search Console

- تأكد نشر 132 مقالاً بعد نجاح Hugo وGitHub Pages وSmoke Tests.
- Lighthouse الحي: الهاتف 88، الحاسوب 98؛ الوصول وأفضل الممارسات وSEO = 100.
- فُحصت المقالات الثلاثة من PR #199 عبر Search Console؛ Google لم يتعرف عليها عند آخر URL Inspection.
- Search Console ما زالت تعرض sitemap.php القديمة فقط؛ إرسال sitemap.xml يظل إجراءً يدوياً مطلوباً من مالك الموقع.

## [2026-12-20] — نشر PR #198 وفحص Search Console

- تأكد نشر 129 مقالاً على الموقع بعد نجاح Hugo وGitHub Pages وSmoke Tests.
- Lighthouse الحي: الهاتف 89، الحاسوب 99؛ الوصول وأفضل الممارسات وSEO = 100.
- فُحصت المقالات الثلاثة من PR #198 عبر Search Console؛ Google لم يتعرف عليها عند آخر URL Inspection.
- Search Console ما زالت تعرض sitemap.php القديمة فقط؛ إرسال sitemap.xml يظل إجراءً يدوياً مطلوباً من مالك الموقع.

## [2026-12-20] — PR #198 وأدلة XML Sitemap وDNSSEC وWordPress REST API

- دمج PR #198 وإضافة ثلاثة أدلة: Chrome DevTools Coverage، GA4 Custom Dimensions/Metrics، وWooCommerce Coupon Restrictions/Usage Limits.
- ارتفع العدد على main إلى 129؛ Site Quality وHugo والتصنيف والأرشيف وSEO/JSON-LD وAccessibility وLighthouse نجحت على PR.
- إعداد دفعة جديدة للمراجعة: XML Sitemap validation، DNSSEC/DS records، وWordPress REST API Application Passwords.
- العدد المرشح بعد الدفعة الجديدة 132، رهناً باجتياز CI والدمج.

## [2026-12-20] — تحقق نشر PR #197 ونتائج Lighthouse

- تأكد نشر 126 مقالاً على الموقع بعد نجاح Hugo وGitHub Pages وSmoke Tests.
- Lighthouse الحي: الهاتف 87، الحاسوب 99؛ الوصول وأفضل الممارسات وSEO = 100.
- الهاتف LCP 3.9s وTBT 0ms وCLS 0؛ الحاسوب LCP 1.0s وTBT 0ms وCLS 0.

## [2026-12-20] — PR #197 وأدلة Coverage وGA4 Definitions وWooCommerce Coupons

- دمج PR #197 وإضافة أدلة GA4 DebugView وWooCommerce Shipping Zones وWordPress Roles؛ العدد على main 126.
- Site Quality وHugo والتصنيف والأرشيف وSEO وJSON-LD وAccessibility وLighthouse اجتازت فحوص PR.
- إعداد دفعة جديدة للمراجعة: Coverage في Chrome DevTools، Custom Dimensions/Metrics في GA4، وقيود وحدود استخدام كوبونات WooCommerce.
- العدد المقترح في فرع المراجعة 129، وليس عدد main المنشور قبل الدمج.

## [2026-12-20] — إصلاح smoke tests ونشر ناجح

- دمج PR #196 لإصلاح خطأ Shell في حلقة فحص مسارات المقالات.
- نجح Site Quality وHugo وGitHub Pages deployment وSmoke Tests بعد الدمج.
- Lighthouse على النطاق الحي: الهاتف 86، الحاسوب 99؛ الوصول وأفضل الممارسات وSEO = 100.
- تحسن LCP للهاتف إلى 3.4s، وTBT إلى 190ms، مع CLS 0.

## [2026-12-20] — أدلة GA4 DebugView وWooCommerce Shipping وWordPress Roles

- إضافة ثلاثة مقالات جديدة إلى فرع المراجعة: التحقق من أحداث GA4 باستخدام DebugView، إعداد مناطق الشحن في WooCommerce، وإدارة أدوار وصلاحيات WordPress.
- استندت الأدلة إلى وثائق Google Analytics وWooCommerce وWordPress الرسمية، مع أمثلة وجداول وروابط داخلية.
- تحديث سجل التصنيف والجرد المقترح من 123 إلى 126 مقالاً، رهناً باجتياز CI والدمج.

## [2026-12-20] — دفعة Core Web Vitals (INP وLCP وCLS)

- دمج PR #194 وإضافة ثلاثة أدلة متخصصة حول استجابة التفاعلات، وأولوية تحميل صورة LCP، واستقرار التخطيط CLS.
- ارتفع العدد إلى 123 مقالاً، منها 12 ضمن أدوات المطورين.
- اجتازت Site Quality وHugo build وLighthouse فحوص PR؛ فحوص النشر على main كانت قيد التحقق عند تحديث السجل.
- تمت مواءمة سجل التصنيف والجرد وخارطة المحتوى مع دفعة Core Web Vitals.

## [2026-12-19] — أدلة Core Web Vitals: INP وLCP وCLS

- إضافة ثلاثة أدلة تشخيصية عربية حول استجابة التفاعلات، وأولوية تحميل صورة LCP، واستقرار التخطيط CLS.
- تحديث سجل التصنيف والجرد وخارطة المحتوى وسجل العمل إلى 123 مقالاً، منها 12 ضمن أدوات المطورين.
- توسيع مدقق الجودة واختبارات ما بعد النشر للمقالات الثلاثة.
- يجب اجتياز CI وHugo وAccessibility وLighthouse وفحوص النشر قبل اعتبار الدفعة منشورة.

## [2026-12-19] — دفعة hreflang وHTTP Caching وصور WordPress

- إضافة دليل تنفيذ hreflang للمواقع متعددة اللغات مع قواعد Google للنسخ المتبادلة وcanonical وSitemap.
- إضافة دليل HTTP Cache-Control وETag وLast-Modified و304 لتصميم سياسات تخزين آمنة للمتصفح وCDN.
- إضافة دليل تحسين صور WordPress عبر srcset وsizes وWebP وAVIF وأحجام الصور والنص البديل.
- الموضوعات موزعة على SEO والبنية التحتية وإدارة المحتوى، مع أمثلة وجداول وروابط داخلية ومراجع رسمية.
- تحديث سجل التصنيفات والجرد وخارطة الطريق وسجل العمل من 117 إلى 120 مقالاً.
- يجب اجتياز فحوص المقالات والتصنيف وبناء Hugo وSEO وJSON-LD وAccessibility وLighthouse قبل الدمج والنشر.

## [2026-12-19] — نشر دفعة Source Maps وGA4 UTM وWooCommerce Webhooks

- دمج PR #190 إلى `main` بالـ commit `63e4d83f4c4e03f03edc86eeceffc6643ca91e5e`.
- نشر ثلاثة مقالات جديدة والتحقق من وجودها في Sitemap ونجاح استجاباتها عبر اختبارات ما بعد النشر.
- Site Quality وHugo build وAccessibility وSEO وJSON-LD وSmoke Tests وإنشاء الإصدار: جميعها ناجحة.
- Lighthouse على النطاق الحي: الهاتف 86 والحاسوب 98؛ الوصول وأفضل الممارسات وSEO = 100 على الجهازين.
- Search Console لم يتعرف بعد على عناوين المقالات الثلاثة، وما زالت sitemap.php القديمة مسجلة. إرسال sitemap.xml وطلب الفهرسة غير متاحين عبر الموصل ويحتاجان إجراءً يدوياً من مالك الموقع.

## [2026-12-19] — إضافة دفعة مقالات Source Maps وUTM وWooCommerce Webhooks

- إضافة `content/blog/articles/2026-12-19-chrome-devtools-source-maps-production-debugging.md` حول خرائط المصدر وتصحيح أخطاء JavaScript في الإنتاج وضوابط نشر الخرائط.
- إضافة `content/blog/articles/2026-12-19-ga4-utm-campaign-naming-governance.md` حول توحيد معلمات UTM واختبار إسناد الحملات في GA4.
- إضافة `content/blog/articles/2026-12-19-woocommerce-webhooks-idempotency-signatures.md` حول HMAC والتحقق من Webhooks ومنع المعالجة المكررة.
- تحديث سجل التصنيفات وجرد المقالات وخارطة الطريق وسجل العمل؛ العدد ينتقل من 114 إلى 117 مقالاً.
- الروابط الدائمة جديدة، مع روابط داخلية سياقية ومراجع رسمية لكل موضوع.
- توسيع اختبارات ما بعد النشر في `.github/workflows/hugo-build.yml` للتحقق من روابط المقالات الثلاثة في Sitemap واستجابة صفحاتها وعلامة recommended-title.
- اجتياز CI وبناء Hugo والنشر يظل شرطاً قبل اعتبار المقالات منشورة على الموقع.

## [2026-12-19] — تحسين أداء مؤشرات التمرير وتأكيد النشر

- PR #186: تحديث شريط تقدم التمرير وأزرار أعلى/أسفل الصفحة لاستخدام نطاق تمرير مخزّن ومراقبة ارتفاع محتوى الصفحة دون قراءة `scrollHeight` في كل حدث تمرير.
- استخدام `requestAnimationFrame` لتجميع تحديثات الواجهة، وCSS `transform: scaleX()` لشريط التقدم بدلاً من تغيير `width`.
- تقارير Lighthouse في CI: الهاتف 76/100 للأداء و90ms TBT، الحاسوب 98/100؛ سهولة الوصول وأفضل الممارسات وSEO كلها 100.
- النشر على النطاق الحي بعد الدمج: الهاتف 81/100 للأداء، LCP ‏4.1s، TBT ‏230ms، CLS ‏0؛ الحاسوب 98/100، LCP ‏1.1s، TBT ‏0ms، CLS ‏0. جميع فئات الوصول وأفضل الممارسات وSEO سجلت 100.
- Search Console ما زالت تعرض `sitemap.php` فقط، آخر تنزيل لها 2025-04-01، مع 233 رابطاً مرسلاً و0 مفهرس و6 تحذيرات. فحص المقالات الثلاث الجديدة أعاد أن Google لم يتعرف على عناوينها.
- يلزم مالك الموقع إرسال `https://larache.xyz/sitemap.xml` يدوياً في Search Console؛ الموصل لا يدعم إرسال Sitemap أو طلب الفهرسة.

## [2026-12-19] — إصلاح إمكانية الوصول والتحقق النهائي من النشر

- معالجة 44 عنصر checkbox غير معنونة في ست مقالات؛ تحويل قوائم Markdown التفاعلية غير اللازمة إلى قوائم نقطية مع الحفاظ على نصوص الإرشادات.
- PR #183 أصلح 29 عنصراً في أربع مقالات، وPR #184 أصلح 15 عنصراً في مقالتين؛ لم تُعطّل اختبارات Accessibility ولم تُخفّض حدودها.
- اجتازت Site Quality وHugo build وفحوص HTML/SEO/JSON-LD وإمكانية الوصول.
- نُشر commit `3eea5629f2e16fd8ff90cd3a58844cd36bd7f403` إلى GitHub Pages، واجتازت اختبارات ما بعد النشر جميع المسارات والأصول وملفات robots.txt وsitemap.xml.
- Lighthouse بعد النشر: الهاتف Performance 90، Accessibility 100، Best Practices 100، SEO 100؛ سطح المكتب Performance 99 وبقية الفئات 100. CLS = 0 على الجهازين.
- Workflow النشر: https://github.com/gpldroid/dev-v2/actions/runs/50544053566. Site Quality: https://github.com/gpldroid/dev-v2/actions/runs/50544053416.
- بقي إرسال `https://larache.xyz/sitemap.xml` يدوياً إلى Google Search Console إجراءً خارجياً لم ينفذ عبر الموصل.

## [2026-12-19] — دفعة تشخيص المتصفح وDNS وTLS (3 مقالات)

- إضافة دليل Chrome DevTools Performance لتحليل Main Thread وFlame Chart وLong Tasks، منفصلاً عن تشخيص Network Waterfall.
- إضافة دليل تشخيص DNS باستخدام dig وnslookup لفحص التفويض والخوادم الموثوقة وTTL وDNSSEC.
- إضافة دليل تشخيص سلسلة شهادات TLS باستخدام OpenSSL لفحص SNI وSAN والتحقق من الشهادات والاتصال بالحافة والأصل.
- الملفات: `content/blog/articles/2026-12-19-chrome-devtools-performance-flame-chart.md`، `content/blog/articles/2026-12-19-dns-troubleshooting-dig-nslookup.md`، `content/blog/articles/2026-12-19-tls-certificate-chain-openssl-diagnostics.md`.
- معالجة خمس قوائم مراجعة قديمة كانت تنتج عناصر إدخال بلا تسميات في HTML؛ استبدالها بقوائم نقطية مع الحفاظ على مضمون الإرشادات.
- تحديث سجل التصنيف والجرد إلى 114 مقالاً، وتوسيع مدقق جودة المقالات للمصطلحات الجديدة. نتائج CI والبناء تسجل بعد تشغيلها ولا تعتبر ناجحة مسبقاً.

## [2026-12-19] — دفعة تشغيل المتاجر الإلكترونية (3 مقالات)

- إضافة أدلة إدارة حالات طلبات WooCommerce والاسترداد، وجودة Product Feed في Google Merchant Center، ودورة اشتراكات WooCommerce.
- تحديث سجل mapping والجرد إلى 108 مقالات، ورفع رصيد محور التجارة الإلكترونية من 8 إلى 11.

## [2026-12-19] — دفعة أدوات المطورين (3 مقالات)

- إضافة أدلة Playwright لاختبارات End-to-End، وفحوص إمكانية الوصول باستخدام axe-core، واختبارات Visual Regression.
- تحديث mapping والجرد إلى 105 مقالات، وإضافة مصطلحات Playwright وWCAG وaxe-core إلى فحص الجودة التحريري.

## [2026-12-19] — دفعة تحليلات وقياس أداء (3 مقالات)

- إضافة أدلة GA4 لاستبعاد الزيارات الداخلية، والقياس عبر النطاقات، وبناء لوحات Looker Studio.
- توثيق حالات Testing وActive ومخاطر الاستبعاد الدائم، والتمييز بين Cross-domain measurement وUnwanted referrals، وحداثة بيانات الموصل والصلاحيات.

## [2026-12-19] — توحيد تصنيفات المقالات الـ99 في ثمانية محاور

- ترحيل Front Matter لجميع المقالات الـ99 إلى تصنيف رئيسي واحد من ثمانية محاور تحريرية.
- إنشاء صفحات أرشيف واضحة للمحاور الثمانية بمسارات إنجليزية ثابتة وأوصاف عربية.
- إضافة تحويلات لأرشيفات التصنيفات القديمة إلى المحاور الجديدة؛ فئة «الخدمات والمنصات» المختلطة تعود إلى صفحة التصنيفات العامة.
- الحفاظ على url وslug وأسماء ملفات المقالات ومحتواها دون تغيير.
- إضافة .github/scripts/validate_article_taxonomy.py ليتحقق من مطابقة Front Matter لسجل mapping وصفحات الأرشيف والتحويلات.
- تحديث فحوص Site Quality وHugo build لتشغيل مدقق التصنيفات.

## [2026-12-19] — إصلاح ترتيب العناوين وإضافة دفعة أمن تطبيقات الويب

- إصلاح ترتيب العناوين في قائمة التنقل: استبدال عناوين مجموعات القائمة بعناصر نصية ذات فئة تنسيقية، حتى لا تسبق عنوان الصفحة الرئيسي دلالياً.
- إصلاح تسلسل عناوين الصفحة الرئيسية من H1 إلى H2 لأقسام الموضوعات ثم H3 لبطاقات المقالات، مع تحديث محددات CSS للحفاظ على المظهر.
- إضافة خمسة أدلة أمنية: منع IDOR، حماية CSRF، الوقاية من SSRF، تأمين رفع الملفات، وتأمين اعتماديات المشروع وسلسلة التوريد.
- الملفات الجديدة: `content/blog/articles/2026-12-19-preventing-id-or-id-authorization-flaws.md`، `content/blog/articles/2026-12-19-csrf-protection-web-applications.md`، `content/blog/articles/2026-12-19-ssrf-prevention-server-side-requests.md`، `content/blog/articles/2026-12-19-secure-file-upload-validation-storage.md`، `content/blog/articles/2026-12-19-dependency-supply-chain-security.md`.
- تحديث `layouts/partials/header.html` و`layouts/home.html` و`assets/css/style.css` و`assets/css/home.css`.
- الفحوص الآلية وبناء Hugo وقياس PageSpeed بعد النشر تسجل بعد تشغيلها؛ لا تعتبر تغييرات القوالب وحدها دليلاً على اختفاء التنبيه من الموقع الحي.

## [2026-12-19] — إضافة دفعة من خمسة أدلة JavaScript وNode.js

- إضافة دليل معالجة الأخطاء غير المتزامنة ووعود JavaScript.
- إضافة دليل تشخيص أداء Node.js وEvent Loop واستهلاك الذاكرة.
- إضافة دليل Streams وBackpressure لمعالجة البيانات تدريجياً.
- إضافة دليل Graceful Shutdown وإدارة إيقاف الخدمة.
- إضافة دليل Worker Threads للمهام المكثفة على CPU.
- الملفات: `content/blog/articles/2026-12-19-nodejs-async-error-handling.md`، `content/blog/articles/2026-12-19-nodejs-performance-event-loop-memory.md`، `content/blog/articles/2026-12-19-nodejs-streams-backpressure.md`، `content/blog/articles/2026-12-19-nodejs-graceful-shutdown.md`، `content/blog/articles/2026-12-19-nodejs-worker-threads-cpu-tasks.md`.
- استُبعد موضوع المصادقة والصلاحيات من الدفعة لتجنب تداخل واسع مع دليل تأمين REST API المنشور، واستُبدل بموضوع Worker Threads؛ كما فُصلت Streams عن تشخيص الأداء والإيقاف التشغيلي.
- أضيفت مخططات لا تتجاوز سبعة عناوين H2، وجداول ومراجع رسمية وروابط داخلية سياقية وبيانات Front Matter لكل مقال.
- التحقق الآلي وبناء Hugo ينتظران تشغيل GitHub Actions على Pull Request؛ لا تسجل هذه الإضافة نجاح CI قبل ظهور نتيجته.

## [2026-12-18] — توسيع تغطية JavaScript وNode.js وCSS

- إضافة دليل لاختبار REST API في Node.js باستخدام مشغل الاختبارات المدمج `node:test` وSupertest، مع حالات النجاح والتحقق والمصادقة وعزل الخدمات.
- إضافة دليل CSS Container Queries لتصميم مكونات متجاوبة وفق مساحة الحاوية، مع أمثلة عملية وتوافق تدريجي.
- الملفات: `content/blog/articles/2026-12-18-nodejs-rest-api-testing-node-test-supertest.md` و`content/blog/articles/2026-12-18-css-container-queries-responsive-components.md`.
- أضيفت روابط داخلية سياقية ومراجع رسمية، مع بيانات Front Matter والوسوم والجداول المطلوبة.

## [2026-12-18] — جرد مكتبة المقالات وإعداد خارطة التوسع التحريري

- إضافة تقرير أولي لتدقيق مكتبة المقالات وتحديد مجموعات الموضوعات المتقاربة والتصنيفات التي تستحق مراجعة التغطية.
- إضافة خارطة طريق تسلسلية لتوسيع المحتوى على دفعات، مع شروط اعتماد الموضوع وبوابات قبول المقالات.
- إضافة سكربت Python مستقل لتوليد جرد قابل لإعادة الإنتاج من Front Matter: عدد المقالات حسب التصنيف، فهرس العناوين، عدد الكلمات، والتنبيهات العنوانية.
- الملفات: docs/CONTENT_AUDIT.md، docs/CONTENT_ROADMAP.md، .github/scripts/audit_content_inventory.py.
- لم تتغير المقالات المنشورة أو القوالب أو التصميم أو المسارات العامة.

## [2026-12-18] — تحسين البنية التحريرية لمقال إدارة أسرار الموقع

- إعادة تنظيم مقال إدارة أسرار الموقع وتدوير مفاتيح API من 11 عنواناً رئيسياً إلى 6 عناوين H2 أكثر شمولاً وترابطاً.
- دمج جرد الأسرار مع تحديد أنواعها ومواقعها، ودمج اختيار التخزين مع مبدأ أقل صلاحية، ووضع مثال GitHub Actions ضمن قسم تدوير المفاتيح.
- جمع الاستجابة للتسرب والمراقبة والمراجعة الدورية ضمن تسلسل عملي، مع الحفاظ على الجداول والمثال البرمجي والمراجع الرسمية والروابط الداخلية والبيانات الوصفية والرابط الدائم.
- الملف: `content/blog/articles/website-secrets-api-key-rotation.md`.

## [2026-12-18] — إضافة مقال إدارة أسرار الموقع وتدوير مفاتيح API

- إضافة دليل عملي لجرد أسرار المواقع وتخزينها وتقليل صلاحياتها وتدويرها وإبطالها والاستجابة لتسربها.
- تغطية أسرار قواعد البيانات وواجهات API وبيئات CI/CD، مع مثال GitHub Actions وروابط إلى وثائق OWASP وGitHub الرسمية.
- الملف: `content/blog/articles/website-secrets-api-key-rotation.md`.

## [2026-12-18] — إصلاح JSON-LD والتحقق من البيانات المنظمة

- إصلاح قالب SEO لمعالجة قيمة `structuredData` كنص JSON وتحويلها إلى كائن قبل إخراج JSON-LD، بدلاً من نشر JSON string مزدوج الاقتباس.
- إضافة فاحص لمخرجات Hugo يتحقق من صحة JSON وأن الجذر كائن أو مصفوفة كائنات، ويمنع تكرار أخطاء Google الخاصة بالعناصر النصية العليا.
- تشغيل فحص JSON-LD ضمن بناء Hugo وإضافة فحص ترجمة السكربت إلى Site Quality.

## [2026-12-18] — إضافة الدفعة الثانية من الأدلة العملية لتطوير الويب

- إضافة دليل تصميم REST API باستخدام Node.js وExpress مع HTTP Status Codes والتحقق من المدخلات ومعالجة الأخطاء.
- إضافة دليل تأمين REST API عبر المصادقة والتفويض وCORS وRate Limiting.
- إضافة دليل تحسين استعلامات MySQL باستخدام Indexes وEXPLAIN وقياس خطط التنفيذ.
- إضافة دليل التعامل الآمن مع قواعد البيانات في PHP باستخدام PDO وPrepared Statements وTransactions.
- إضافة دليل تطبيق Content Security Policy تدريجياً باستخدام Report-Only وNonces وHashes.
- الملفات: `content/blog/articles/2026-12-18-nodejs-rest-api-design-validation-errors.md`، `content/blog/articles/2026-12-18-rest-api-security-auth-cors-rate-limiting.md`، `content/blog/articles/2026-12-18-mysql-query-optimization-indexes-explain.md`، `content/blog/articles/2026-12-18-php-pdo-prepared-statements-transactions.md`، `content/blog/articles/2026-12-18-content-security-policy-csp-report-only-nonce.md`.

## [2026-12-18] — تعميم معايير المقالات وإضافة فحص تحريري آلي

- جعل متطلبات الجداول والروابط الداخلية والمصادر الخارجية والتغطية الدلالية إلزامية لكل المقالات الحالية والمستقبلية وجميع الدفعات.
- توثيق استثناءات الموضوع الذي لا يناسبه جدول أو لا تتوفر له ثلاثة مقالات داخلية مناسبة.
- إضافة فاحص Python للمقالات المضافة أو المعدلة وربطه بفحص Site Quality في GitHub Actions.
- تحديث دليل المساهمة لإضافة أمر الفحص المحلي قبل فتح Pull Request.
- الملفات: `.github/scripts/validate_article_quality.py`، `.github/workflows/site-quality.yml`، `docs/CONTENT_GUIDELINES.md`، `CONTRIBUTING.md`.

## [2026-12-18] — تحسين البنية التحريرية والربط الداخلي والخارجي للمقالات الخمسة

- إضافة جداول مقارنة ومصفوفات اختيار مرتبطة بموضوع كل مقال: تنظيم CSS، وتشخيص JavaScript، وجلسات PHP والصلاحيات، وأدوار WordPress، وأدوات Cloudflare WAF وRate Limiting.
- توسيع الروابط الداخلية السياقية بين المقالات الخمسة وربطها بمقالات الموقع المنشورة ذات الصلة، مع استخدام نصوص روابط وصفية.
- إضافة مراجع تقنية رسمية من MDN وChrome for Developers وPHP Manual وWordPress Developer Resources وCloudflare Docs.
- تقوية التغطية الدلالية للمصطلحات الأساسية والمرتبطة داخل السياق التحريري، دون حشو الكلمات المفتاحية.
- تحديث `docs/CONTENT_GUIDELINES.md` لتوثيق معايير الجداول والروابط الداخلية والمصادر الخارجية والكلمات المفتاحية الدلالية للمقالات المستقبلية.
- الملفات المعدلة: المقالات الخمسة تحت `content/blog/articles/2026-12-18-*.md`، و`docs/CONTENT_GUIDELINES.md`.

## [2026-12-18] — إضافة الدفعة الأولى من مقالات تطوير المحتوى

- إضافة مقال تنظيم CSS باستخدام Cascade وSpecificity وCSS Variables: `content/blog/articles/2026-12-18-css-architecture-cascade-specificity-variables.md`.
- إضافة مقال تشخيص أخطاء JavaScript باستخدام Chrome DevTools: `content/blog/articles/2026-12-18-javascript-debugging-chrome-devtools-console-breakpoints.md`.
- إضافة مقال إدارة جلسات PHP والمصادقة والصلاحيات: `content/blog/articles/2026-12-18-php-sessions-authentication-authorization.md`.
- إضافة مقال تأمين WordPress وإدارة الحسابات والصلاحيات: `content/blog/articles/2026-12-18-wordpress-login-roles-hardening.md`.
- إضافة مقال إعداد Cloudflare WAF وRate Limiting: `content/blog/articles/2026-12-18-cloudflare-waf-rate-limiting-practical.md`.
- جميع المقالات مفعّلة للنشر (`draft: false`)، وتتضمن بيانات الكاتب والتصنيف والوصف والرابط الدائم والوسوم وروابط داخلية للمقالات ذات الصلة.
- أضيفت الملفات على فرع مستقل للمراجعة؛ لم تُدمج التغييرات في `main`.

## [2026-12-17] — إصلاح حركة شريط «آخر المقالات»

- تبسيط حركة الشريط لتعمل مباشرة عبر CSS دون الاعتماد على JavaScript لحساب عرض العناصر أو إنشاء نسخ إضافية وقت التشغيل.
- ضبط مسافة الحركة على نصف مسار الشريط، اعتماداً على مجموعتي المقالات المتطابقتين في قالب الصفحة الرئيسية، لضمان انتقال دائري متصل.
- إزالة تهيئة JavaScript السابقة التي كانت تعتمد على قياسات DOM وResizeObserver، ومنع إعداد تقليل الحركة من إيقاف الشريط نهائياً؛ يصبح أبطأ عند تفعيل الإعداد.
- إضافة اختبار انحدار يتحقق من وجود مجموعتي المقالات وقاعدة الحركة وعدم تعطيلها في إعداد تقليل الحركة.

## [2026-12-17] — تثبيت واعتماد مكتبات الموقع محلياً

- تقليص ملف Font Awesome في مخرجات الإنتاج إلى قواعد الأيقونات المستخدمة فعلياً، مع الاحتفاظ بخطوط الأيقونات والأنماط الأساسية وفحص عدم فقد أي أيقونة مطلوبة.
- تثبيت إصدارات PDF.js وPrettier وTerser وDecap CMS أثناء البناء ونسخها إلى `static/vendor/js/` لتُخدّم من نطاق الموقع بدلاً من CDN وقت زيارة المستخدم.
- توحيد إصدارات مكتبات Python المباشرة والانتقالية في `requirements-build.txt`.
- الإبقاء على إصدارات Hugo وPython وNode.js وLighthouse مثبتة داخل GitHub Actions.
- تحديث عارض PDF وأدوات تنسيق/تصغير الأكواد ولوحة الإدارة لاستخدام الملفات المحلية.
- إضافة تحقق بناء واختبارات تمنع فقدان ملفات المكتبات أو العودة إلى تحميلها من CDN.
- تصحيح مدقق Hugo ليتأكد من تحميل Font Awesome كورقة CSS عادية لا تعتمد على JavaScript.

## [2026-12-16] — توثيق إجراء إنشاء الكتب الرقمية وإضافة قوالب Hugo

- إضافة الدليل التشغيلي `docs/BOOK_AUTHORING_GUIDE.md` ليكون مرجعاً موحداً لإنشاء الكتب وإدارة الفصول والأغلفة وملفات PDF وربطها بقارئ PDF المضمّن.
- إضافة `archetypes/books.md` لإنشاء صفحة كتاب جديدة ببيانات Front Matter الابتدائية.
- إضافة `archetypes/book-chapters.md` لإنشاء فصل جديد ببياناته الأساسية.
- ربط الدليل من README وتحديث تعليمات المساهمة وخريطة المستودع وسجل الحالة والعمل.
- لا تغييرات على القوالب المنشورة أو قارئ PDF أو صفحة `/tools/pdf-viewer/`؛ هذا التغيير توثيقي ويضيف قوالب إنشاء محتوى فقط.

## [2026-12-16] — إظهار قارئ PDF عند الطلب وتوثيق الدمج والتحقق (PR #136)

- حصر تجربة القراءة في صفحة الكتاب `/books/seo-geo-foundations/`؛ لم تعد صفحة `/tools/pdf-viewer/` هدفاً لهذا التغيير.
- إبقاء زر «تنزيل PDF» الوحيد في رأس صفحة الكتاب وفق بيانات `allow_download`، مع زر مستقل «اقرأ الكتاب» لفتح القارئ.
- إخفاء حاوية القارئ افتراضياً باستخدام `hidden` وقاعدة CSS صريحة؛ لا يبدأ تحميل PDF.js أو ملف PDF قبل ضغط «اقرأ الكتاب».
- ربط القارئ بملف الكتاب المحلي `/books/pdf/book-01-seo-geo-2027.pdf`، مع الإبقاء على التنقل بين الصفحات والتكبير والتصغير.
- إزالة رابط التنزيل المكرر من عنوان القارئ وروابط التنزيل المباشرة من رسائل fallback وnoscript؛ وإصلاح حالة إعادة المحاولة بعد فشل التحميل أو العرض.
- الملفات الأساسية: `layouts/books/single.html` و`assets/js/book-reader.js` و`assets/css/books.css`.
- دُمج PR #136 إلى `main` باستخدام Squash Merge؛ commit الدمج: `b5b02bbbcba008f0581f9a26c63dff413d1e6f5e`.
- فحوص PR وSite Quality بعد الدمج نجحت. في workflow رقم 966 (run `49707359769`): نجح بناء Hugo والتحقق ورفع Pages artifact، ونجحت خطوة `Publish site`، لكن فشل اختبار HTTP اللاحق `Smoke-test published admin routes`. لذلك لا يُسجل هذا التشغيل كنجاح كامل لنشر Pages، ويلزم تشخيص فشل smoke test وإعادة التحقق.
- روابط المتابعة: [PR #136](https://github.com/gpldroid/dev-v2/pull/136) · [Workflow run 966](https://github.com/gpldroid/dev-v2/actions/runs/49707359769) · [Site Quality](https://github.com/gpldroid/dev-v2/actions/runs/49707359876).

## [2026-12-14] — إصلاح تطبيع YAML لصور المقالات

- إصلاح مولّد أغلفة المقالات بحيث يستبدل قيمة `images` كاملة، بما فيها عناصر القائمة متعددة الأسطر، بدلاً من ترك عناصر قديمة بعد تحويل المفتاح إلى مصفوفة inline.
- معالجة سبب فشل Hugo Build بعد دمج صفحة 404؛ الخطأ كان في Front Matter لمقال موجود، وليس في قالب 404.
- لا يتغير محتوى المقال أو مساره؛ يتغير فقط منطق توليد بيانات صورة الغلاف.

## [2026-12-14] — توحيد صفحة 404 وتوسيع فحوص النشر

- استبدال صفحة 404 الثابتة المنسوخة يدوياً بقالب Hugo في `layouts/404.html` يرث `baseof.html`، ويستخدم Header وFooter والتنقل والقائمة السفلية وملفات الأصول المشتركة.
- إزالة مصدر التعارض `static/404.html` حتى لا يطغى على قالب Hugo.
- ضبط صفحة 404 على `noindex,nofollow` وعدم إنشاء canonical لها.
- توسيع فاحص مخرجات Hugo للتحقق من أن صفحة 404 تحتوي على عناصر الموقع المشتركة.
- إضافة فحص HTTP بعد النشر لمحتوى صفحة 404 المخصصة.
- تحديث README وحالة المشروع والسياق التقني وخريطة المستودع وسجل العمل وتقرير التدقيق.
- لم تتغير إعدادات Decap CMS أو محتوى الموقع أو المسارات العامة أو إعدادات DNS.

## [2026-12-14] — توثيق تفعيل Decap CMS وتحديث أدلة المشروع

- أكد مالك الموقع نجاح تسجيل الدخول إلى Decap Turbo وتجربة تعديل مقال وحفظه.
- توثيق Config path الصحيح في Turbo: `static/admin/config.yml`.
- توحيد وصف Site ID والمستودع والفرع مع إعداد `static/admin/config.yml`.
- إزالة تعليمات Sveltia CMS وSupabase Auth وGitHub PAT القديمة من أدلة التشغيل والمساهمة.
- تحديث حالة المشروع وسجل العمل والسياق التقني وخريطة المستودع لتصف البنية الحالية.
- توضيح أن GitHub Pages هو مسار النشر، وأن نجاح CI لا يغني عن اختبار CMS والحفظ الفعلي.

## [2026-12-14] — إزالة إعدادات Cloudflare من المشروع

- حذف `wrangler.jsonc` ووثيقة نشر Worker الأمنية القديمة؛ يعتمد المشروع على GitHub Pages فقط.
- إبقاء المقالات والأدلة التعليمية التي تتناول Cloudflare كمحتوى تحريري، دون أي اعتماد تشغيلي عليها.

## [2026-12-14] — ترحيل لوحة الإدارة إلى Decap CMS

- استبدال لوحة Supabase القديمة بـDecap CMS 3.19.0 في /admin/.
- إعداد GitHub Turbo backend وEditorial Workflow للمراجعة عبر Pull Requests.
- إضافة مجموعات المقالات والأدلة والخدمات والمنصات والصفحات والأدوات وفهارس الأقسام.
- توجيه الوسائط الجديدة إلى static/uploads/ مع public path /uploads/.
- تحديث README والتوثيق وفحوص Hugo وGitHub Actions.
- إزالة ملفات واجهة الإدارة القديمة ومولد الإحصاءات وملفات migrations الخاصة باللوحة من فرع التنفيذ.
- إدخال Site ID المقدم في إعداد Turbo؛ يبقى التحقق من ربطه وإعداد Admin URLs واختبار الدخول خطوة تشغيلية.
- لم تُحذف أو تُعدّل بيانات مشروع Supabase الحي.

## [2026-12-14] — تأمين عودة GitHub OAuth عبر PKCE

- تحويل Supabase Auth من التدفق الضمني الذي يعيد رموز الجلسة داخل URL fragment إلى Authorization Code مع PKCE.
- الإبقاء على `detectSessionInUrl` لاستبدال رمز التفويض بجلسة Supabase تلقائياً عند العودة إلى `/admin`.
- تحديث نسخة ملف JavaScript لتجاوز ذاكرة التخزين المؤقت، وإضافة فحص CI يمنع الرجوع إلى التدفق الضمني.

## [2026-12-14] — تحديث شريط التنقل السفلي

- استبدال عنصر «تواصل» في شريط التنقل السريع بأيقونة «الأدوات» وربطها بصفحة `/tools/`.

## [2026-12-14] — تحديث اختبارات مسار لوحة الإدارة

- تعديل مدقق مخرجات Hugo ليتحقق من واجهة تسجيل الدخول في `/admin`، ويتأكد من أن `/admin/portal.html` يحوّل إلى المسار الرسمي.
- تحديث اختبارات النشر الحي لتفحص المسار الموحد وعنوان رجوع GitHub OAuth.

## [2026-12-14] — توحيد مسار لوحة الإدارة والتحقق من إعداد Supabase

- اعتماد `https://larache.xyz/admin` مساراً رسمياً وحيداً للوحة الإدارة.
- نقل واجهة الدخول إلى `static/admin/index.html` وتحويل `static/admin/portal.html` القديم إلى المسار الرسمي.
- تعديل GitHub OAuth callback داخل التطبيق ليعود إلى `/admin`.
- تحديث دليل إعداد لوحة الإدارة لمسار الدخول وإعادة التوجيه الجديد.
- مراجعة إعداد Supabase المنشور وملفات migrations وRLS؛ يلزم فحص حالة المشروع وإعدادات Authentication/Redirect URLs من لوحة Supabase للتأكيد النهائي.

## [2026-12-14] — ربط اسم الكاتب وتثبيت متطلبات توثيق المحتوى

- ربط اسم الكاتب الظاهر في صفحات المقالات والصفحات برابط داخلي إلى الصفحة الرئيسية باستخدام Hugo `relURL`.
- اعتماد اسم صاحب الموقع «عماد الدين لمراني» كاسم افتراضي للصفحات التي لا تحتوي على `authors` في Front Matter، مع احترام اسم الكاتب المحدد في المحتوى.
- إضافة شرط إلزامي لتحديث `CHANGELOG.md` في كل Pull Request يضيف أو يعدّل مقالاً أو صفحة تحريرية.
- إضافة `docs/CONTENT_GUIDELINES.md` وتحديث `CONTRIBUTING.md` لتوثيق متطلبات الكاتب والروابط وسجل التغييرات.

## [2026-12-13] — إزالة فهرس محتويات المقالات (TOC)

- إزالة صندوق «محتويات المقال» من قالب صفحات المقالات.
- حذف مولّد TOC من JavaScript وأنماطه من CSS وإعداد Table of Contents من Hugo.
- تعديل فحوص Hugo للتحقق من عدم ظهور صندوق TOC أو شيفرته في الصفحات المنشورة.
- إزالة اختبارات النشر الحي الخاصة بـTOC؛ لا تغيير على بنية المقالات أو عناوينها أو روابطها.

## [2026-12-12] — إصلاح فهرس المقالات والخط والقائمة العلوية (PR #87، منشور)

- دمج التغييرات إلى `main` بالالتزام `d70c01b21412aa9715f3ee71838c7e0b77bb5973`.
- اجتياز Site Quality وHugo/SEO validation وLighthouse وDeployment smoke tests.
- GitHub Pages: https://larache.xyz/.

## [2026-12-12] — تفاصيل التنفيذ

- إصلاح TOC للمقالات التي تستخدم عناوين HTML خام، مع توليد روابط وعناوين IDs عربية فريدة من H2/H3.
- تفعيل إعداد Hugo Table of Contents لعناوين Markdown مع إبقاء التوليد من DOM لتغطية المقالات القديمة.
- منع تبديل خط Tajawal بعد بدء عرض الصفحة باستخدام stylesheet عادي وfont-display=optional بدلاً من media=print والتفعيل المتأخر.
- تحويل «تصنيف الأدوات» إلى قائمة منبثقة ديناميكية تضم الأدوات المنشورة حسب SEO والمطورين وBlogger.
- تجميع الخدمات والمنصات وطريقة العمل والأسعار داخل قائمة «الخدمات» على الحاسوب والهاتف.
- إصلاح فحص مراجع اسم الشعار القديم في ملفات legacy فقط عبر ربطه بأصل العلامة الحالي؛ لم يتغير ملف الشعار أو مساره.
- تحديث فحوص البناء والتوثيق وخطة استكمال العمل.
- لا تغيير على المسارات العامة أو AdSense أو Search Console أو Analytics أو Supabase/RLS أو إعدادات النشر.

---

## [2026-12-11] — تحسين التفاعل ومكتبة المقالات

- إضافة أيقونة Facebook ورابط الملف الشخصي مع الحفاظ على اللون الأزرق الأصلي للعلامة.
- إضافة أزرار Scroll to Top وScroll to Bottom مع دعم الهاتف وإمكانية الوصول.
- تقسيم أرشيف المقالات إلى 8 مقالات لكل صفحة وإضافة زر «تحميل المزيد» بتحميل تدريجي دون إعادة تحميل الصفحة.
- إضافة مكوّن Hugo مشترك لبطاقات المقالات.

## [2026-12-11] — تنظيم المستودع وتوحيد مصادر الملفات

- تجميع صفحات HTML القديمة وملفات الجذر العامة تحت `legacy/` مع الاحتفاظ بها كمرجع regression دون نشرها مباشرة.
- نقل `llms.txt` إلى `static/llms.txt` ليُضمّن في مخرجات Hugo.
- نقل إعداد Sveltia CMS غير النشط إلى `docs/archive/` ومنعه من الظهور ضمن ملفات الإنتاج.
- تحديث فاحصي Hugo والجودة لقراءة المرجع التاريخي والتحقق من مسارات النشر الحالية.
- تحديث خريطة بنية المستودع والسياق التقني وخطة الترحيل.

# سجل التغييرات — Larache Web Dev

## [2026-12-11] — تحسين موثوقية لوحة الإدارة والإحصاءات

- فصل خطأ قراءة عضوية Supabase عن حالة الحساب غير المسجل؛ لا تُنهى الجلسة بسبب عطل شبكة أو قاعدة بيانات.
- إصلاح ترتيب تسجيل نشاط الدخول وإعادة تحميل سجل النشاط بعد حفظه.
- استبدال أعداد المقالات والأقسام الثابتة بإحصاءات تُولّد من ملفات Markdown عند البناء.
- إضافة تحقق CI من ملف الإحصاءات وبنية القيم قبل النشر.
- توثيق حدود محرر المحتوى: التحرير حالياً عبر GitHub؛ لم تتم إضافة PAT أو سر OAuth إلى الواجهة.


## [2026-12-11] — توحيد نقطة دخول لوحة الإدارة

- جعل `/admin/` و`/admin/index.html` يحوّلان تلقائياً إلى `/admin/portal.html`؛ بوابة Supabase هي شاشة الدخول الوحيدة.
- إزالة Sveltia CMS من نقطة الدخول العامة حتى لا تظهر شاشة تطلب لصق GitHub Access Token.
- استبدال رابط CMS داخل البوابة برابط مباشر إلى مجلد المحتوى في GitHub.
- تحديث فحوص Hugo وGitHub Pages للتحقق من التحويل ومنع عودة نقطة الدخول القديمة.
- تحديث README ودليل الإدارة وحالة المشروع لتوثيق تدفق الدخول الموحد.
- إدارة المحتوى حالياً تتم عبر GitHub بعد تسجيل الدخول المعتاد إلى GitHub؛ لا يتم إدخال PAT في موقع Larache.

## [2026-12-11] — ترحيل Hugo وبوابة الإدارة ونشر GitHub Pages

- ترحيل بنية الموقع إلى Hugo مع الإبقاء على المقالات الـ47 والمسارات العامة القديمة المنتهية بـ `.html`.
- إضافة بوابة إدارة عربية على `/admin/portal.html` تعتمد Supabase Auth وعضوية `admin_members` وسجل `admin_activity`.
- إضافة workflow لبناء Hugo ورفع GitHub Pages artifact ونشره عند push إلى `main`.
- إصلاح workflow لنسخ `static/admin/` إلى `public/admin/` بعد بناء Hugo.
- إزالة تكامل Cloudflare التشغيلي وملفات Worker والنشر والفحوص المرتبطة به؛ بقيت المقالات التعليمية فقط.
- إضافة فحوص بناء وفحص HTTP بعد النشر لمسارات الإدارة.
- مراجعة Supabase وتشديد صلاحيات جداول الإدارة وإزالة صلاحيات anon/PUBLIC غير المطلوبة.
- تقييد تنفيذ دالة `public.rls_auto_enable()` عن أدوار API.
- بقي تنبيه Leaked Password Protection غير المفعّل في إعدادات Supabase.

## [2026-12-10] — محتوى وتحسينات الموقع

- إضافة محتوى تقني جديد وتحسين بيانات SEO وOpen Graph وJSON-LD وsitemap.
- توحيد الهوية البصرية والخطوط والتنقل وتجربة الهاتف.
- أرشفة التجارب غير المنشورة في `docs/demos/`.

## ملاحظات

- راجع `docs/PROJECT_STATUS.md` للحالة الحالية.
- لا يعني ذكر تقنية في مقال أو دليل أنها جزء من البنية التشغيلية الحالية.


## [2026-12-11] — استعادة ألوان أيقونات التواصل الأصلية

- تثبيت ألوان Facebook وWhatsApp وGitHub والبريد الإلكتروني في Footer حتى في حال Hover وFocus.
- إزالة تأثيرات التوهج والظل الذهبية عن أيقونات التواصل فقط مع الإبقاء على هوية الموقع العامة.


## [2026-12-11] — تصحيح موضع أزرار التمرير وأيقونات Footer

- نقل أزرار الانتقال لأعلى/أسفل إلى الجانب المقابل لزر WhatsApp العائم.
- حذف أيقونة WhatsApp من مجموعة التواصل في التذييل.
- تثبيت ألوان Facebook الأزرق وGitHub الأبيض والبريد الأحمر على الأيقونات نفسها، ومنع وراثة تعبئة النص الذهبية.


## [2026-12-11] — مركز أدوات الويب وتصحيح Hover Facebook

- إضافة مركز أدوات `/tools/` مع بحث وتصنيفات SEO والمطورين وBlogger.
- إضافة 12 أداة تعمل محلياً في المتصفح.
- إضافة روابط مركز الأدوات إلى التنقل الرئيسي والهاتف.
- تغيير Hover/Focus لأيقونة Facebook إلى الذهبي مع إبقاء الأزرق في الحالة العادية.


## [2026-12-11] — تبسيط الصفحة الرئيسية

- إزالة شريط الخطوات وقسم «طريقة العمل» وكتلة الدعوة للتواصل من الصفحة الرئيسية حسب طلب المستخدم.
- الإبقاء على صفحات طريقة العمل والأسعار والتواصل مستقلة ومتاحة عبر روابط الموقع.


## [2026-12-11] — تحسين محركات مركز الأدوات وتجربة الاستخدام

- استبدال تصغير JavaScript القائم على Regex بمحرك Terser لتجنب إفساد السلاسل النصية والتعابير والقوالب البرمجية.
- اعتماد Prettier 3 لتنسيق HTML وCSS وJavaScript عند الطلب.
- إضافة تنزيل النتائج مع النسخ، وحجم المخرجات، وحالات تنفيذ واضحة.
- تحسين قابلية الوصول والتركيز ولوحة الأدوات على الهاتف والشاشات الصغيرة.
- الإبقاء على المعالجة داخل المتصفح؛ لا يتم رفع الأكواد إلى خادم. تُحمّل مكتبات التنسيق عند الحاجة من jsDelivr.
- تبسيط الصفحة الرئيسية بإزالة شريط الخطوات وقسم طريقة العمل وكتلة التواصل فقط، مع إبقاء الصفحات المستقلة والأقسام الأخرى ومساحة AdSense.
- تحديث README وحالة المشروع وخريطة المستودع وسجل العمل.


## [2026-12-11] — النشر والتحقق الحي لمركز الأدوات والصفحة الرئيسية

- دمج PR #69 لتحسين أدوات Prettier/Terser والواجهة وتبسيط الصفحة الرئيسية.
- إضافة اختبارات HTTP بعد النشر لمركز `/tools/` وجميع صفحات الأدوات الاثنتي عشرة، والتحقق من بقاء AdSense ومكتبة المقالات وإزالة الكتل المطلوبة من الصفحة الرئيسية عبر PR #70 و#71 و#72.
- نجاح بناء Hugo وفحوص SEO والمسارات، ونشر GitHub Pages، وجميع اختبارات HTTP الحية في run `48893493132`.
- commit النهائي للتغييرات: `809bb02a2a86dd59a471f4d96e1297aaff4dcb9d`.


## [2026-12-11] — توسيع مركز الأدوات إلى 17 أداة

- إضافة مولّد Open Graph وTwitter Cards لإنشاء وسوم المشاركة الاجتماعية.
- إضافة مولّد `.htaccess` لقواعد HTTPS والنطاق الأساسي وCache على Apache.
- إضافة محوّل JSON ↔ CSV مع دعم الحقول المقتبسة والأسطر الجديدة.
- إضافة مولّد FAQ Schema بصيغة JSON-LD.
- إضافة فاحص كثافة الكلمات المفتاحية للنصوص العربية والإنجليزية.
- توسيع البحث والبطاقات وفحوص بناء Hugo واختبارات HTTP بعد النشر لتشمل الأدوات الجديدة.


## [2026-12-11] — نشر الأدوات السبعة عشر والتحقق الحي

- دمج PR #74 وإضافة خمس أدوات جديدة ليصبح مركز `/tools/` مكوناً من 17 أداة مستقلة.
- نجح Hugo build والتحقق من المسارات السبعة عشر وSEO وفحوص JavaScript.
- نجح نشر GitHub Pages واختبارات HTTP الحية لجميع صفحات الأدوات الـ17 والصفحة الرئيسية وعلامة AdSense ومكتبة المقالات في run `48893942344`.
- commit النشر: `72d28e3062d8241313c5db54d0d8a2ad86d5110c`.


## تجربة اكتشاف المقالات وأغلفة الأدوات — 2026-12-11

- استبدال زر مكتبة المقالات العام بسحابة تصنيفات تفاعلية تربط مباشرة بأرشيف المقالات مع فلترة قابلة للمشاركة عبر query string.
- إضافة «قد يعجبك» و«ذات صلة» أسفل صفحات المقالات، بأربع بطاقات أولية لكل قسم وزر مستقل يكشف أربع بطاقات أخرى في كل مرة.
- اختيار «ذات صلة» بمطابقة التصنيفات المشتركة مباشرة، مع قائمة احتياطية من المقالات الأحدث عند غياب المطابقة؛ «قد يعجبك» تستبعد المقال الحالي وقائمة ذات الصلة.
- إنشاء 17 رسماً توضيحياً SVG مستقلاً بأبعاد 1200×675، لكل أداة غلافها الخاص داخل صفحة الأداة.
- إضافة أنماط responsive وتحسينات وصول وتحميل صور محسّن.
- توسيع فحوص Hugo والنشر الحي للتحقق من سحابة التصنيفات، أقسام التوصية، أزرار تحميل المزيد، وملفات الأغلفة السبعة عشر.
- لا تغيير على مسارات المقالات أو إعدادات Supabase/RLS أو AdSense أو Search Console أو Analytics.


## نتيجة دمج ونشر تحسينات المقالات وأغلفة الأدوات — PR #76

- دُمج PR #76 في `main` بالالتزام `4a8404595c80485b9291c81b98c3b1ade538edc3`.
- نجح فحص Site Quality رقم `48896864680`، وبناء Hugo والتحقق من المخرجات ونشر GitHub Pages واختبارات HTTP الحية في run `48896864588`.
- تحققت اختبارات النشر من سحابة التصنيفات على الصفحة الرئيسية، واختفاء زر مكتبة المقالات القديم، وظهور قسمي «قد يعجبك» و«ذات صلة» وأزرار التحميل، وإتاحة جميع الأغلفة الـ17.
- رابط المقال الذي اختُبر بعد النشر: `/blog/articles/planning-business-website.html`.
- النتيجة: التغييرات منشورة على `https://larache.xyz/`، وأغلفة الأدوات متاحة تحت `/assets/images/tools/`.


## [2026-12-16] — تحسين فحص Lighthouse وأداء الصفحة الرئيسية

- تصحيح فاحص الوصول ليتجاهل روابط الصور الزخرفية المعلّمة صراحةً `aria-hidden="true"` أو `tabindex="-1"`؛ مع استمرار فحص الروابط التفاعلية الفعلية.
- إزالة تحميل CSS الخاص بمكتبة الكتب من الصفحة الرئيسية؛ يظل محمّلاً في صفحات الكتب فقط.
- إزالة preload المكرر لملف Font Awesome؛ يبقى تحميله غير حاجب عبر آلية stylesheet المؤجلة الحالية.
- تشغيل فحص Lighthouse للهاتف وسطح المكتب ضمن PR #144: Mobile Performance 67، Accessibility 96، Best Practices 100، SEO 100؛ Desktop Performance 95، Accessibility 96، Best Practices 100، SEO 100.
- هذه نتائج نسخة البناء التجريبية، وليست تأكيداً لنتيجة النطاق الحي أو اكتمال النشر.


## [2026-12-16] — تحسين أحجام أغلفة المقالات

- توليد نسخ WebP متجاوبة بعروض 480px و768px إلى جانب النسخة الأصلية 1200×675.
- إضافة `srcset` و`sizes` لقوالب أغلفة المقالات والبطاقات، بما يسمح للمتصفح باختيار حجم الصورة الملائم للشاشة وكثافة البكسل.
- توسيع فحص Hugo للتحقق من وجود نسخ الصور المتجاوبة وظهور `srcset` في الصفحة الرئيسية.
- لا تغيير على صور التصميم الأصلية أو عناوين المقالات أو الروابط الدائمة أو ترتيب البطاقات.


## [2026-12-16] — تصغير CSS في مخرجات Hugo

- إضافة خطوة تصغير لملفات CSS التابعة للموقع في `public/assets/css/` باستخدام `rcssmin` بإصدار مثبت.
- تنفيذ التصغير بعد بناء Hugo وقبل اختبارات الوصول وLighthouse ورفع GitHub Pages artifact، بحيث تستخدم المعاينة والنشر الملفات نفسها.
- إبقاء CSS الخاص بالمورّدين خارج التصغير، وعدم تعديل ملفات التصميم المصدرية أو قواعد CSS نفسها.


## [2026-12-16] — تأجيل تنفيذ AdSense خارج المسار الحرج

- الإبقاء على إعداد AdSense ومعرّف الناشر كما هما، مع نقل تحميل مكتبة الإعلانات إلى ما بعد حدث `load` وتأخير تنفيذها ثلاث ثوانٍ.
- الهدف تقليل مهام JavaScript الخارجية التي تحجب الخيط الرئيسي أثناء القياس الأولي على الهاتف؛ لا يتم حذف AdSense أو تغيير حساب الناشر.
- إضافة فحص بناء يضمن بقاء إعداد AdSense المؤجل وعدم عودة تحميله المباشر في `<head>`.


## [2026-12-18] — فحوص البناء والنشر وتنظيم التوثيق

- التحقق من نجاح بناء Hugo ونشر GitHub Pages وفحوص HTTP بعد النشر على commit `afa55f2`.
- التحقق من نجاح Site Quality وإنشاء الإصدار.
- توثيق نتائج Lighthouse للهاتف وسطح المكتب في `docs/PROJECT_STATUS.md`.
- إصلاح فواصل الأسطر الحرفية في قسم أغلفة المقالات في README وتحديث حالة النشر.
- تصحيح توثيق مكتبات Prettier وTerser لتوضيح أنها تُخدّم محلياً من `/vendor/js/` وليست CDN.

## [2026-12-18] — إصلاح فحص إمكانية الوصول لقوائم المقالات

- تحويل قوائم المهام Markdown غير المكتملة `- [ ]` في المقالات الخمسة الجديدة إلى قوائم نقطية عادية؛ إذ كان Hugo يحولها إلى عناصر `input type="checkbox"` بلا تسميات برمجية.
- الإبقاء على محتوى نقاط المراجعة كما هو، مع إزالة عناصر النماذج غير الضرورية من HTML الناتج.
- إعادة تشغيل فحوص CI للتحقق من زوال مخالفات إمكانية الوصول قبل اعتماد طلب الدمج.


## [2026-12-21] — الدفعة الثانية وتحسين جداول المقالات

- إضافة أربعة أدلة جديدة في الذكاء الاصطناعي والتسويق الرقمي: A2A، وAgentic AI Control Plane، وRetail Media Incrementality، وFirst-Party Data.
- إضافة أربعة مخططات SVG تعليمية أصلية وجداول ومراجع موثوقة وروابط داخلية.
- تحسين قابلية قراءة جداول المقالات على الهواتف بخلفية بيضاء ونص شبه أسود وترويسات وفواصل متباينة وتمرير أفقي داخل الجدول.
- عزل التنسيق داخل متن المقالات فقط؛ لا تغيير في HTML أو JavaScript أو وظائف الصفحات الأخرى.
- توسيع فحوص CI لقياس Lighthouse Mobile لعشر صفحات مقالات حديثة، وإضافة Smoke Tests للمقالات الأربعة الجديدة.
