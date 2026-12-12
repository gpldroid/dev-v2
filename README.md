# Larache Web Dev

الموقع الرسمي: <https://larache.xyz/>  
المستودع: <https://github.com/gpldroid/dev-v2>

موقع عربي ثابت متعدد الصفحات، انتقل إلى **Hugo** مع الحفاظ على المسارات العامة القديمة، ويُنشر عبر **GitHub Pages** من الفرع `main`. واجهة الموقع عربية RTL، ومحتوى الموقع محفوظ في ملفات Markdown، بينما ملفات الواجهة والأصول الثابتة في `static/` و`assets/`.

> **الحالة التشغيلية:** مركز الأدوات `/tools/` مدمج في `main` عبر PR #66، ويشمل 12 أداة مستقلة. آخر نشر موثق بعد الدمج (11 ديسمبر 2026) نجح عبر GitHub Actions run `48892051612`. تم دمج تحسينات محرك الأدوات وتبسيط الصفحة الرئيسية عبر PR #69، ثم أُضيفت خمس أدوات أخرى عبر PR #74 ليصبح المركز 17 أداة. نجح نشر GitHub Pages run `48893942344` على commit `72d28e3062d8241313c5db54d0d8a2ad86d5110c`، واكتملت اختبارات الوصول الحي لجميع المسارات السبعة عشر والصفحة الرئيسية.

## البنية الحالية


- `hugo.toml`: إعداد Hugo و`baseURL = https://larache.xyz/`.
- `content/`: محتوى Hugo المنظم إلى مقالات وأدلة وخدمات ومنصات وصفحات.
- `layouts/`: قوالب العرض.
- `assets/`: الأصول التي يعالجها Hugo.
- `static/`: ملفات ثابتة تُنسخ إلى جذر الموقع المنشور، بما فيها `llms.txt` وملفات الإدارة.
- `legacy/`: نسخ HTML القديمة وملفات الجذر العامة؛ لا تُنشر مباشرة، وتُستخدم كمرجع لاختبار الحفاظ على المسارات.
- `static/admin/`: واجهة الإدارة وإعداد Supabase؛ إحصاءات المحتوى تُولّد داخل Pages artifact من ملفات Markdown الحالية.
- `supabase/migrations/`: مخطط قاعدة بيانات بوابة الإدارة وسياسات RLS.
- `.github/workflows/hugo-build.yml`: بناء Hugo والتحقق ورفع artifact ونشر Pages.
- `.github/workflows/site-quality.yml`: فحوص جودة الموقع وملفات الإدارة.
- `.github/scripts/validate_hugo_output.py`: التحقق من المسارات القديمة وHTML وcanonical والروابط وsitemap.
- `docs/ADMIN_SETUP.md`: خطوات إعداد واستخدام بوابة الإدارة.
- `docs/PROJECT_STATUS.md`: الحالة الحالية وما اكتمل وما بقي.
- `docs/WORKLOG.md`: سجل زمني للعمل والقرارات والتحقق.
- `docs/PROJECT_CONTEXT.md`: السياق التقني التفصيلي.
- `docs/REPOSITORY_STRUCTURE.md`: خريطة المجلدات ومسؤولية كل جزء.
- `docs/archive/`: ملفات إعداد قديمة غير نشطة محفوظة للرجوع فقط.


## التنقل وتجربة القراءة

- القائمة العلوية تحتوي على قائمة منبثقة ديناميكية لتصنيف الأدوات (SEO، المطورون، Blogger) مستمدة من صفحات `content/tools/` المنشورة.
- قائمة «الخدمات» تجمع صفحات الخدمات والمنصات وطريقة العمل والأسعار.
- قائمة الهاتف تستخدم القوائم القابلة للفتح نفسها مع دعم لوحة المفاتيح واللمس.
- فهرس المقالات يُبنى من عناوين H2/H3 الفعلية في HTML حتى المقالات القديمة المكتوبة بعناوين HTML خام.
- خط Tajawal يُحمّل كـstylesheet عادي مع `font-display=optional` لتجنب تبديل الخط بعد ظهور النص.

## التنقل وتجربة القراءة

