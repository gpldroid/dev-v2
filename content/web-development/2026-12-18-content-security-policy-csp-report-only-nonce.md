---
date: "2026-12-18T16:20:00+00:00"
title: "تطبيق Content Security Policy في الموقع باستخدام Report-Only وNonces"
description: "تعرف إلى CSP وReport-Only وNonce وHash، وخطة تدريجية لاكتشاف مصادر السكربتات ثم فرض سياسة تقلل مخاطر XSS."
aliases:
  - "/blog/articles/2026-12-18-content-security-policy-csp-report-only-nonce.html"
url: "/web-development/2026-12-18-content-security-policy-csp-report-only-nonce/"
authors: ["عماد لمراني"]
categories: ["أمن المواقع والتطبيقات"]
tags: ["Content Security Policy", "CSP", "XSS", "Nonce", "Security Headers", "Web Security", "أمن المواقع والتطبيقات"]
type: blog
draft: false
---

Content Security Policy أو CSP ترويسة أمنية تسمح للموقع بتحديد المصادر التي يمكن للمتصفح تحميل السكربتات والأنماط والصور والموارد الأخرى منها. تساعد السياسة المصممة جيداً على تقليل أثر بعض هجمات Cross-Site Scripting (XSS)، لكنها ليست بديلاً عن ترميز المخرجات والتحقق من المدخلات أو إصلاح سبب الثغرة. التحدي العملي هو أن سياسة متشددة تطبق فجأة قد توقف وظائف الموقع؛ لذلك ابدأ بالمراقبة ثم انتقل إلى الفرض التدريجي.

## افهم كيف تعمل CSP

يرسل الخادم ترويسة `Content-Security-Policy` مع الاستجابة، ويقرأ المتصفح التوجيهات لتحديد المصادر المسموح بها. من أهم التوجيهات:

| التوجيه | ما الذي يتحكم به | مثال |
|---|---|---|
| default-src | المصدر الافتراضي لمعظم أنواع الموارد | 'self' |
| script-src | مصادر JavaScript | 'self' مع nonce |
| style-src | مصادر CSS | 'self' |
| img-src | الصور | 'self' data: |
| font-src | الخطوط | 'self' |
| connect-src | fetch وXHR وWebSocket | نطاق API محدد |
| frame-ancestors | المواقع التي يمكنها تضمين الصفحة | 'none' أو نطاق موثوق |
| object-src | إضافات object/embed | 'none' |

التوجيهات ليست قائمة واحدة تناسب كل المواقع. ابدأ بحصر الأصول الفعلية: ملفات JavaScript وCSS والخطوط والصور وواجهات API والتحليلات ومقاطع الفيديو والإطارات المضمنة. لا تضف `https:` أو `*` لمجرد إسكات الأخطاء؛ فهذا يوسع الثقة إلى مصادر أكثر من اللازم.

## ابدأ بوضع Report-Only

تسمح ترويسة `Content-Security-Policy-Report-Only` باكتشاف المخالفات دون منع الموارد. استخدمها على بيئة staging أولاً، ثم على نسبة من الزيارات أو على نطاق مناسب قبل الإنتاج الكامل. راقب التقارير لتعرف ما الذي ستمنعه السياسة، وميّز بين موارد الموقع المقصودة والموارد غير المتوقعة.

قد تحتوي التقارير على URL أو تفاصيل طلب؛ تعامل معها كسجلات تشغيلية قد تتضمن بيانات حساسة، وحدد الاحتفاظ والوصول إليها. بعض المتصفحات أو واجهات التقارير تختلف في دعمها، لذلك اختبر آلية التجميع التي تستخدمها ولا تفترض أن مجرد إضافة report-uri أو report-to يضمن وصول كل تقرير.

مثال سياسة مراقبة أولية توضح الفكرة، وليست سياسة جاهزة للنسخ إلى كل موقع:

```http
Content-Security-Policy-Report-Only: default-src 'self'; script-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'
```

قد تظهر مخالفات بسبب سكربتات inline أو مكتبات خارجية أو أدوات قياس. لا تنتقل إلى الفرض قبل فهم كل مخالفة ومعرفة هل المورد ضروري وكيف يمكن تحميله بأمان.

## استخدم Nonce للسكربتات المضمنة الضرورية

Nonce قيمة عشوائية يصدرها الخادم لكل استجابة، وتضاف إلى ترويسة CSP وإلى عنصر script المسموح به. يجب أن تكون القيمة غير قابلة للتخمين ومتغيرة لكل استجابة، وأن تستخدم القيمة نفسها في الترويسة وعنصر HTML في تلك الاستجابة فقط.

مثال توضيحي من جهة الخادم:

