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
- Worker deployment script: `cloudflare/deploy-worker.sh`
- Response Header Transform rule source: `cloudflare/response-header-transform-rule.json`
- Production route inventory: `cloudflare/worker-routes.json`
- Worker name: `larache-security-headers`
- Canonical origin: `https://larache.xyz`
- Production routes: `larache.xyz/*` و`www.larache.xyz/*`

## الحالة الإنتاجية الحالية

- Worker باسم `larache-security-headers` منشور ومفعّل.
- المساران الإنتاجيان `larache.xyz/*` و`www.larache.xyz/*` مرتبطان بالـ Worker.
- سجلات A الأربعة للنطاق الجذري وسجل CNAME لـ www تعمل عبر Cloudflare Proxy.
- سجلات MX وTXT وDKIM وSPF وDMARC وسجلات التحقق الأخرى بقيت DNS-only دون تعديل.
- GitHub Pages ما زال أصل الملفات الثابتة؛ لا يستخدم الموقع Cloudflare Pages.
- SSL/TLS mode هو Full (strict).
- Workers.dev preview مفعّل للاختبار ويعيد `X-Robots-Tag: noindex, nofollow`.
- إعداد Zone `security_header` معطّل لتجنب قيم HSTS متعارضة؛ قاعدة Response Header Transform تفرض الترويسات الثابتة بعد معالجة الاستجابة، بينما يضيف Worker CSP الديناميكية.

قاعدة Response Header Transform باسم `Larache response security headers` تفرض:
- `X-Frame-Options: DENY`
- `X-Content-Type-Options: nosniff`
- `Referrer-Policy: strict-origin-when-cross-origin`
- `Permissions-Policy: camera=(), geolocation=(), microphone=()`
- `Strict-Transport-Security: max-age=31536000`

لا تستخدم `includeSubDomains` أو `preload` لأن جميع النطاقات الفرعية لم تخضع لجرد HTTPS.

## التحقق الإنتاجي المنفذ

نجح GitHub Actions في تشغيل اختبار Worker على كل من preview والنطاق الإنتاجي:
- الصفحة الرئيسية تعيد HTTP 200 وتحمل CSP nonce.
- جميع السكربتات المضمنة تحمل nonce مطابقاً لـ CSP؛ سكربتات المنصة الخارجية المعروفة مسموح بها من خلال قائمة مصادر محددة.
- ملف CSS يعيد HTTP 200.
- صفحة غير موجودة تعيد HTTP 404 مع ترويسات الأمان.
- www يعيد 301 إلى النطاق الجذري مع الحفاظ على المسار والاستعلام.
- تم التحقق من القيم الخمس الثابتة وHSTS على النطاق الإنتاجي.

رابط الاختبار الناجح: https://github.com/gpldroid/dev-v2/actions/runs/48651940022

يجب الاستمرار في مراجعة Console بصرياً بعد أي تغيير في مكتبات الإعلانات أو سكربتات المنصة. اختبار CI يتحقق من الاستجابات والـ headers، لكنه لا يحل محل فحص بصري كامل لكل الصفحات. قياس PageSpeed/Lighthouse ما زال منفصلاً ولم تُعلن له درجة.

## إعادة نشر Worker من المستودع

بعد توفير متغيري البيئة `CLOUDFLARE_API_TOKEN` و`CLOUDFLARE_ACCOUNT_ID` باستخدام Token محدود الصلاحيات، نفّذ من جذر المستودع:

```bash
bash cloudflare/deploy-worker.sh
```

هذا السكربت يرفع ملف Worker فقط؛ لا يغيّر DNS أو مسارات Zone أو قواعد Response Header Transform. تبقى تغييرات DNS والمسارات وقاعدة الترويسات خطوات منفصلة موثقة لتجنب تغيير حركة المرور دون مراجعة.

## التراجع

1. احذف مساري Worker `larache.xyz/*` و`www.larache.xyz/*` من Zone.
2. أعد سجلات A الأربعة وسجل www إلى DNS-only؛ لا تعدّل قيم IP أو CNAME.
3. احذف قاعدة Response Header Transform المسماة `Larache response security headers` إذا كان التراجع كاملاً مطلوباً.
4. اترك GitHub Pages كما هو؛ فهو أصل المحتوى.
5. أعد التحقق من النطاق الجذري وwww وHTTPS.
6. لا تحذف Worker أو مصدره قبل التأكد من عودة المرور إلى GitHub Pages.

## حدود الحماية

CSP طبقة دفاع إضافية وليست ضماناً ضد كل XSS أو اختراق. السماح بمصادر الإعلانات والخطوط الخارجية يوسع قائمة المصادر، ويجب مراجعة CSP بعد أي تغيير في المورد الخارجي أو سكربت الموقع. لا تضف HSTS includeSubDomains أو preload إلا بعد جرد كل النطاقات الفرعية والتأكد من أنها تدعم HTTPS.