- القائمة العلوية تحتوي على قائمة منبثقة ديناميكية لتصنيف الأدوات (SEO، المطورون، Blogger) مستمدة من صفحات `content/tools/` المنشورة.
- قائمة «الخدمات» تجمع صفحات الخدمات والمنصات وطريقة العمل والأسعار.
- قائمة الهاتف تستخدم القوائم القابلة للفتح نفسها مع دعم لوحة المفاتيح واللمس.
- فهرس المقالات يُبنى من عناوين H2/H3 الفعلية في HTML حتى المقالات القديمة المكتوبة بعناوين HTML خام.
- خط Tajawal يُحمّل كـstylesheet عادي مع `font-display=optional` لتجنب تبديل الخط بعد ظهور النص.

## مركز أدوات الويب

المسار: <https://larache.xyz/tools/>. يحتوي حالياً على 17 أداة SEO وتطوير وBlogger: Meta Generator، SERP Preview، Robots.txt، Sitemap XML Validator، Schema JSON-LD، JSON Formatter، HTML Formatter، CSS Formatter، JavaScript Minifier، Word/Character Counter، SEO Slug، وBlogger HTML Cleaner، Open Graph/Twitter Cards، .htaccess Generator، JSON ↔ CSV Converter، FAQ Schema Generator، وKeyword Density Checker.

تنسيق HTML/CSS/JavaScript يستخدم Prettier 3، وتصغير JavaScript يستخدم Terser. تُحمّل المكتبات عند الحاجة من jsDelivr؛ المدخلات والأكواد لا تُرسل إلى API أو خادم معالجة. يتطلب أول تحميل للمكتبة اتصالاً بالإنترنت. يمكن نسخ النتائج أو تنزيلها كملفات.

لإضافة أداة: أنشئ صفحة ضمن `content/tools/`، أضف إعدادها إلى `assets/js/tools.js` وبطاقة إلى مركز الأدوات، وحدّث فحوص المسارات وSEO والتوثيق.

## لوحة الإدارة

توجد نقطة دخول واحدة معتمدة للإدارة:

- `/admin/` و`/admin/index.html` يحوّلان تلقائياً إلى `/admin/portal.html`.
- `/admin/portal.html` هي شاشة الدخول الوحيدة، وتعتمد Supabase Auth وتتحقق من عضوية المستخدم في `admin_members` وتعرض سجل `admin_activity`.
- أُزيلت نقطة دخول Sveltia التي كانت تطلب لصق GitHub Access Token من مسار الإدارة؛ لا ينبغي أن تظهر شاشة token عند فتح `/admin/`.

إدارة ملفات المحتوى تتم من مستودع GitHub بعد تسجيل الدخول إلى GitHub بالطريقة المعتادة. لا يُطلب من المستخدم لصق GitHub token في واجهة الموقع.

## تشغيل محلي

المتطلبات: Git وHugo Extended (النسخة الحديثة) وPython 3، وNode.js لفحص JavaScript.

```bash
git clone https://github.com/gpldroid/dev-v2.git
cd dev-v2
hugo server
```

لإنشاء نسخة إنتاج محلية:

```bash
hugo --minify --destination public
mkdir -p public/admin
cp -a static/admin/. public/admin/
python3 .github/scripts/generate_admin_stats.py
python .github/scripts/validate_hugo_output.py
python .github/scripts/validate_site.py
```

يمكن أيضاً تشغيل خادم ملفات محلي بعد البناء:

```bash
python3 -m http.server 8000 --directory public
```

ثم افتح <http://localhost:8000/>.

## الفحوصات

