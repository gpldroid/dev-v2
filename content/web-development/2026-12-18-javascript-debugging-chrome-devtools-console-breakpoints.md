---
date: "2026-12-18T10:00:00+00:00"
title: "تشخيص أخطاء JavaScript باستخدام Console وBreakpoints في Chrome DevTools"
description: "دليل تطبيقي لتتبع أخطاء JavaScript وفهم Call Stack وفحص المتغيرات باستخدام أدوات Chrome DevTools."
aliases:
  - "/blog/articles/2026-12-18-javascript-debugging-chrome-devtools-console-breakpoints.html"
url: "/web-development/2026-12-18-javascript-debugging-chrome-devtools-console-breakpoints/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["JavaScript", "Chrome DevTools", "Debugging", "Console", "Breakpoints", "أدوات المطورين"]
type: blog
draft: false
---

عندما يتوقف زر عن العمل أو لا تظهر بيانات بعد إرسال نموذج، قد يكون أول رد فعل هو إضافة `console.log` في أماكن كثيرة. هذه الطريقة مفيدة أحياناً، لكنها تتحول سريعاً إلى تخمين إذا لم نعرف أي جزء من التنفيذ نراقب.

يوفر Chrome DevTools أدوات تساعدك على الانتقال من ملاحظة العرض إلى تحديد السطر والبيانات التي أدت إلى المشكلة. في هذا الدليل سنستخدم Console وSources ونقاط التوقف Breakpoints ضمن سيناريو صغير، ثم نضع خطوات قابلة للتكرار عند فحص أي خطأ.

## ابدأ بإعادة إنتاج المشكلة

قبل فتح أدوات المطور، اكتب وصفاً قصيراً لما يحدث: ما الإجراء الذي ينفذه المستخدم؟ ما النتيجة المتوقعة؟ ما النتيجة الفعلية؟ وهل يظهر الخطأ في كل مرة أم في حالة معينة؟

افتح الصفحة ثم DevTools من قائمة المتصفح أو اختصار لوحة المفاتيح المناسب لنظامك. من تبويب Console، راقب الرسائل الحمراء والتحذيرات. انقر على رابط الملف ورقم السطر في الرسالة للانتقال إلى المصدر عندما يكون متاحاً.

لا تفترض أن أول خطأ ظاهر هو السبب الجذري دائماً. قد يكون خطأ سابقاً منع تهيئة جزء من التطبيق، بينما الرسائل اللاحقة مجرد نتائج جانبية.

## اقرأ رسالة الخطأ وCall Stack

مثال:

```text
TypeError: Cannot read properties of null (reading 'addEventListener')
```

تعني الرسالة أن الكود حاول استدعاء `addEventListener` على قيمة `null`. قد يكون العنصر غير موجود في الصفحة، أو أن السكربت نُفذ قبل إنشاء العنصر، أو أن المحدد لا يطابق HTML الحالي.

افحص السطر المشار إليه ثم ارجع إلى Call Stack. يعرض تسلسل الاستدعاءات التي قادت إلى الموضع الحالي. ابدأ من أول إطار تابع لكود المشروع، وتجاهل أطر المكتبات مؤقتاً إذا لم تكن مرتبطة بالمشكلة.

يمكنك حماية موضع ربط الحدث والتحقق من العنصر:

```js
const submitButton = document.querySelector("[data-submit]");

if (!submitButton) {
  console.warn("Submit button was not found on this page.");
} else {
  submitButton.addEventListener("click", () => {
    console.info("Submit button click received.");
  });
}
```

هذا المثال يوضح التحقق من وجود العنصر، لكنه لا يغني عن فهم سبب غيابه. إذا كان العنصر مطلوباً في صفحة بعينها، فتحقق من بنية HTML وطريقة تحميل السكربت بدلاً من إخفاء المشكلة برسالة تحذير فقط.

## استخدم Breakpoints لإيقاف التنفيذ

افتح تبويب Sources وابحث عن ملف JavaScript. في لوحة المصدر، انقر بجانب رقم السطر لإضافة Breakpoint. عند وصول التنفيذ إلى السطر، يتوقف المتصفح مؤقتاً ويعرض القيم المتاحة في Scope.

