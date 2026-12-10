# نشر ترويسات الأمان عبر Cloudflare Worker

## الهدف والبنية

الموقع نفسه يبقى ملفات HTML/CSS/JavaScript ثابتة على GitHub Pages. يعمل Worker أمام النطاق العام ويعيد توجيه طلبات المحتوى إلى أصل GitHub Pages نفسه، ثم يضيف ترويسات HTTP قبل إرسال الاستجابة للزائر.

```text
Browser
  -> Cloudflare DNS (proxied web records only)
  -> Worker: larache-security-headers
  -> GitHub Pages origin (larache.xyz)
```

لا تستخدم هذا Worker لنقل ملفات الموقع أو تحويله إلى Cloudflare Pages. سجلات البريد (MX وTXT وDKIM) تبقى DNS-only ولا تدخل في مسار Worker.

## الترويسات

| Header | القيمة / الغرض |
|---|---|
| Content-Security-Policy | سياسة مصادر الموارد؛ سكربتات HTML تحصل على nonce لكل استجابة |
| Permissions-Policy | تعطيل camera وgeolocation وmicrophone |
| Referrer-Policy | strict-origin-when-cross-origin |
| X-Content-Type-Options | nosniff |
| X-Frame-Options | DENY |
| Strict-Transport-Security | max-age=31536000 دون includeSubDomains أو preload |

CSP تستخدم nonce للسكربتات الموجودة في HTML، مع قائمة مصادر محددة للسكربتات الخارجية. تتضمن القائمة مصدر Cloudflare Insights والـ bridge الذي تضيفه المنصة إلى صفحات النطاق، إضافة إلى مصادر Google Ads. لا نستخدم strict-dynamic لأن بعض سكربتات المنصة تُحقن بعد مرور الاستجابة عبر Worker؛ السماح بمصادرها محدد بدلاً من فتح جميع مصادر HTTPS. تبقى inline styles مسموحة مؤقتاً لأن صفحات الموقع تحتوي على style attributes؛ يمكن إزالة ذلك بعد نقل الأنماط المضمنة إلى CSS مشترك.

## ملفات المصدر

- Worker source: `cloudflare/security-headers-worker.js`
- Worker name: `larache-security-headers`
- Canonical origin: `https://larache.xyz`
- Production routes: `larache.xyz/*` و`www.larache.xyz/*`

## متطلبات تشغيل المسار الإنتاجي

1. يجب أن تكون سجلات الويب فقط (سجلات A الأربعة للنطاق الجذري وسجل CNAME لـ www) مفعّلة عبر Cloudflare Proxy.
2. يجب إبقاء سجلات MX وTXT وDKIM وSPF وDMARC وسجلات التحقق الأخرى DNS-only.
3. يجب أن يكون SSL/TLS mode على Full (strict) مع شهادة أصل صالحة؛ إعداد النطاق الحالي كان Full (strict).
4. ينشر Worker أولاً ويختبر على workers.dev قبل تفعيل مسارات الإنتاج.
5. بعد التحقق، تُنشأ مسارات Worker ثم يُفعّل Proxy لسجلات الويب فقط.

## الاختبار بعد النشر

- افتح `/` وصفحة خدمة وصفحة مقال وملف CSS وملف JS وصفحة 404.
- تحقق من وجود كل ترويسات الأمان على استجابات HTML، بما فيها 404.
- تأكد من أن www يعيد 301 إلى النطاق الجذري مع الاحتفاظ بالمسار والاستعلام.
- تأكد من تحميل الخطوط والأيقونات والإعلانات وعدم وجود CSP violations في Console.
- افحص HTML وتأكد أن كل عنصر script يحمل nonce يطابق قيمة nonce في CSP.
- أعد اختبار GitHub Pages origin عند الحاجة للتأكد أن محتوى الموقع لا يتغير.
- اختبر PageSpeed/Lighthouse على الهاتف والحاسوب بعد استقرار المسار؛ لا تفترض تحسن الأداء من مجرد إضافة Worker.

## التراجع

1. احذف مساري Worker من إعدادات Zone أو عطّلهما.
2. أعد سجلات A الأربعة وسجل www إلى DNS-only؛ لا تعدّل قيم IP أو CNAME.
3. اترك GitHub Pages كما هو؛ فهو الأصل الذي يخدم المحتوى.
4. أعد التحقق من النطاق الجذري وwww وHTTPS.
5. لا تحذف Worker أو مصدره قبل التأكد من عودة المرور إلى GitHub Pages.

## حدود الحماية

CSP طبقة دفاع إضافية وليست ضماناً ضد كل XSS أو اختراق. السماح بمصادر الإعلانات والخطوط الخارجية يوسع قائمة المصادر، ويجب مراجعة CSP بعد أي تغيير في المورد الخارجي أو سكربت الموقع. لا تضف HSTS includeSubDomains أو preload إلا بعد جرد كل النطاقات الفرعية والتأكد من أنها تدعم HTTPS.
