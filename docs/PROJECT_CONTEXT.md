# السياق التقني للمشروع — Project Context

> مرجع تسليم للمطور. راجع أحدث `main` والملفات الفعلية قبل أي تغيير؛ الحالة التشغيلية والخطوات المفتوحة موثقة في `docs/PROJECT_STATUS.md` و`docs/WORKLOG.md`.

## تعريف المشروع

- الاسم: Larache Web Dev
- النطاق: <https://larache.xyz/>
- المستودع: <https://github.com/gpldroid/dev-v2>
- الفرع الأساسي: `main`
- التقنية: Hugo للموقع الثابت، مع HTML/CSS/JavaScript للواجهات.
- اللغة: العربية RTL.
- النشر: GitHub Pages عبر GitHub Actions workflow في `.github/workflows/hugo-build.yml`.
- لا يوجد تكامل Cloudflare تشغيلي في مسار البناء أو النشر. ذكر Cloudflare في المحتوى هو لأغراض تعليمية فقط.

## البنية الحالية

- `hugo.toml`: إعداد Hugo، baseURL هو `https://larache.xyz/`.
- `content/blog/articles/`: المقالات.
- `content/guides/`: الأدلة.
- `content/services/`: صفحات الخدمات.
- `content/platforms/`: صفحات المنصات.
- `content/pages/`: صفحات المحتوى العامة.
- `layouts/`: قوالب Hugo.
- `assets/`: الأصول التي يعالجها Hugo.
- `static/`: ملفات ثابتة تُنسخ إلى جذر مخرجات الموقع.
- `static/admin/`: ملفات Sveltia CMS وبوابة الإدارة.
- `supabase/migrations/`: migrations الخاصة بقاعدة بيانات بوابة الإدارة.
- `.github/workflows/hugo-build.yml`: بناء Hugo والتحقق ورفع artifact ونشر Pages.
- `.github/workflows/site-quality.yml`: فحوص الجودة.
- `.github/scripts/validate_hugo_output.py`: التحقق من المخرجات والمسارات القديمة.
- `docs/ADMIN_SETUP.md`: دليل إعداد الإدارة.
- `docs/PROJECT_STATUS.md`: الحالة الحالية والخطوات المتبقية.
- `docs/WORKLOG.md`: سجل العمل الزمني.

## نظام الإدارة

### بوابة الإدارة

- المسار المقصود: `/admin/portal.html`.
- الملفات: `portal.html`, `portal.css`, `portal.js`, `supabase-config.js`.
- تسجيل الدخول عبر Supabase Auth.
- العضوية والصلاحيات في `public.admin_members`.
- سجل النشاط في `public.admin_activity`.
- الأدوار: owner/admin/editor/viewer.

### محرر المحتوى

- المسار المقصود: `/admin/`.
- يعتمد Sveltia CMS.
- backend من نوع GitHub للمستودع `gpldroid/dev-v2` والفرع `main`.
- مجموعات المحتوى مضبوطة في `static/admin/config.yml`.
- يتطلب GitHub PAT داخل واجهة المحرر، منفصلاً عن حساب Supabase.

### قاعدة البيانات والأمان

Migration: `supabase/migrations/202612110001_admin_dashboard.sql`.

لا تضع GitHub PAT أو كلمة مرور أو Supabase service_role/secret في ملفات الواجهة أو المستودع. مفتاح Publishable وحده مخصص للمتصفح مع سياسات RLS. لا تشارك بيانات الاعتماد في issues أو commits.

**الحالة:** ملفات الإدارة موجودة في المصدر وضمن artifact موثق، لكن المسار الحي `/admin/portal.html` أبلغ عنه أنه يعرض 404. لا تعتبر الإدارة جاهزة حتى يتم حل المسار واختبار الدخول. راجع `docs/PROJECT_STATUS.md`.

## البناء والتحقق

البناء المحلي:

```bash
hugo --minify --destination public
mkdir -p public/admin
cp -a static/admin/. public/admin/
python .github/scripts/validate_hugo_output.py
node --check static/admin/portal.js
node --check static/admin/supabase-config.js
```

خطوات workflow:
1. checkout للمستودع.
2. تثبيت Hugo Extended.
3. بناء `public/`.
4. نسخ ملفات `static/admin/.` إلى `public/admin/.`.
5. تشغيل `validate_hugo_output.py`.
6. رفع Pages artifact.
7. نشر GitHub Pages عند push إلى `main`.

نجاح workflow لا يغني عن اختبار الروابط الحية بعد النشر.

## الحفاظ على المسارات القديمة

- حافظ على المسارات القديمة للمقالات وصفحات الموقع، وبالأخص الروابط المنتهية بـ `.html`.
- عند تعديل permalink أو front matter، راجع canonical والروابط الداخلية وsitemap.
- لا تحذف صفحات قديمة دون تحويل مناسب ومراجعة أثر SEO.
- ملفات الإدارة في `static/admin/` يجب أن تظهر في `public/admin/` بعد البناء.

## سير العمل

1. اسحب أحدث `main`.
2. أنشئ فرعاً مستقلاً.
3. نفّذ التغيير واختبره محلياً.
4. حدّث README/CHANGELOG/ملفات الحالة إذا تغيرت البنية أو الحالة.
5. افتح PR إلى main.
6. راجع فحوص CI وPages deployment.
7. اختبر المسارات الحية فعلياً.

لا تدفع مباشرة إلى main في التغييرات الاعتيادية. لا تغيّر إعدادات النطاق أو DNS دون دليل واضح.

## مراجع

- `README.md`
- `CHANGELOG.md`
- `CONTRIBUTING.md`
- `docs/ADMIN_SETUP.md`
- `docs/PROJECT_STATUS.md`
- `docs/WORKLOG.md`
