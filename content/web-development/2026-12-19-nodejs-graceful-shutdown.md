---
date: "2026-12-19T12:00:00+00:00"
title: "الإيقاف الآمن لتطبيقات Node.js دون فقد الطلبات"
description: "خطوات تنفيذ Graceful Shutdown في Node.js للتعامل مع SIGTERM والطلبات النشطة وإغلاق الاتصالات والموارد ضمن مهلة."
aliases:
  - "/blog/articles/2026-12-19-nodejs-graceful-shutdown.html"
url: "/web-development/2026-12-19-nodejs-graceful-shutdown/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["Node.js", "Graceful Shutdown", "SIGTERM", "HTTP Server", "Operations", "Reliability", "تطوير الويب والبرمجة"]
type: blog
draft: false
---

لا تنتهي حياة خدمة Node.js دائماً بسبب خطأ. قد يطلب نظام النشر إيقاف النسخة القديمة بعد تشغيل نسخة جديدة، أو يعيد مدير العمليات تشغيل الخدمة، أو تتطلب الصيانة إغلاقاً منظماً. إذا أنهت العملية فوراً، فقد تنقطع طلبات قيد التنفيذ أو تبقى معاملات وموارد غير مغلقة. يهدف Graceful Shutdown إلى إيقاف استقبال العمل الجديد، وإكمال العمل الجاري ضمن مهلة، ثم إغلاق الموارد.

## حدد ما الذي يجب إغلاقه

ابدأ بحصر الموارد التي يملكها التطبيق: HTTP server، اتصالات قاعدة البيانات، مستهلكو الطوابير، اتصالات WebSocket، مؤقتات دورية، ومهام خلفية. لا تغلق موارد لا يملكها التطبيق ولا تنفذ عملية الإغلاق مرتين عند وصول SIGTERM وSIGINT معاً.

رتب الإغلاق بحسب الاعتماديات. أوقف استقبال طلبات جديدة أولاً، ثم انتظر الطلبات والمهام النشطة، وبعدها أغلق الاتصالات التي تعتمد عليها تلك المهام. إذا أغلقت قاعدة البيانات قبل انتهاء الطلبات فقد تتحول عملية الإيقاف نفسها إلى مصدر أخطاء.

## تعامل مع إشارات النظام

تصل إشارات مثل SIGTERM غالباً من مدير الحاويات أو منصة النشر، بينما يرسل SIGINT عادة عند مقاطعة التشغيل من الطرفية. سجّل معالجاً واحداً يستدعي دالة إيقاف مشتركة، واجعلها idempotent حتى لا يبدأ مساران متزامنان في إغلاق الموارد.

```js
let shutdownPromise;

function requestShutdown(signal) {
  if (shutdownPromise) return shutdownPromise;

  shutdownPromise = shutdown(signal);
  return shutdownPromise;
}

process.on("SIGTERM", () => void requestShutdown("SIGTERM"));
process.on("SIGINT", () => void requestShutdown("SIGINT"));
```

المثال يوضح منع تكرار بدء الإغلاق؛ أضف معالجة رفض `shutdownPromise` في التطبيق الفعلي حتى لا تتحول أخطاء الإغلاق إلى رفض غير معالج.

## أوقف استقبال الطلبات الجديدة

احتفظ بمرجع HTTP Server الذي أعاده `listen()`، ثم استخدم `server.close()` لإيقاف قبول اتصالات جديدة وانتظار الاتصالات القائمة وفق سلوك إصدار Node.js المستخدم. أرسل readiness status غير جاهز قبل الإغلاق إذا كانت المنصة تستخدم فحوص صحة لتوجيه المرور.

```js
const server = app.listen(port);

async function stopHttpServer() {
  await new Promise((resolve, reject) => {
    server.close((error) => error ? reject(error) : resolve());
  });
}
```