```php
<?php
$nonce = base64_encode(random_bytes(18));
header(
    "Content-Security-Policy: default-src 'self'; script-src 'self' 'nonce-{$nonce}'; object-src 'none'; base-uri 'self'"
);
?>
<script nonce="<?= htmlspecialchars($nonce, ENT_QUOTES, 'UTF-8') ?>">
  window.appConfig = { mode: "production" };
</script>
```

في التطبيق الفعلي، مرر nonce إلى القالب عبر آلية موثوقة، وامنع التخزين المؤقت من إعادة استخدام HTML مع nonce قديم دون ترويسة متطابقة. لا تنشئ nonce ثابتاً في ملف JavaScript أو إعدادات البناء؛ القيمة الثابتة تفقد الغرض الأمني.

## متى تستخدم Hash؟

يمكن استخدام hash للسماح بكتلة script أو style inline ثابتة دون السماح بكل السكربتات المضمنة. تحسب قيمة hash من المحتوى الدقيق، وأي تغيير في المسافات أو الأحرف يغير القيمة. يناسب ذلك كتل inline ثابتة لا تتغير لكل استجابة، بينما يكون nonce مناسباً عندما يولد الخادم محتوى inline ضرورياً ديناميكياً.

تجنب `'unsafe-inline'` في script-src كحل سريع؛ فهو يضعف الحماية من كثير من سيناريوهات XSS التي تحاول CSP الحد منها. لا تضف `'unsafe-eval'` إلا إذا كان هناك اعتماد تقني واضح وبعد تقييم البديل.

## انتقل إلى Enforcement تدريجياً

بعد جمع التقارير، أنشئ قائمة بالمصادر المطلوبة فعلاً. انقل الموارد الخارجية إلى استضافة محلية إن كان ذلك عملياً، أو اسمح بنطاق محدد بدلاً من wildcard. أضف nonce أو hash للكتل المضمنة، وراجع connect-src وframe-src بحسب الخدمات المستخدمة. ثم انشر السياسة على staging واختبر تسجيل الدخول والنماذج والبحث والتحليلات والوسائط والصفحات الديناميكية.

عند الانتقال إلى `Content-Security-Policy` العادية، راقب أخطاء Console ومؤشرات الوظائف المهمة. احتفظ بإمكانية الرجوع إلى Report-Only أو نسخة سياسة سابقة إذا ظهرت مشكلة، ولا تعتبر غياب تقارير المخالفة دليلاً كاملاً على انعدام XSS.

| النهج | مناسب عندما | اعتبارات |
|---|---|---|
| Report-Only | اكتشاف المخالفات قبل المنع | لا يمنع المورد فعلياً |
| Nonce | سكربت inline ديناميكي موثوق | قيمة عشوائية لكل استجابة |
| Hash | كتلة inline ثابتة | يتغير عند تعديل المحتوى |
| مصادر محددة | ملفات مستضافة على نطاقات معروفة | راجع سلسلة التوريد الخارجية |
| Enforcement | بعد الاختبار والمراجعة | قد يكسر موارد غير محصورة |

## CSP ليست دفاعاً وحيداً

استمر في ترميز المخرجات حسب السياق، والتحقق من المدخلات، واستخدام قوالب آمنة، وتحديث المكتبات، وتطبيق صلاحيات صحيحة. افحص ترويسات الأمان الأخرى مثل HSTS وX-Content-Type-Options وReferrer-Policy وفق بنية الموقع. إذا كان الموقع ثابتاً بالكامل ولا يولد HTML ديناميكياً، فقد تحتاج طريقة حقن nonce مختلفة أو سياسة تعتمد أكثر على hashes؛ لا تنسخ مثال PHP إلى استضافة لا تشغل PHP.

لفهم سياق الحماية الأوسع، راجع [إعداد Cloudflare WAF وRate Limiting لحماية المواقع](/blog/articles/2026-12-18-cloudflare-waf-rate-limiting-practical.html)، و[حماية نماذج PHP من SQL Injection وCSRF](/blog/articles/secure-php-forms-input-validation.html)، و[إدارة جلسات PHP والمصادقة والصلاحيات](/blog/articles/2026-12-18-php-sessions-authentication-authorization.html).

## المصادر الرسمية

- [MDN: Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/CSP) — شرح التوجيهات وآلية عمل CSP.
- [W3C: Content Security Policy Level 3](https://www.w3.org/TR/CSP3/) — مواصفة CSP وتفاصيل التوجيهات.
- [Google web.dev: Strict CSP](https://web.dev/articles/strict-csp) — إرشادات عملية لبناء سياسة صارمة باستخدام nonce أو hash.

**الكلمات المفتاحية والمفاهيم الدلالية:** Content Security Policy، CSP، CSP Report-Only، Nonce، Hash، script-src، default-src، frame-ancestors، XSS Mitigation، Security Headers، Inline Script، Enforcement، Browser Policy.
