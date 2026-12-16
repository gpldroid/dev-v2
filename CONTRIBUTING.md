# المساهمة والتطوير

هذا المستودع يشغّل موقع Larache Web Dev المبني باستخدام Hugo. الهدف هو إبقاء التغييرات محددة وقابلة للمراجعة والاختبار والرجوع.

## 1. المتطلبات

- Git
- Hugo Extended (نسخة حديثة)
- Python 3 لفاحص مخرجات Hugo
- Node.js لفحص ملفات JavaScript
- متصفح حديث للاختبار اليدوي

لا يوجد `package.json` مطلوب لبناء الموقع.

## 2. إعداد نسخة محلية

```bash
git clone https://github.com/gpldroid/dev-v2.git
cd dev-v2
hugo server
```

## 3. سير العمل

```bash
git checkout main
git pull origin main
git checkout -b docs/short-change-name
```

استخدم بادئة مناسبة مثل `feat/` أو `fix/` أو `docs/` أو `maintenance/`. لا تدفع مباشرة إلى `main` في التغييرات الاعتيادية.

## 4. بناء وفحوصات محلية

```bash
hugo --minify --destination public
mkdir -p public/admin
cp -a static/admin/. public/admin/
python .github/scripts/validate_hugo_output.py
node --check assets/js/app.js
node --check assets/js/consent.js
node --check assets/js/tools.js
```

افحص الملفات الأساسية الناتجة في `public/admin/` عند تعديل لوحة الإدارة. شغّل أي فحوص إضافية يفرضها workflow الحالي.

## 5. المحتوى والمسارات

- المحتوى التحريري محفوظ في `content/` بصيغة Markdown وfront matter.
- حافظ على قيم `url` والمسارات القديمة، خصوصاً المقالات ذات الامتداد `.html`.
- عند إضافة أو حذف أو نقل صفحة، راجع الروابط الداخلية وcanonical وOpen Graph وsitemap.
- لا تنشئ صفحات متكررة تستهدف نفس نية البحث.
- استخدم بيانات منظمة تطابق المحتوى الظاهر فقط.
- لا تعد بترتيب بحث أو زيارات أو حماية مطلقة.

## 5.1 إلزاميات كتابة المقالات والصفحات

- **شرط إلزامي:** عند إنشاء أو تحديث أي مقال أو صفحة تحريرية داخل `content/`، حدّث `CHANGELOG.md` في نفس Pull Request؛ لا يُقبل المحتوى الجديد دون سجل يوضح العنوان والمسار والتغيير.
- أضف حقل `authors` إلى Front Matter، واستخدم اسم الكاتب المعتمد. إذا لم يوجد الحقل في صفحة قديمة، يعرض قالب Hugo اسم صاحب الموقع الافتراضي.
- اسم الكاتب في سطر «بقلم» يُربط آلياً بالصفحة الرئيسية عبر `relURL`؛ لا تكتب اسم الكاتب كنص منفصل غير مرتبط داخل القالب.
- راجع [دليل المحتوى](docs/CONTENT_GUIDELINES.md) قبل تحرير المقالات والصفحات.
- يجب أن يتضمن سجل التغيير تاريخاً وعنواناً مختصراً، مع مسارات الملفات المضافة أو المعدلة.

## 6. الواجهة والأصول

- راجع `assets/` و`static/` قبل إضافة ملفات جديدة.
- حافظ على دعم العربية RTL والتجاوب وإمكانية الوصول.
- أضف الأدوات الجديدة إلى front matter في `content/tools/` مع `category` من `seo` أو `developer` أو `blogger`؛ القائمة العلوية تُولّد روابطها آلياً.
- لا تُفعّل خط Tajawal عبر `media=print` أو JavaScript بعد بدء العرض؛ استخدم إعداد التحميل المستقر الحالي.
- عند تعديل قوالب المقالات، اختبر فهرس TOC لعناوين Markdown وعناوين HTML الخام معاً.
- حافظ على `:focus-visible` والتباين و`prefers-reduced-motion`.
- لا تضف أسراراً أو رموز وصول إلى HTML أو JavaScript أو ملفات الإعداد العامة.

## 7. لوحة الإدارة

- `/admin/`: Decap CMS 3.19.0 مع Decap Turbo backend (`turbo-github`).
- إعداد CMS في `static/admin/config.yml`، وConfig path في Turbo هو `static/admin/config.yml`.
- المستودع `gpldroid/dev-v2` والفرع `main`؛ راجع Site ID في ملف الإعداد ولا تغيّره دون تنسيق مع إعداد Turbo.
- المحتوى محفوظ في `content/`، والوسائط الجديدة في `static/uploads/`.
- المصادقة والوصول إلى GitHub عبر Decap Turbo وGitHub App؛ لا تضف PAT أو أسرار OAuth أو مفاتيح خاصة إلى المستودع.
- CMS لا يعتمد على Supabase Auth أو لوحة الإدارة القديمة.
- راجع `docs/ADMIN_SETUP.md` و`docs/PROJECT_STATUS.md` قبل تعديل الإدارة.
- اختبر تسجيل الدخول وفتح المجموعات والحفظ من المتصفح بعد أي تغيير في إعدادات CMS.

## 7.1 صفحة الكتب وقارئ PDF

- عند تعديل قارئ الكتاب، استهدف صفحة `/books/seo-geo-foundations/` والقالب `layouts/books/single.html`، ولا تنشئ صفحة قارئ مستقلة ضمن `/tools/` دون طلب صريح.
- يجب أن يبقى القارئ مخفياً افتراضياً وألا يبدأ تحميل PDF.js أو ملف PDF قبل ضغط «اقرأ الكتاب».
- حافظ على زر تنزيل واحد فقط إذا كان `allow_download` مفعلاً، ولا تضف روابط تنزيل مكررة داخل القارئ أو fallback.
- اختبر حالة ما قبل النقر، وفتح القارئ، تحميل ملف PDF، التنقل، التكبير/التصغير، وإعادة المحاولة بعد الخطأ.
- حدّث `CHANGELOG.md` و`docs/PROJECT_STATUS.md` و`docs/WORKLOG.md` بعد التنفيذ، وسجّل نتيجة النشر الفعلية دون اعتبار نجاح البناء دليلاً كافياً على نجاح اختبار HTTP.

## 8. Pull Request

- اجعل التغيير محدوداً مع وصف السبب والنتيجة.
- حدّث `CHANGELOG.md` والتوثيق عند تغيير البنية أو السلوك.
- حدّث `docs/PROJECT_STATUS.md` و`docs/WORKLOG.md` عند إنجاز أو اكتشاف خطوة مهمة.
- تحقق من نجاح GitHub Actions.
- لا تدمج تغييراً يغير مسارات عامة دون مراجعة أثره.

## 9. بعد الدمج

- راجع Build and validate وDeploy to GitHub Pages.
- اختبر النطاق الحي والمسارات المتأثرة.
- لا تعتبر CI ناجحاً بديلاً عن اختبار المتصفح.
- سجل النتائج المؤكدة، بما فيها أي مشكلة مفتوحة، في ملفات الحالة.