الأدوات الأساسية أثناء التوقف:

- **Resume:** استكمال التنفيذ حتى نقطة التوقف التالية.
- **Step over:** تنفيذ السطر الحالي دون الدخول إلى الدوال التي يستدعيها.
- **Step into:** الدخول إلى الدالة المستدعاة.
- **Step out:** الخروج من الدالة الحالية.
- **Scope:** استعراض المتغيرات المحلية والنطاقات المحيطة.
- **Watch:** متابعة تعبير أو قيمة أثناء التنقل بين الأسطر.

استخدم Breakpoint قبل السطر الذي تشك فيه، ثم تقدم خطوة بخطوة. راقب القيم الفعلية، ولا تعتمد على القيمة التي تتوقعها من قراءة الكود فقط.

## مثال عملي: لماذا لا يتم تحديث قائمة النتائج؟

لنفترض أن التطبيق يستقبل بيانات من واجهة API ثم يعرضها:

```js
async function loadProducts() {
  const response = await fetch("/api/products");
  const products = await response.json();

  renderProducts(products);
}

function renderProducts(products) {
  const list = document.querySelector("#products");

  list.innerHTML = products
    .map((product) => `<li>${product.name}</li>`)
    .join("");
}
```

إذا لم تظهر القائمة، افحص التنفيذ بالترتيب:

1. ضع نقطة توقف عند استدعاء `fetch`.
2. تحقق من عنوان الطلب ومن تبويب Network لمعرفة حالة HTTP.
3. انتقل بعد `await response.json()` وافحص قيمة `products`.
4. تأكد من أن البيانات مصفوفة وأن كل عنصر يحتوي على `name`.
5. ضع نقطة توقف داخل `renderProducts`.
6. افحص قيمة `list`؛ إذا كانت `null)، فالمشكلة قد تكون في محدد HTML أو توقيت التنفيذ.

في كود الإنتاج، أضف معالجة أخطاء واضحة:

```js
async function loadProducts() {
  try {
    const response = await fetch("/api/products");

    if (!response.ok) {
      throw new Error(`Request failed: ${response.status}`);
    }

    const products = await response.json();

    if (!Array.isArray(products)) {
      throw new TypeError("Expected the API to return an array.");
    }

    renderProducts(products);
  } catch (error) {
    console.error("Could not load products:", error);
    const errorNode = document.querySelector("#products-error");

    if (errorNode) {
      errorNode.textContent = "تعذر تحميل المنتجات. حاول مرة أخرى.";
    }
  }
}
```

يفترض المثال وجود عنصر يحمل `id="products-error"` في الصفحة. في التطبيق الحقيقي، اعرض رسالة مناسبة لتجربة المستخدم ولا تكتف بتسجيل الخطأ في Console.

## راقب الأحداث دون إغراق Console

إذا كانت المشكلة مرتبطة بزر أو نموذج، استخدم Event Listener Breakpoints من لوحة Sources. يمكنك إيقاف التنفيذ عند وقوع أحداث مثل النقر أو إرسال النموذج، ثم تتبع الدالة التي تعاملت معها.

يمكنك أيضاً استخدام `console.table` لعرض مجموعة سجلات:

```js
console.table(
  products.map(({ id, name, price }) => ({ id, name, price }))
);
```

واحذف رسائل التشخيص المؤقتة قبل الدمج، أو استبدلها بنظام تسجيل مناسب إذا كانت مطلوبة فعلاً. لا تسجل كلمات المرور أو رموز الجلسات أو بيانات المستخدم الحساسة.

## افصل أخطاء JavaScript عن أخطاء الشبكة

ليس كل فشل في الصفحة سببه JavaScript. افتح تبويب Network وتحقق من: هل تم إرسال الطلب؟ ما حالة الاستجابة؟ هل أعاد الخادم JSON أم صفحة خطأ HTML؟ هل منع المتصفح الطلب بسبب CORS؟ وهل فشل تحميل ملف JavaScript نفسه؟

للتعمق في قراءة الطلبات وأوقاتها، راجع [شرح Network Waterfall في Chrome DevTools](/blog/articles/2026-12-14-chrome-devtools-network-waterfall-debugging.html).

## قائمة فحص سريعة

- أستطيع إعادة إنتاج الخطأ بخطوات ثابتة.
- قرأت رسالة Console والسطر المرتبط بها.
- راجعت Call Stack وحددت أول إطار من كود المشروع.
- استخدمت Breakpoint لفحص القيم وقت التنفيذ.
- تحققت من استجابة الشبكة عند وجود طلب API.
- عالجت السبب بدلاً من إسكات الخطأ.
- أزلت سجلات التشخيص غير المطلوبة ولم أكشف بيانات حساسة.

## مقارنة أدوات تشخيص JavaScript

| الأداة | أفضل استخدام | ما الذي تكشفه؟ | البديل أو الأداة المكملة |
|---|---|---|---|
| Console وconsole.table | فحص قيمة أو تسجيل خطأ سريع | الرسائل والقيم وبنية البيانات | Breakpoints عندما تحتاج معرفة كيف وصلت القيمة إلى الحالة الحالية |
| Line Breakpoint | التوقف عند سطر معروف | القيم المحلية وتسلسل التنفيذ | Conditional Breakpoint إذا كانت المشكلة تظهر مع بيانات محددة |
| Watch وScope | متابعة متغيرات أثناء التوقف | تغير الحالة والنطاقات | Console لتجربة تعبير سريع |
| Network | فحص طلبات API والملفات | حالة HTTP والمدة والاستجابة | Console لقراءة الاستثناءات الناتجة عن الطلب |
| Event Listener Breakpoints | تتبع حدث مثل click أو submit | موضع تنفيذ معالج الحدث | البحث عن المستمع في مصدر JavaScript |

لا توجد أداة أفضل في كل الحالات: ابدأ بـConsole لتحديد الإشارة، واستخدم Breakpoint لفهم السبب داخل الكود، وافتح Network إذا كانت البيانات تأتي من الخادم. تجنب ترك سجلات تحتوي على رموز وصول أو بيانات شخصية.

## روابط داخلية لمواضيع مرتبطة

- إذا كان الخلل يظهر في التخطيط أو تفاعل الواجهة بعد تعديل التنسيق، راجع [تنظيم CSS باستخدام Cascade وSpecificity وCSS Variables](/blog/articles/2026-12-18-css-architecture-cascade-specificity-variables.html).
- عند تتبع طلبات API، أكمل مع [تحليل Network Waterfall في Chrome DevTools](/blog/articles/2026-12-14-chrome-devtools-network-waterfall-debugging.html).
- إذا كان الاختبار يشمل نماذج خلفية، راجع [حماية نماذج PHP والتحقق من المدخلات](/blog/articles/secure-php-forms-input-validation.html).

## مراجع رسمية موثوقة

- [Chrome for Developers: Debug JavaScript](https://developer.chrome.com/docs/devtools/javascript/) — سير عمل تصحيح الأخطاء في DevTools.
- [Chrome for Developers: Pause your code with breakpoints](https://developer.chrome.com/docs/devtools/javascript/breakpoints/) — أنواع نقاط التوقف ومتى تستخدم.
- [Chrome for Developers: Sources panel](https://developer.chrome.com/docs/devtools/sources/) — أدوات المصدر والتنفيذ خطوة بخطوة.

تساعدك مصطلحات **JavaScript Debugging** و**Chrome DevTools** و**Console** و**Call Stack** و**Breakpoints** و**Network Requests** على تحديد نوع المشكلة واختيار أداة الفحص المناسبة بدلاً من إضافة console.log عشوائياً.


## الخلاصة

التصحيح الجيد لا يعني إضافة مزيد من رسائل الطباعة، بل جمع دليل صغير في كل خطوة: رسالة الخطأ، موضع التنفيذ، القيم الفعلية، ثم نتيجة الطلب إن وجد. استخدم Console لاكتشاف الإشارة الأولى، وBreakpoints لفهم مسار التنفيذ، وNetwork لفصل مشاكل المتصفح عن مشاكل الخادم. بهذه الطريقة يصبح إصلاح الخطأ قابلاً للتفسير والاختبار بدلاً من الاعتماد على التخمين.