```bash
python .github/scripts/validate_hugo_output.py
node --check static/admin/portal.js
node --check static/admin/supabase-config.js
``

راجع أيضاً نتائج GitHub Actions، ولا تعتبر نجاح بناء Hugo وحده إثباتاً لعمل تسجيل الدخول أو توفر المسارات على النطاق الحي.

## النشر وسير العمل

1. أنشئ فرعاً مستقلاً من `main`.
2. نفّذ تغييراً محدوداً ووثّق ما تغير.
3. شغّل فحوص Hugo وJavaScript المناسبة.
4. افتح Pull Request إلى `main`.
5. راجع CI ثم ادمج بعد نجاح الفحوص.
6. تحقق من تشغيل GitHub Pages deployment.
7. اختبر المسارات الحية المتأثرة، بما فيها المسارات القديمة وروابط الإدارة.
8. حدّث `CHANGELOG.md` وملفات الحالة وسجل العمل.

لا تدفع مباشرة إلى `main` في التغييرات الاعتيادية. لا تُجرِ تغييرات DNS أو إعدادات النطاق دون تشخيص واضح وطلب/موافقة مناسبة.


## نتيجة دمج ونشر تحسينات المقالات وأغلفة الأدوات — PR #76

- دُمج PR #76 في `main` بالالتزام `4a8404595c80485b9291c81b98c3b1ade538edc3`.
- نجح فحص Site Quality رقم `48896864680`، وبناء Hugo والتحقق من المخرجات ونشر GitHub Pages واختبارات HTTP الحية في run `48896864588`.
- تحققت اختبارات النشر من سحابة التصنيفات على الصفحة الرئيسية، واختفاء زر مكتبة المقالات القديم، وظهور قسمي «قد يعجبك» و«ذات صلة» وأزرار التحميل، وإتاحة جميع الأغلفة الـ17.
- رابط المقال الذي اختُبر بعد النشر: `/blog/articles/planning-business-website.html`.
- النتيجة: التغييرات منشورة على `https://larache.xyz/`، وأغلفة الأدوات متاحة تحت `/assets/images/tools/`.

## قرارات وحدود معروفة

- GitHub Pages هو نظام نشر الملفات الثابتة الحالي.
- **لا يوجد تكامل تشغيلي مع Cloudflare في مسار البناء أو النشر الحالي.** أي ذكر لـCloudflare في المقالات أو الأدلة هو محتوى تحريري فقط.
- محتوى الموقع مصدره ملفات Markdown في GitHub؛ لا تُنقل المقالات إلى Supabase.
- Supabase مخصص لهوية بوابة الإدارة وسجل نشاطها.
- لا يوجد مفتاح `service_role` أو secret في الواجهة؛ المفتاح Publishable يستخدم مع RLS.
- حافظ على عناوين URL القديمة، خصوصاً مسارات المقالات المنتهية بـ `.html`.

## ملفات مرجعية

- [سجل التغييرات](CHANGELOG.md)
- [إعداد لوحة الإدارة](docs/ADMIN_SETUP.md)
- [حالة المشروع والخطوات المتبقية](docs/PROJECT_STATUS.md)
- [سجل العمل](docs/WORKLOG.md)
- [السياق التقني](docs/PROJECT_CONTEXT.md)
- [إرشادات المساهمة](CONTRIBUTING.md)


## تجربة اكتشاف المقالات وأغلفة الأدوات — 2026-12-11

- استبدال زر مكتبة المقالات العام بسحابة تصنيفات تفاعلية تربط مباشرة بأرشيف المقالات مع فلترة قابلة للمشاركة عبر query string.
- إضافة «قد يعجبك» و«ذات صلة» أسفل صفحات المقالات، بأربع بطاقات أولية لكل قسم وزر مستقل يكشف أربع بطاقات أخرى في كل مرة.
- اختيار «ذات صلة» بمطابقة التصنيفات المشتركة مباشرة، مع قائمة احتياطية من المقالات الأحدث عند غياب المطابقة؛ «قد يعجبك» تستبعد المقال الحالي وقائمة ذات الصلة.
- إنشاء 17 رسماً توضيحياً SVG مستقلاً بأبعاد 1200×675، لكل أداة غلافها الخاص داخل صفحة الأداة.
- إضافة أنماط responsive وتحسينات وصول وتحميل صور محسّن.
- توسيع فحوص Hugo والنشر الحي للتحقق من سحابة التصنيفات، أقسام التوصية، أزرار تحميل المزيد، وملفات الأغلفة السبعة عشر.
- لا تغيير على مسارات المقالات أو إعدادات Supabase/RLS أو AdSense أو Search Console أو Analytics.

© 2026 Larache Web Dev.
