---
date: "2026-12-19T09:00:00+00:00"
title: "معالجة الأخطاء غير المتزامنة في Node.js"
description: "دليل عملي لفهم أخطاء Promise وasync/await، ومعالجة الرفض، وضبط المهلات وإلغاء العمليات في تطبيقات Node.js."
aliases:
  - "/blog/articles/2026-12-19-nodejs-async-error-handling.html"
url: "/web-development/2026-12-19-nodejs-async-error-handling/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["Node.js", "JavaScript", "async/await", "Promises", "Error Handling", "Backend", "تطوير الويب والبرمجة"]
type: blog
draft: false
---

تظهر أخطاء JavaScript غير المتزامنة في توقيت مختلف عن لحظة استدعاء الدالة. لذلك لا يكفي وضع `try/catch` حول كل سطر؛ يجب فهم أين يتحول الخطأ إلى رفض Promise، وأي طبقة مسؤولة عن التقاطه، ومتى ينبغي إبلاغ المستدعي أو إنهاء العملية. يشرح هذا الدليل أنماطاً عملية لتجنب الوعود المرفوضة غير المعالجة والأخطاء التي تختفي داخل callbacks.

## افهم مسار الخطأ

الدالة التي تستخدم `async` تعيد Promise دائماً. إذا رمت خطأً، يتحول ذلك إلى رفض للـ Promise، ويمكن التقاطه عبر `await` داخل `try/catch` أو عبر `.catch()` على السلسلة. أما الخطأ الذي يقع داخل callback لا ينتظرها Promise تلقائياً، ولذلك يجب أن تعرف عقد المكتبة التي تستدعيها.

```js
async function loadProfile(id) {
  const response = await fetchProfile(id);
  if (!response) throw new Error("PROFILE_NOT_FOUND");
  return response;
}

try {
  const profile = await loadProfile("u-42");
  console.log(profile);
} catch (error) {
  logger.error({ err: error }, "Unable to load profile");
  throw error; // دع الطبقة الأعلى تقرر الاستجابة
}
```

لا تلتقط الخطأ ثم تواصل التنفيذ بقيمة افتراضية إلا إذا كان ذلك سلوكاً مقصوداً وآمناً. إرجاع `null` بعد فشل قاعدة البيانات مثلاً قد يجعل الطبقة التالية تفسر الفشل على أنه سجل غير موجود.

## اختر Promise combinator المناسب

تحدد طريقة تجميع الوعود سياسة الفشل والانتظار. لا تستخدم `Promise.all` لمجموعة تحتاج إلى جمع نتائج كل المهام حتى عند فشل بعضها.

| الأداة | السلوك | الاستخدام |
|---|---|---|
| `Promise.all` | يرفض عند أول رفض ملحوظ | مهام يجب أن تنجح جميعاً |
| `Promise.allSettled` | ينتظر الجميع ويعيد نتيجة كل مهمة | تقارير مستقلة أو عمليات جزئية |
| `Promise.any` | ينجح عند أول نجاح | بدائل مستقلة لخدمة واحدة |
| `Promise.race` | يحسم بأول نتيجة أو رفض | سباق مهلة مع عملية، مع إدارة الإلغاء |

مثال على جمع نتائج مستقلة:

```js
const results = await Promise.allSettled([
  refreshSearchIndex(),
  sendDigest(),
  updateMetrics()
]);

for (const result of results) {
  if (result.status === "rejected") {
    logger.warn({ err: result.reason }, "Background task failed");
  }
}
```

لا يعني استخدام `Promise.allSettled` أن الفشل أصبح غير مهم؛ بل أصبحت مسؤولاً عن فحص كل نتيجة وتحديد ما إذا كان يجب إعادة المحاولة أو إطلاق تنبيه.

## لا تترك الرفض بلا مالك

في Node.js يجب أن يكون لكل Promise مرفوضة مسار معالجة واضح. اربط `.catch()` بالمهام التي لا تنتظرها، أو خزّنها وانتظرها في طبقة مسؤولة. لا تستخدم `void someAsyncTask()` لإخفاء التحذير إلا إذا أرفقت معالجة صريحة للفشل.

