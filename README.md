# Larache Web Dev

موقع عربي ثابت متعدد الصفحات مبني باستخدام **Hugo**، بواجهة عربية RTL، ومحتوى Markdown، ولوحة تحرير **Decap CMS** مرتبطة بمستودع GitHub عبر Decap Turbo. يُنشر الموقع على GitHub Pages.

- الموقع: https://larache.xyz/
- المستودع: https://github.com/gpldroid/dev-v2
- Hugo: Extended 0.170.1
- Decap CMS: 3.20.0 (ملف محلي self-hosted)
- Node.js: 22.14.0 أو أحدث
- Python: 3.12.8
- الترخيص: MIT؛ راجع [LICENSE](LICENSE) وتراخيص الأصول الخارجية داخل `static/vendor/` وملفات الخطوط.

## المزايا

- قوالب Hugo قابلة لإعادة الاستخدام وصفحات ومقالات وأدلة وخدمات ومنصات وأدوات وكتب.
- دعم العربية واتجاه RTL وخطوط محلية.
- تحسينات SEO تشمل metadata وcanonical وOpen Graph وJSON-LD وsitemap.
- أدوات ويب تعمل في المتصفح، مع تحميل Prettier وTerser عند الحاجة.
- لوحة Decap CMS مع Editorial Workflow ومراجعة التغييرات عبر Pull Requests.
- فحوص آلية للمخرجات والمسارات والروابط والجودة وإمكانية الوصول.

## المتطلبات

| الأداة | الإصدار |
|---|---|
| Hugo Extended | 0.170.1 |
| Node.js | 22.14.0 أو أحدث |
| Python | 3.12.8 |
| Git | إصدار حديث |

إصدارات أدوات البناء والمتصفحات مثبتة في ملفات GitHub Actions وسكربتات التثبيت. لا يحتاج تشغيل اختبارات JavaScript إلى حزم npm خارجية؛ يستخدم المشروع مشغل الاختبارات المدمج في Node.js.

## التشغيل المحلي

```bash
git clone https://github.com/gpldroid/dev-v2.git
cd dev-v2

python -m pip install --upgrade pip==25.0.1
python -m pip install --requirement requirements-build.txt
bash .github/scripts/install_browser_dependencies.sh

hugo server
```

افتح http://localhost:1313/ لمعاينة الموقع. عند تغيير إصدارات أدوات المتصفح، أعد تشغيل سكربت التثبيت.

### بناء نسخة إنتاج محلية

```bash
hugo --minify --destination public
mkdir -p public/admin
cp -a static/admin/. public/admin/
python .github/scripts/validate_hugo_output.py
python .github/scripts/validate_site.py
npm run test:js
```

لتشغيل خادم ملفات على مخرجات البناء:

```bash
python3 -m http.server 8000 --directory public
```

ثم افتح http://localhost:8000/.

## لوحة Decap CMS

- عنوان الإدارة: https://larache.xyz/admin/
- ملفات الواجهة والإعداد: `static/admin/index.html` و`static/admin/config.yml`.
- الإصدار: Decap CMS 3.20.0، وتُقدّم حزمته محلياً من `static/vendor/js/` بعد خطوة التثبيت في سير البناء.
- Backend: `turbo-github`.
- سير التحرير: `editorial_workflow`.
- Config path في Decap Turbo: `static/admin/config.yml`.
- المستودع والفرع المضبوطان: `gpldroid/dev-v2` و`main`.
- مصدر المحتوى: ملفات Markdown في `content/`.
- الوسائط الجديدة: `static/uploads/`، وتُنشر على `/uploads/`.

يتطلب تشغيل CMS على الموقع إعداد GitHub App وربط الموقع في Decap Turbo ومنح صلاحيات المستودع المناسبة. قيمة Site ID في الإعداد معرّف للموقع وليست رمز وصول. لا تضع PAT أو OAuth secrets أو مفاتيح خاصة في ملفات الواجهة أو المستودع.

تُرسل التعديلات عبر Editorial Workflow إلى Pull Requests للمراجعة. لا يعني حفظ المحتوى في CMS أنه نُشر؛ يلزم اجتياز CI ومراجعة ودمج التغيير ثم نجاح نشر GitHub Pages. راجع [دليل إعداد الإدارة](docs/ADMIN_SETUP.md).

## بنية المستودع

| المسار | المسؤولية |
|---|---|
| `archetypes/` | قوالب إنشاء صفحات ومحتوى Hugo |
| `assets/css/` و`assets/js/` | CSS وJavaScript التي يعالجها Hugo |
| `assets/brand/` و`assets/fonts/` | أصول العلامة والخطوط |
| `content/` | المحتوى التحريري بصيغة Markdown |
| `layouts/` | قوالب Hugo وpartials |
| `static/` | الملفات العامة التي تُنسخ كما هي إلى جذر الموقع |
| `static/admin/` | واجهة Decap CMS وملف الإعداد |
| `static/uploads/` | وسائط المحتوى المرفوعة من CMS |
| `.github/scripts/` | أدوات البناء والتحقق والجودة |
| `.github/workflows/` | CI وبناء الموقع ونشره |
| `tests/` | اختبارات JavaScript وPython |
| `docs/` | أدلة التشغيل والسياق والحالة وسجل العمل |
| `legacy/` | ملفات تاريخية ولقطات مرجعية لا تُنشر كمصدر الموقع الحالي |