راجع سلوك `closeAllConnections()` و`closeIdleConnections()` في إصدار Node.js الذي تعتمد عليه قبل استخدامها؛ لا تستخدم الإغلاق القسري كخطوة أولى لأنه قد يقطع طلبات نشطة. اتصالات WebSocket والترقيات تحتاج معالجة منفصلة بحسب مكتبتك.

## انتظر العمل الجاري ضمن مهلة

حدد زمناً أقصى للإغلاق يتوافق مع مهلة المنصة. إذا لم تنته الطلبات خلاله، سجّل ما بقي نشطاً ثم انتقل إلى سياسة الإنهاء المحددة. لا تجعل المهلة مفتوحة إلى الأبد؛ عملية نشر عالقة قد تمنع استبدال النسخة.

```js
function withTimeout(promise, ms) {
  let timer;
  return Promise.race([
    promise,
    new Promise((_, reject) => {
      timer = setTimeout(() => reject(new Error("SHUTDOWN_TIMEOUT")), ms);
    })
  ]).finally(() => clearTimeout(timer));
}
```

هذا النمط يحدد مهلة انتظار Promise، لكنه لا يلغي العملية الأصلية تلقائياً. يجب أن تتعاون المهام الخلفية مع AbortSignal أو آلية إيقاف خاصة بها حتى تتوقف فعلياً.

## أغلق الموارد بترتيب واضح

بعد توقف استقبال الطلبات وانتهاء العمل النشط، أغلق اتصالات قاعدة البيانات ومستهلكي الطوابير والمؤقتات. استخدم `try/finally` أو اجمع نتائج الإغلاق حتى لا يمنع فشل مورد واحد محاولة إغلاق الموارد الأخرى. سجّل كل مرحلة ونتيجتها دون تضمين أسرار الاتصال.

| المرحلة | الإجراء | معيار النجاح |
|---|---|---|
| 1 | إعلان عدم الجاهزية | توقف توجيه طلبات جديدة |
| 2 | إغلاق HTTP listener | لا تُقبل اتصالات جديدة |
| 3 | انتظار العمل النشط | انتهاء الطلبات ضمن المهلة |
| 4 | إيقاف العمال والمستهلكين | لا توجد مهام جديدة |
| 5 | إغلاق قواعد البيانات | تحرير الاتصالات |
| 6 | إنهاء العملية | خروج برمز يعكس النتيجة |

## اختبر سيناريوهات الإيقاف

اختبر SIGTERM أثناء طلب بطيء، وإيقافاً أثناء مهمة خلفية، ووصول الإشارتين معاً، وفشل قاعدة البيانات أثناء الإغلاق، وانتهاء المهلة. تحقق من أن الطلبات الجديدة لا تدخل بعد بدء الإيقاف، وأن الموارد تغلق مرة واحدة، وأن العملية لا تترك ملفات أو اتصالات معلقة.

راجع [اختبار REST API في Node.js](/blog/articles/2026-12-18-nodejs-rest-api-testing-node-test-supertest.html)، و[معالجة الأخطاء غير المتزامنة في Node.js](/blog/articles/2026-12-19-nodejs-async-error-handling.html)، و[تشخيص بطء تطبيقات Node.js](/blog/articles/2026-12-19-nodejs-performance-event-loop-memory.html) لتكملة الاختبارات ومراقبة المهلات.

**مصادر رسمية**

- [Node.js Process Signals](https://nodejs.org/api/process.html#signal-events) — استقبال إشارات النظام وسلوكها.
- [Node.js HTTP Server](https://nodejs.org/api/http.html#serverclosecallback) — إغلاق الخادم واتصالات HTTP.
- [Node.js Process Exit](https://nodejs.org/api/process.html#event-exit) — سلوك خروج العملية.

**المفاهيم الدلالية:** Graceful Shutdown، Node.js SIGTERM، SIGINT، HTTP Server Close، Readiness، Active Requests، Process Lifecycle.
