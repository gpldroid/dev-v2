---
date: "2026-12-19T13:00:00+00:00"
title: "استخدام Worker Threads للمهام الثقيلة في Node.js"
description: "متى تنقل الحسابات المكثفة إلى Worker Threads في Node.js، وكيف تدير الرسائل والأخطاء والمهلات دون تعقيد غير ضروري."
aliases:
  - "/blog/articles/2026-12-19-nodejs-worker-threads-cpu-tasks.html"
url: "/web-development/2026-12-19-nodejs-worker-threads-cpu-tasks/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["Node.js", "Worker Threads", "Concurrency", "CPU Bound", "JavaScript", "Performance", "تطوير الويب والبرمجة"]
type: blog
draft: false
---

يتميز Node.js بقدرته على التعامل مع عدد كبير من عمليات الإدخال والإخراج غير المتزامنة، لكن ذلك لا يجعل الحسابات المكثفة على JavaScript مجانية. ضغط البيانات أو معالجة الصور أو حسابات التشفير المتكررة قد تشغل خيط التنفيذ الرئيسي وتؤخر الطلبات الأخرى. توفر Worker Threads وسيلة لتشغيل JavaScript في خيوط مستقلة عندما تكون المهمة مناسبة للتوازي.

## ميّز بين I/O وCPU

لا تنقل كل دالة بطيئة إلى Worker. استعلام قاعدة بيانات أو طلب HTTP ينتظر I/O غالباً يستفيد من APIs غير المتزامنة، بينما حلقة حسابية طويلة قد تحجب Event Loop. ابدأ بقياس CPU وEvent Loop Delay لتعرف نوع الاختناق.

| نوع المهمة | الخيار المعتاد | السبب |
|---|---|---|
| طلب HTTP أو قاعدة بيانات | APIs غير متزامنة | انتظار I/O لا يحتاج Worker عادة |
| حساب متكرر طويل | Worker Threads | نقل تنفيذ JavaScript المكثف |
| تنفيذ أمر نظامي | Child Process أو API مناسبة | عزل عملية خارجية |
| توزيع عمل على أجهزة متعددة | Queue أو خدمة موزعة | Worker Threads تعمل داخل عملية واحدة |

## أنشئ Worker بسيطاً

يمكن وضع كود العامل في ملف مستقل، واستقبال الرسائل عبر `parentPort`. المثال التالي يوضح توزيع عملية حسابية، وليس وصفة لاستخدام Worker لكل طلب:

```js
// worker.js
import { parentPort } from "node:worker_threads";

parentPort.on("message", ({ limit }) => {
  let total = 0;
  for (let i = 0; i < limit; i++) total += i;
  parentPort.postMessage(total);
});
```

```js
// main.js
import { Worker } from "node:worker_threads";

function calculate(limit) {
  return new Promise((resolve, reject) => {
    const worker = new Worker(new URL("./worker.js", import.meta.url));
    worker.once("message", resolve);
    worker.once("error", reject);
    worker.once("exit", (code) => {
      if (code !== 0) reject(new Error(`Worker stopped: ${code}`));
    });
    worker.postMessage({ limit });
  });
}
```

في تطبيق إنتاجي، أضف معالجة تمنع حسم Promise مرتين، وتعامل مع خروج العامل برمز صفر قبل وصول النتيجة، وحدد تحققاً لقيمة `limit`. المثال مختصر لتوضيح واجهة الرسائل وليس مكتبة Pool جاهزة.

## افهم تكلفة الرسائل والبيانات

ترسل الرسائل عادة عبر structured clone، وقد تكون عملية نسخ كائنات كبيرة مكلفة. إذا كانت البيانات قابلة للنقل، يمكن استخدام Transferable Objects مثل ArrayBuffer لنقل الملكية بدلاً من نسخها. أما SharedArrayBuffer فيتيح مشاركة الذاكرة ويتطلب تنسيقاً صحيحاً لتجنب حالات السباق.

لا ترسل كائنات ضخمة ذهاباً وإياباً دون قياس. صمم رسالة صغيرة تحمل معرف المهمة والبيانات الضرورية، وأعد نتيجة قابلة للتسلسل. لا تشارك بيانات اعتماد أو أسراراً مع Worker إذا لم تكن هناك حاجة واضحة.

## استخدم Pool بدلاً من إنشاء عامل لكل مهمة

إنشاء Worker لكل طلب قد يضيف كلفة بدء واستهلاك ذاكرة وتبديل سياق. في الأحمال المتكررة، استخدم مجموعة محدودة من العمال، مع طابور ذي حد أقصى وسياسة رفض أو انتظار. اضبط حجم المجموعة وفق عدد الأنوية ونوع الحمل والموارد المتاحة، ولا تفترض أن العدد الأكبر أسرع دائماً.

راقب طول الطابور وزمن الانتظار وزمن التنفيذ ومعدل فشل العمال. إذا امتلأ الطابور، طبّق Backpressure على الطبقة التي تستقبل المهام بدلاً من قبول عمل لا يمكن تنفيذه في وقت مناسب.

## تعامل مع الأخطاء والإلغاء

استمع إلى `error` و`messageerror` و`exit`، وحدد ما يحدث للمهام التي كانت مسندة إلى عامل توقف فجأة. ضع مهلة لكل مهمة، لكن تذكر أن انتهاء Promise بالمهلة لا يوقف كود العامل تلقائياً. استخدم آلية إلغاء تعاونية عبر الرسائل أو `worker.terminate()` عند الضرورة، مع فهم أن الإنهاء القسري قد يقطع المهمة.

لا تعاود تنفيذ مهمة غير idempotent تلقائياً بعد انهيار العامل؛ قد تكون نفذت أثراً جانبياً قبل توقفه. صمم المهمة لتكون قابلة لإعادة المحاولة أو احفظ حالة التنفيذ بشكل واضح.

## قس الفائدة قبل اعتمادها

قارن التنفيذ على الخيط الرئيسي مع Worker Pool تحت حمل ممثل. قس زمن الاستجابة وCPU والذاكرة وزمن بدء العامل وكلفة نقل البيانات. قد لا تستفيد المهام القصيرة أو الصغيرة من Workers بسبب كلفة التنسيق. احتفظ بالحل الأبسط إذا لم يظهر تحسن قابل للقياس.

للمزيد، راجع [تشخيص بطء تطبيقات Node.js واستهلاك الذاكرة](/blog/articles/2026-12-19-nodejs-performance-event-loop-memory.html)، و[استخدام Streams لمعالجة البيانات تدريجياً](/blog/articles/2026-12-19-nodejs-streams-backpressure.html)، و[معالجة الأخطاء غير المتزامنة في Node.js](/blog/articles/2026-12-19-nodejs-async-error-handling.html).

**مصادر رسمية**

- [Node.js Worker Threads](https://nodejs.org/api/worker_threads.html) — إنشاء العمال والرسائل والبيانات المنقولة.
- [Node.js Diagnostics](https://nodejs.org/en/learn/diagnostics) — قياس وتشخيص سلوك التطبيق.
- [MDN Structured Clone Algorithm](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Structured_clone_algorithm) — أنواع البيانات التي يمكن نسخها عبر الرسائل.

**المفاهيم الدلالية:** Node.js Worker Threads، CPU-bound Tasks، Worker Pool، Event Loop، Transferable Objects، SharedArrayBuffer، Concurrency.