ملفات Hugo الأساسية:
- `hugo.toml`: عنوان الموقع واللغة والتصنيفات والمسارات وإعدادات Markdown والمخرجات.
- `requirements-build.txt`: اعتماديات Python الخاصة بفحوص البناء.
- `package.json`: بيانات المشروع وأمر اختبارات JavaScript.
- `.gitignore`: استثناءات الملفات المولدة والبيئات المحلية.

## خطة إنتاج المقالات والفيديوهات

تُدار المقالات والفيديوهات كمسار تحريري واحد: تخطيط الموضوع والبحث والتحرير والمراجعة والنشر، ثم توليد فيديو عربي تلقائياً للمقالات المؤهلة. لا يتطلب الفيديو تعديل Markdown أو إضافة حقول إلى Decap CMS. يعالج سير العمل حتى ثلاثة مقالات في الدفعة، ويعمل يومياً عند 02:35 UTC أو عند تحديث المحتوى المؤهل، مع تخطي المقالات التي لم يتغير محتواها. تُحفظ ملفات الفيديو خارج Git في GitHub Releases، ويُدار ربطها عبر `data/article_videos.json`.

- [الخطة التشغيلية لإنتاج الفيديوهات](docs/ARTICLE_VIDEO_PIPELINE.md)
- [دليل كتابة المقالات ومعايير القبول](docs/CONTENT_GUIDELINES.md)
- [إعداد قياس أحداث الفيديو في GA4/GTM](docs/GA4_GTM_SETUP.md)

## الأصول والاعتماديات

- تُدار أصول الموقع الخاصة في `assets/` وتُدار الملفات التي يجب نسخها دون معالجة في `static/`.
- تُخدّم ملفات Decap CMS وPrettier وTerser محلياً وفق إعدادات وسكربتات البناء؛ لا تُضف روابط CDN بديلة دون مراجعة سياسة الأصول وفحوص البناء.
- تراخيص Font Awesome والخطوط محفوظة بجوار الأصول أو ضمن مجلدات التوزيع. احتفظ بملفات الترخيص عند تحديث أي مكتبة أو خط.
- لا توجد حاجة إلى `npm install` لتشغيل اختبارات JavaScript الحالية.

## الاختبارات والتحقق

```bash
hugo --minify --destination public
python .github/scripts/validate_hugo_output.py
python .github/scripts/validate_site.py
node --test tests/js/*.test.cjs
python -m unittest discover -s tests/python -v
```

قد تتطلب بعض فحوص المتصفح تثبيت اعتماديات المتصفح المذكورة في `.github/scripts/install_browser_dependencies.sh`. راجع نتائج GitHub Actions بما فيها فحوص ما بعد النشر؛ نجاح بناء Hugo وحده لا يثبت أن الموقع المنشور أو تسجيل دخول CMS يعملان.

## النشر

1. أنشئ فرعاً مستقلاً من `main`.
2. نفّذ التغييرات واختبرها محلياً.
3. افتح Pull Request إلى `main`.
4. انتظر نجاح فحوص GitHub Actions وراجع الفروقات.
5. ادمج بعد المراجعة.
6. تحقق من GitHub Pages deployment ومن المسارات العامة المتأثرة.

يُنشر الموقع عبر GitHub Actions وGitHub Pages. حافظ على المسارات المنشورة الحالية، خصوصاً المقالات ذات الامتداد `.html`. عند تغيير permalink، أضف تحويلاً مناسباً واختبره قبل الدمج.

## التوثيق

- [إعداد Decap CMS](docs/ADMIN_SETUP.md)
- [السياق التقني](docs/PROJECT_CONTEXT.md)
- [حالة المشروع](docs/PROJECT_STATUS.md)
- [سجل العمل](docs/WORKLOG.md)
- [خريطة المستودع](docs/REPOSITORY_STRUCTURE.md)
- [دليل إنشاء الكتب](docs/BOOK_AUTHORING_GUIDE.md)
- [سجل التغييرات](CHANGELOG.md)
- [إرشادات المساهمة](CONTRIBUTING.md)

## الإصدار والترخيص

يُحفظ الإصدار التاريخي `v1.0.0` دون إعادة توجيه. الإصدار المستهدف للصيانة هو `v2.0.1`، بعد الإصدار `v2.0.0`. يُنشأ الوسم والإصدار بعد مراجعة Pull Request ونجاح اختبارات البناء والنشر.

المشروع مرخّص بموجب MIT. قد تخضع المكتبات والخطوط والأصول المضمّنة لتراخيص منفصلة؛ راجع ملفات الترخيص المرفقة بكل أصل.

© 2026 Larache Web Dev.
