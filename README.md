# Larache Web Dev

الموقع الرسمي: <https://larache.xyz/>  
المستودع: <https://github.com/gpldroid/dev-v2>

موقع عربي ثابت متعدد الصفحات، انتقل إلى **Hugo** مع الحفاظ على المسارات العامة القديمة، ويُنشر عبر **GitHub Pages** من الفرع `main`. واجهة الموقع عربية RTL، ومحتوى الموقع محفوظ في ملفات Markdown، بينما ملفات الواجهة والأصول الثابتة في `static/` و`assets/`.

> **الحالة التشغيلية (18 ديسمبر 2026):** الموقع مبني بـHugo ومنشور عبر GitHub Pages. لوحة Decap CMS 3.19.0 على `/admin/` متصلة بـDecap Turbo؛ أكد مالك الموقع نجاح تسجيل الدخول وتعديل مقال وحفظه. صفحة 404 تُولّد من قالب Hugo وتستخدم الآن Header وFooter المشتركين. راجع `docs/PROJECT_STATUS.md` للحالة الحالية و`docs/WORKLOG.md` للتاريخ التشغيلي.

## توليد أغلفة المقالات\n\nيولّد `generate_article_images.py` صور WebP ويحدّث بيانات `images` في Front Matter. يستبدل السكربت قيمة YAML كاملة (بما فيها القوائم متعددة الأسطر) لتجنب بقايا عناصر قائمة غير صالحة.\n\n## البنية الحالية


- `hugo.toml`: إعداد Hugo و`baseURL = https://larache.xyz/`.
- `content/`: محتوى Hugo المنظم إلى مقالات وأدلة وخدمات ومنصات وصفحات.
- `layouts/`: قوالب العرض، بما فيها `layouts/404.html` الذي يرث الهيكل المشترك من `layouts/_default/baseof.html`.
- `assets/`: الأصول التي يعالجها Hugo.
- `static/`: ملفات ثابتة تُنسخ إلى جذر الموقع المنشور، بما فيها `llms.txt` وملفات الإدارة. لا تضع `static/404.html` هنا؛ صفحة الخطأ مصدرها قالب Hugo المشترك.
- `legacy/`: نسخ HTML القديمة وملفات الجذر العامة؛ لا تُنشر مباشرة، وتُستخدم كمرجع لاختبار الحفاظ على المسارات.
- `static/admin/`: واجهة Decap CMS وإعداد GitHub Turbo.
- `static/uploads/`: ملفات الوسائط الجديدة.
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
- خط Tajawal يُحمّل كـstylesheet عادي مع `font-display=optional` لتجنب تبديل الخط بعد ظهور النص.

## صفحة الكتب وقارئ PDF

