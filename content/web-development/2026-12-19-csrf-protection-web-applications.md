---
title: "حماية تطبيقات الويب من CSRF"
description: "منع تزوير الطلبات عبر المواقع باستخدام CSRF Tokens وSameSite والتحقق من Origin، مع أمثلة واختبارات عملية."
date: 2026-12-19
draft: false
type: blog
authors: ["عماد الدين لمراني"]
categories: ["أمن المواقع والتطبيقات"]
tags: ["CSRF", "SameSite Cookies", "Web Security", "OWASP", "HTTP", "أمن المواقع والتطبيقات"]
aliases:
  - "/blog/articles/2026-12-19-csrf-protection-web-applications/"
url: "/web-development/2026-12-19-csrf-protection-web-applications/"
---

تحدث هجمات **CSRF** عندما يستغل موقع خارجي متصفح مستخدم مسجّل الدخول لإرسال طلب إلى تطبيق يعتمد على Cookies لإثبات الجلسة. قد ينفذ الطلب تغيير بريد الحساب أو إجراءً حساساً إذا لم يميز الخادم الطلب المقصود عن الطلب الذي حفزه موقع آخر.

هذا الدليل مكمل لمقال [تأمين REST API والمصادقة وCORS وتحديد المعدل](/blog/articles/2026-12-18-rest-api-security-auth-cors-rate-limiting.html)، لكنه يركز على حماية الطلبات التي تغيّر الحالة. CORS ليس بديلاً عن حماية CSRF؛ فهو لا يمنع كل الطلبات العابرة للمواقع.

## متى يظهر الخطر؟

يكون الخطر أوضح عندما يرسل المتصفح Cookie الجلسة تلقائياً. أما API الذي يستخدم Bearer Token لا يرسله المتصفح تلقائياً فيختلف نموذج تهديده، لكن تخزين الرمز في Cookie يعيد أهمية حماية CSRF.

احمِ كل عملية تغيّر الحالة، ولا تنفذ التغييرات عبر GET. تغيير طريقة HTTP وحده لا يكفي إذا كان الخادم يقبل POST دون تحقق.

## طبقات الدفاع

استخدم رمز CSRF مرتبطاً بالجلسة، واضبط Cookies بخصائص Secure وHttpOnly وSameSite، وتحقق من Origin أو Referer عند توفرهما، وارفض أنواع المحتوى غير المتوقعة.

| الدفاع | دوره | حدوده |
|---|---|---|
| CSRF Token | إثبات أن الطلب خرج من سياق التطبيق | يجب التحقق منه خادمياً |
| SameSite | تقليل إرسال Cookie في سياقات cross-site | لا يغني وحده عن الرمز دائماً |
| Origin/Referer | التحقق من مصدر الطلب | قد تغيب الترويسة |
| عدم استخدام GET للتغيير | منع الأفعال الجانبية عبر الروابط | لا يحمي POST وحده |

## تطبيق Token وCookie

في نمط Synchronizer Token ينشئ الخادم قيمة عشوائية مرتبطة بالجلسة، ويعرضها للتطبيق عبر نموذج أو استجابة موثوقة. يعيد العميل إرسالها في ترويسة مخصصة، ويتحقق الخادم منها قبل تنفيذ العملية.

```js
app.post("/account/email", requireSession, verifyCsrf, async (req, res) => {
  const email = validateEmail(req.body.email);
  await accountService.changeEmail(req.session.userId, email);
  res.sendStatus(204);
});
```

مثال Cookie لجلسة HTTPS:

```js
res.cookie("__Host-session", sessionId, {
  httpOnly: true,
  secure: true,
  sameSite: "lax",
  path: "/",
});
```

بادئة __Host- تتطلب HTTPS وغياب Domain وPath يساوي /. اختر SameSite وفق تدفق تسجيل الدخول والتكاملات الخارجية، ولا تضع CSRF Token في URL أو السجلات.

## التحقق من المصدر والاختبارات

قارن Origin بقائمة أصول موثوقة ثابتة، لا بمجرد مطابقة جزئية أو نطاق ينتهي بنص معين. اختبر الطلب الصحيح، وغياب الرمز، ورمز جلسة أخرى، وOrigin غير موثوق، وتأكد أن الرفض لا يغير البيانات.

اختبر النماذج متعددة الخطوات والطلبات الخلفية وتدفق OAuth. راجع [تأمين نماذج PHP والتحقق من المدخلات](/blog/articles/secure-php-forms-input-validation.html) و[إعداد ترويسات CSP وNonce](/blog/articles/2026-12-18-content-security-policy-csp-report-only-nonce.html).

## أخطاء شائعة

- الاعتماد على CORS وحده لمنع CSRF.
- اعتبار SameSite بديلاً مطلقاً عن Token.
- السماح لطلبات GET بتغيير حالة الحساب.
- قبول Origin بمطابقة جزئية.
- تعطيل التحقق في مسارات AJAX أو API.
- تسجيل الرموز أو تمريرها في عناوين URL.

## مراجع ومفاهيم دلالية

الكلمة المفتاحية: حماية CSRF. المفاهيم المرتبطة: Cross-Site Request Forgery وSameSite وSynchronizer Token وOrigin Validation وSession Cookies.

- [OWASP CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
- [MDN — Set-Cookie: SameSite](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Set-Cookie#samesitesamesite-value)
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
