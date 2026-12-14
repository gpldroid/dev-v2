# إعداد Decap CMS — Larache Web Dev

## البنية

- عنوان لوحة الإدارة: https://larache.xyz/admin/
- إصدار Decap CMS: 3.19.0.
- مستودع المحتوى: gpldroid/dev-v2.
- فرع النشر: main.
- مصدر المحتوى: ملفات Hugo Markdown في content/.
- سير العمل: Editorial Workflow عبر Pull Requests.
- الوسائط الجديدة: static/uploads/، والرابط العام /uploads/.

لا يحتاج Decap CMS إلى Supabase Auth أو قاعدة بيانات مستقلة، ولا يحتوي المتصفح على GitHub PAT أو OAuth Client Secret.

## إعداد Decap Turbo (مطلوب قبل أول تسجيل دخول)

GitHub Pages يستضيف ملفات ثابتة ولا يوفر خادم OAuth. يستخدم المشروع backend الرسمي المستضاف من Decap Turbo.

1. افتح https://decapcms.org/turbo/ وأنشئ حساباً.
2. ثبّت Decap Turbo GitHub App على حساب GitHub الذي يملك المستودع، وامنحه الوصول إلى gpldroid/dev-v2 فقط.
3. أنشئ Site جديداً في Turbo واختر GitHub.
4. عيّن Repository إلى gpldroid/dev-v2 وBranch إلى main.
5. اجعل Config path هو static/admin/config.yml.
6. أضف Admin URL: https://larache.xyz/admin/
7. انسخ Site ID (UUID) من Overview وتأكد أنه يطابق القيمة الموجودة في `static/admin/config.yml`:
   `f75ce1fa-c409-42b6-ad4a-9e494ee82c32`.
8. تأكد من أن Admin URL هو `https://larache.xyz/admin/` وأن GitHub App لديه وصول إلى المستودع.
9. ادعُ المحررين من Turbo، وتأكد من صلاحياتهم.
10. اختبر تسجيل الدخول وفتح المجموعات وحفظ مسودة تجريبية من `/admin/` قبل إعلان اكتمال التفعيل.

Site ID معرف للموقع وليس رمز وصول؛ لا تشارك GitHub tokens أو OAuth secrets.

## مجموعات المحتوى

| المجموعة | المسار |
|---|---|
| مقالات المدونة | content/blog/articles/ |
| الأدلة التقنية | content/guides/ |
| الخدمات | content/services/ |
| المنصات | content/platforms/ |
| الصفحات | content/pages/ |
| أدوات الويب | content/tools/ |
| الصفحة الرئيسية وفهارس الأقسام | ملفات _index.md المحددة في config.yml |

حافظ على حقول Front Matter مثل url وlegacyHTML وstructuredData. عند تعديل محتوى منشور، لا تغيّر قيمة url الحالية دون إعداد تحويل مناسب؛ خصوصاً المقالات ذات الامتداد .html.

## الصور والوسائط

- ترفع الملفات الجديدة إلى static/uploads/.
- تظهر الملفات المنشورة تحت /uploads/.
- لا تنقل الصور الحالية من assets/ أو static/؛ روابطها الحالية مستخدمة في الموقع.
- استخدم أسماء ملفات واضحة واضغط الصور قبل رفعها.

## سير عمل التحرير والنشر

1. افتح https://larache.xyz/admin/ وسجّل الدخول عبر Decap Turbo.
2. اختر مجموعة المحتوى ثم أنشئ صفحة أو عدّل محتوى موجوداً.
3. احفظ التغيير كمسودة أو أرسله للمراجعة.
4. راجع Pull Request الذي ينشئه Decap في GitHub.
5. انتظر نجاح Hugo build وفحوص جودة الموقع.
6. ادمج Pull Request بعد المراجعة؛ GitHub Actions ينشر النسخة الجديدة من main.

## التشغيل المحلي

~~~bash
hugo server
~~~

يمكن اختبار واجهة الإدارة محلياً بعد إضافة عنوان التطوير إلى Admin URLs في Turbo. تذكّر أن Turbo سيقرأ ويكتب في المستودع البعيد والفرع المحدد في config.yml، حتى عند تشغيل الواجهة محلياً.

## الأمان والحدود

- لا توجد حاجة إلى جداول أو migrations في Supabase لتشغيل CMS.
- إزالة ملفات Supabase الخاصة باللوحة من فرع Git لا تحذف بيانات المشروع الحي ولا تنفذ SQL عليه.
- صلاحيات المحررين تُدار من Decap Turbo وGitHub.
- Editorial Workflow يمر عبر Pull Requests ولا يعني النشر الفوري.
- لا تحفظ GitHub PAT أو OAuth secrets داخل HTML أو JavaScript أو config.yml.
- حافظ على روابط الموقع الحالية وحقول Front Matter عند التحرير.