- صفحة الكتاب المستهدفة: `/books/seo-geo-foundations/`، والقارئ جزء من قالب تفاصيل الكتاب `layouts/books/single.html` وليس أداة مستقلة ضمن `/tools/`.
- يظهر زر «تنزيل PDF» وفق إعداد `allow_download`، ويظهر زر «اقرأ الكتاب» لفتح القارئ المخفي افتراضياً.
- لا يبدأ تحميل PDF.js أو ملف الكتاب `/books/pdf/book-01-seo-geo-2027.pdf` قبل تفاعل المستخدم مع «اقرأ الكتاب».
- القارئ يدعم التنقل بين الصفحات والتكبير والتصغير وإعادة المحاولة عند الخطأ. لا تُضاف روابط تنزيل مكررة داخل القارئ أو fallback.
- التنفيذ مدمج في PR #136، commit `b5b02bbbcba008f0581f9a26c63dff413d1e6f5e`. راجع `CHANGELOG.md` و`docs/WORKLOG.md` لسجل التنفيذ.
- آخر تحقق نشر شامل: workflow [50230122307](https://github.com/gpldroid/dev-v2/actions/runs/50230122307) اكتمل بنجاح على commit `afa55f2`، بما يشمل بناء Hugo ورفع Pages artifact والنشر وفحوص المسارات المنشورة وLighthouse للهاتف وسطح المكتب. نتيجة Lighthouse: الهاتف 76 أداء و100 وصول و79 أفضل الممارسات و100 SEO؛ سطح المكتب 99 أداء و100 في بقية الفئات. تفاصيل الفحوص في `docs/PROJECT_STATUS.md`.

## مركز أدوات الويب

المسار: <https://larache.xyz/tools/>. يحتوي حالياً على 17 أداة SEO وتطوير وBlogger: Meta Generator، SERP Preview، Robots.txt، Sitemap XML Validator، Schema JSON-LD، JSON Formatter، HTML Formatter، CSS Formatter، JavaScript Minifier، Word/Character Counter، SEO Slug، وBlogger HTML Cleaner، Open Graph/Twitter Cards، .htaccess Generator، JSON ↔ CSV Converter، FAQ Schema Generator، وKeyword Density Checker.

تنسيق HTML/CSS/JavaScript يستخدم Prettier 3، وتصغير JavaScript يستخدم Terser. تُثبّت ملفات المكتبتين أثناء بناء الموقع وتُخدّم محلياً من `/vendor/js/`، ولا يعتمد تشغيل الأدوات على CDN خارجي. كما تُزال قواعد Font Awesome غير المستخدمة من CSS المنشور تلقائياً لتقليل حجم CSS الحاجب للرسم. تُحمّل ملفات Prettier وTerser عند طلب الأداة فقط؛ المدخلات والأكواد لا تُرسل إلى API أو خادم معالجة. يمكن نسخ النتائج أو تنزيلها كملفات.

لإضافة أداة: أنشئ صفحة ضمن `content/tools/`، أضف إعدادها إلى `assets/js/tools.js` وبطاقة إلى مركز الأدوات، وحدّث فحوص المسارات وSEO والتوثيق.

## لوحة إدارة المحتوى

تعتمد لوحة الإدارة على **Decap CMS 3.19.0** وتعمل على https://larache.xyz/admin/. أكد مالك الموقع نجاح تسجيل الدخول وتجربة تعديل مقال وحفظه.

- الواجهة والإعداد: `static/admin/index.html` و`static/admin/config.yml`.
- Config path في Decap Turbo: `static/admin/config.yml`؛ لأن Hugo ينشر محتويات `static/` في جذر الموقع.
- Backend: `turbo-github`؛ Site ID مضبوط في الملف، والمستودع `gpldroid/dev-v2` والفرع `main`.
- المحتوى محفوظ في ملفات Markdown داخل `content/`، والوسائط الجديدة في `static/uploads/` وتُعرض عبر `/uploads/`.
- يعتمد CMS على Decap Turbo وGitHub App، وليس على Supabase Auth أو GitHub PAT داخل المتصفح.

راجع [دليل إعداد واستخدام الإدارة](docs/ADMIN_SETUP.md).

## تشغيل محلي

المتطلبات: Git، وHugo Extended 0.170.1، وPython 3.12.8، وNode.js 22.14.0. تعتمد مكتبات Python على `requirements-build.txt`، وتُثبت مكتبات المتصفح ذات الإصدارات المقفلة بواسطة `.github/scripts/install_browser_dependencies.sh`.

```bash
git clone https://github.com/gpldroid/dev-v2.git
cd dev-v2
python -m pip install --upgrade pip==25.0.1
python -m pip install --requirement requirements-build.txt
bash .github/scripts/install_browser_dependencies.sh
hugo server
```

يجب تنفيذ خطوات تثبيت المكتبات أعلاه مرة واحدة بعد استنساخ المستودع، ثم إعادة تشغيل سكربت مكتبات المتصفح عند تغيير إصداراتها في ملف التثبيت. لا يحتاج الموقع إلى `npm install` لتشغيل اختبارات JavaScript؛ فهي تستخدم مشغل الاختبارات المدمج في Node.js. أما Lighthouse فيُثبت بإصدار محدد داخل GitHub Actions.

لإنشاء نسخة إنتاج محلية:

```bash
hugo --minify --destination public
mkdir -p public/admin
cp -a static/admin/. public/admin/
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
- Decap Turbo يتولى المصادقة والوصول إلى GitHub؛ لا يحتاج CMS إلى Supabase.
- لا يوجد مفتاح `service_role` أو secret في الواجهة؛ المفتاح Publishable يستخدم مع RLS.
- حافظ على عناوين URL القديمة، خصوصاً مسارات المقالات المنتهية بـ `.html`.

## ملفات مرجعية

- [سجل التغييرات](CHANGELOG.md)
- [إعداد Decap CMS](docs/ADMIN_SETUP.md)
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


## إنشاء الكتب الرقمية

أصبح إنشاء الكتب الجديدة موثقاً بقالب Hugo وإجراء نشر ثابت. ابدأ من [دليل إنشاء الكتب ونشرها](docs/BOOK_AUTHORING_GUIDE.md)، واستخدم archetypes الموجودة في `archetypes/books.md` و`archetypes/book-chapters.md`. يشرح الدليل بنية ملفات الكتاب والفصول والغلاف وPDF، وحقول التحكم بالتنزيل والقراءة، والفحوص المطلوبة قبل النشر.
