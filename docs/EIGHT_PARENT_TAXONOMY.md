# بنية الأقسام والتصنيفات التحريرية — 8 أقسام رئيسية

**الحالة:** إعادة التنظيم على فرع `taxonomy/eight-sections-execution`.
**قاعدة الإسناد:** عنوان المقال لتحديد القسم والتصنيف الفرعي؛ الوسوم تبقى بيانات مستقلة ولا تحدد القسم.
**المقالات:** 243 مقالاً تحريرياً في الأقسام الأربعة الحالية، ومنها 40 درساً في سلسلة Python.

| القسم المعتمد | slug الحالي المحفوظ | التصنيفات الفرعية |
|---|---|---|
| البرمجة | `programming` (جديد) | Programming، Python |
| تطوير الويب | `web-development` | Frontend، Backend |
| أدوات المطورين | `developer-tools` | DevTools، Testing، CI/CD |
| الأمن السيبراني | `web-security` | App Security، Authentication، Privacy |
| البنية التحتية | `hosting-infrastructure` | DNS، Hosting، Cloudflare، HTTPS، Performance |
| إدارة المحتوى | `content-management` | WordPress، Blogger، Content |
| الذكاء الاصطناعي | `artificial-intelligence` | AI Agents، LLMs، RAG، AI Automation، AI Security، AI Evaluation |
| SEO والتسويق الرقمي | `digital-marketing` | SEO، Analytics، Marketing، E-commerce، Content Strategy |

## الحفاظ على الروابط

- احتُفظ بالـ slugs الحالية للأقسام الستة القديمة؛ أضيف slug جديد لقسم البرمجة.
- نُقل تصنيفا Programming وPython إلى قسم البرمجة، مع تحويل مساراتهما القديمة عبر aliases.
- لا تتغير روابط المقالات أو ملفات Front Matter الخاصة بها.
- صفحات الأقسام والتصنيفات الفرعية هي التي تعرض شجرة التصنيف؛ لا تُحوّل الوسوم إلى مستويات داخل الشجرة.

## آلية التنفيذ

يقرأ المولّد عناوين المقالات وينشئ `data/article_taxonomy.json` وروابط المقالات ذات الصلة. ويجمع الوسوم التاريخية لتوليد تحويلات noindex تحافظ على عناوينها القديمة، دون استعمالها لإسناد القسم. يجب تشغيل بناء Hugo واختبارات التحقق قبل الدمج.