```js
function scheduleRefresh() {
  void refreshCache().catch((error) => {
    logger.error({ err: error }, "Cache refresh failed");
  });
}
```

معالجات `process.on("unhandledRejection")` مفيدة للمراقبة والتشخيص على مستوى العملية، لكنها ليست بديلاً عن معالجة الأخطاء قرب مصدرها. لا تفترض أن بإمكان التطبيق الاستمرار بأمان بعد خطأ غير متوقع؛ سجل السياق غير الحساس، وأوقف الخدمة بطريقة منظمة إذا أصبحت سلامة الحالة غير مضمونة.

## اضبط المهلات وإلغاء العمل

قد تبقى العملية معلقة بسبب خدمة خارجية بطيئة. استخدم مهلة محددة، ومرر `AbortSignal` إلى الواجهات التي تدعمه. المهلة لا توقف كل عملية تلقائياً؛ يجب أن تتعاون الدالة أو المكتبة مع إشارة الإلغاء.

```js
const controller = new AbortController();
const timeout = setTimeout(() => controller.abort(), 5_000);

try {
  const response = await fetch(url, { signal: controller.signal });
  if (!response.ok) throw new Error(`HTTP_${response.status}`);
  return await response.json();
} finally {
  clearTimeout(timeout);
}
```

فرّق في السجلات بين timeout وabort الذي طلبه المستخدم وبين خطأ الشبكة. هذا التفريق يجعل المراقبة أكثر فائدة ويمنع إعادة المحاولة العمياء لعملية ألغيت عمداً.

## ابنِ سياسة موحدة للطبقات

اجعل طبقة البيانات تضيف سياقاً مفيداً ثم تعيد الخطأ، وطبقة الخدمة تقرر إن كان يمكن التعافي، وطبقة HTTP تحول الأخطاء المعروفة إلى استجابات عامة آمنة. لا ترسل stack trace أو تفاصيل قاعدة البيانات إلى العميل. استخدم رمز خطأ ثابتاً ورسالة مناسبة، وسجّل التفاصيل داخلياً مع request ID.

| الطبقة | مسؤوليتها |
|---|---|
| Adapter / Repository | التقاط أخطاء المزود وإضافة سياق دون إخفاء السبب |
| Service | تحديد التعافي أو إعادة المحاولة أو فشل العملية |
| HTTP Handler | تحويل الخطأ إلى status ورسالة آمنة |
| Process | تسجيل الفشل غير المتوقع وإيقاف منظم عند الضرورة |

راجع أيضاً [تصميم REST API والتحقق من المدخلات في Node.js](/blog/articles/2026-12-18-nodejs-rest-api-design-validation-errors.html)، و[اختبار REST API باستخدام node:test وSupertest](/blog/articles/2026-12-18-nodejs-rest-api-testing-node-test-supertest.html)، و[تأمين REST API والمصادقة والصلاحيات](/blog/articles/2026-12-18-rest-api-security-auth-cors-rate-limiting.html).

## اختبر حالات الفشل عمداً

اختبر رفض Promise، وانتهاء المهلة، وفشل خدمة خارجية، وإلغاء الطلب، وفشل إحدى مهام المجموعة. تأكد من أن كل عملية خلفية تسجل فشلها، وأن العميل لا يحصل على تفاصيل داخلية، وأن الاختبار لا يترك مؤقتات أو اتصالات مفتوحة.

**مصادر رسمية**

- [Node.js Errors](https://nodejs.org/api/errors.html) — أنواع الأخطاء وسلوكها في Node.js.
- [MDN: Using Promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises) — سلاسل الوعود وتجميعها ومعالجة الرفض.
- [Node.js Process](https://nodejs.org/api/process.html) — أحداث العملية المتعلقة بالأخطاء غير المعالجة.

**المفاهيم الدلالية:** Node.js، JavaScript Promises، async/await، unhandled rejection، Promise.allSettled، AbortController، timeout، Error Handling.
