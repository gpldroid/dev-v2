---
date: "2026-12-20T00:35:00+00:00"
title: "اختبار الواجهات وواجهات API باستخدام Chrome DevTools Local Overrides"
description: "استخدم Local Overrides لمحاكاة استجابات API وتعديل رؤوس HTTP محلياً، وRequest Blocking وThrottling لاختبار حالات الفشل والبطء."
aliases:
  - "/blog/articles/2026-12-20-chrome-devtools-local-overrides-request-blocking.html"
url: "/web-development/2026-12-20-chrome-devtools-local-overrides-request-blocking/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["Chrome DevTools", "Local Overrides", "Request Blocking", "API Mocking", "Network Testing", "Frontend Debugging", "أدوات المطورين"]
type: blog
draft: false
---

قد تحتاج إلى اختبار رسالة خطأ من API أو تعديل ترويسة HTTP أو معرفة كيف تتصرف الواجهة عندما يتعطل ملف JavaScript، لكن الخادم أو مزود الخدمة الخارجي لا يوفر الحالة التي تريدها. تتيح أدوات **Chrome DevTools Local Overrides** حفظ نسخة محلية من استجابة الشبكة وتقديمها بدلاً من المورد الأصلي عند إعادة التحميل، بينما تتيح **Request Blocking** وThrottling محاكاة غياب مورد أو بطء اتصاله.

هذه الأدوات مفيدة لتجربة إصلاح قبل تغيير الخادم أو نشر الكود. وهي تكمل [تحليل Network Waterfall في Chrome DevTools](/blog/articles/2026-12-14-chrome-devtools-network-waterfall-debugging.html) و[تحليل تغطية JavaScript وCSS](/blog/articles/2026-12-20-chrome-devtools-coverage-unused-code-audit.html)، ويمكن ربط نتائجها مع [تصحيح أخطاء الإنتاج باستخدام Source Maps](/blog/articles/2026-12-19-chrome-devtools-source-maps-production-debugging.html).

## متى تستخدم Local Overrides؟

استخدم Local Overrides عندما تريد تغيير محتوى ملف أو استجابة XHR/fetch أو ترويسة HTTP في متصفحك فقط، دون تعديل الخادم أو قاعدة البيانات. يحفظ DevTools نسخة من المورد في مجلد تختاره، ثم يعرض النسخة المحلية عند إعادة تحميل الصفحة بدلاً من الاستجابة الأصلية.

| الحالة | الأداة | الهدف |
|---|---|---|
| اختبار JSON بخطأ أو بيانات ناقصة | Override content | فحص حالة الواجهة |
| تجربة ترويسة Cache-Control | Override headers | فحص سلوك المتصفح |
| تجربة CSS دون نشر | Override content | مقارنة التصميم |
| محاكاة غياب ملف | Request Blocking | اختبار fallback |
| محاكاة اتصال بطيء | Throttling | قياس تجربة المستخدم |

توضح [وثائق Chrome DevTools Local Overrides](https://developer.chrome.com/docs/devtools/overrides) أن التغييرات تحفظ محلياً وتستمر عبر إعادة التحميل، وأن تفعيل Local Overrides يعطل Cache أثناء الاختبار. لذلك لا تقارن أرقام الأداء مع Cache طبيعي دون أخذ هذا القيد في الحسبان.

## جهّز مجلد Overrides واعترض المورد

افتح DevTools ثم Network، وابحث عن الطلب الذي تريد تغييره. اضغط بزر الفأرة الأيمن على الطلب واختر Override content أو Override headers. إذا لم تكن قد أعددت Local Overrides، سيطلب منك DevTools اختيار مجلد محلي والسماح له بالوصول إليه.

بعد ذلك يفتح المورد في Sources أو محرر Response Headers بحسب نوع التعديل. غيّر المحتوى واحفظه، ثم أعد تحميل الصفحة. سيظهر المورد المعدل ضمن Sources ثم Overrides، ويمكنك تعطيل التعديل أو حذفه عندما تنتهي.

| الخطوة | الإجراء | النتيجة |
|---|---|---|
| 1 | افتح Network ونفذ الإجراء الذي يرسل الطلب | ظهور المورد في القائمة |
| 2 | اختر Override content أو Override headers | إنشاء نسخة محلية |
| 3 | حدد مجلد Overrides وامنح الإذن | حفظ التعديلات محلياً |
| 4 | عدّل المحتوى أو الترويسة واحفظ | تجهيز الاستجابة البديلة |
| 5 | أعد تحميل الصفحة | تقديم النسخة المحلية |
| 6 | عطّل Override أو احذفه | العودة إلى المورد الأصلي |

لا يمكن استخدام Overrides لتعديل كل أنواع المصادر بالطريقة نفسها؛ على سبيل المثال، قد يوجهك DevTools إلى ملفات المصدر عند وجود Source Maps بدلاً من حفظ الملف المصغر مباشرة. لا تعتبر التغيير المحلي تعديلاً دائماً في المستودع.

## حاكِ استجابة API دون تغيير الخادم

يمكنك استخدام Local Overrides لتعديل استجابة XHR أو Fetch. افتح Network ثم فلتر الطلبات إلى Fetch/XHR، واختر الطلب، ثم Override content. عدل JSON إلى حالة تمثل خطأً أو قائمة فارغة أو حقلاً مفقوداً، واحفظ التعديل وأعد تحميل الصفحة.

مثال استجابة أصلية:

```json
{
  "items": [
    { "id": 101, "name": "Wireless Headphones", "available": true }
  ]
}
```

ومثال بديل لاختبار حالة المخزون:

```json
{
  "items": [
    { "id": 101, "name": "Wireless Headphones", "available": false }
  ],
  "message": "Temporarily unavailable"
}
```

اختبر كيف تتعامل الواجهة مع الحقول المفقودة أو القائمة الفارغة أو رسالة خطأ منطقية، لكن لا تخلط بين محاكاة JSON واستجابة HTTP فعلية بحالة 500؛ Local Overrides لا تضمن تغيير كل خصائص النقل مثل status code. استخدم بيئة اختبار أو خادماً تجريبياً عندما تحتاج إلى اختبار حالة HTTP كاملة.

## استخدم Request Blocking وThrottling لاختبار الاعتماديات

افتح Network، ثم انقر بزر الفأرة الأيمن على طلب واختر Block request أو Throttle request. يمكن إدارة الأنماط من Request conditions drawer، حيث تستطيع إضافة نمط URL أو نطاق، وتفعيل الحظر أو التقييد أو تعطيلهما.

| السيناريو | الإعداد | ما الذي تراقبه؟ |
|---|---|---|
| ملف صورة لا يصل | Block image request | Placeholder وأبعاد الصورة |
| ملف CSS مفقود | Block stylesheet | بقاء المحتوى قابلاً للقراءة |
| API بطيء | Throttle request | Loading state والمهلة |
| خدمة طرف ثالث متوقفة | Block domain pattern | fallback وعدم تعطل الصفحة |
| ملف خط متأخر | Throttle font request | FOUT/FOIT وCLS |

توضح [وثائق Chrome لظروف الطلبات والحظر والتقييد](https://developer.chrome.com/docs/devtools/request-conditions) طريقة إدارة الأنماط. إغلاق DevTools يعطل الحظر والتقييد، لكن الأنماط المحفوظة يمكن أن تبقى لتستخدمها في جلسة لاحقة؛ تحقق من حالة التفعيل قبل اعتبار الطلب محظوراً.

## اختبر الترويسات والتخزين المؤقت بحذر

يمكنك Override headers لتجربة ترويسات استجابة مثل Cache-Control أو Content-Type أو سياسات CORS على مورد محدد. استخدم ذلك لفهم تأثير الترويسة على المتصفح، لكن تذكر أن Local Overrides يعطل Cache أثناء تفعيله؛ لذلك لا تستخدمه لإثبات أن استراتيجية التخزين المؤقت تعمل كما في الإنتاج.

عند اختبار CORS، غيّر الاستجابة في بيئة محلية فقط، ثم تحقق من إعداد الخادم الحقيقي أو CDN قبل النشر. لا تعتمد على نجاح الطلب بعد Override كدليل أن سياسة CORS أو Cache-Control صحيحة في الخادم الأصلي.

## سجل السيناريو وامسح التعديلات قبل القياس

احتفظ باسم المورد الأصلي والتغيير الذي أجريته والنتيجة التي تتوقعها. لا تترك Override نشطاً عندما تنتقل إلى اختبار أداء أو مقارنة نسخة الإنتاج؛ فقد تتغير الاستجابة دون أن تنتبه. افتح Sources ثم Overrides لتعطيل التعديلات أو حذف ملف محدد أو مسح المجلد.

| الفحص | معيار القبول |
|---|---|
| المورد الأصلي | مسجل قبل التعديل |
| Override | مخصص لطلب أو ملف واضح |
| API mock | يغطي حالات نجاح وفشل |
| Request Blocking | النمط لا يحظر موارد غير مقصودة |
| Throttling | سيناريو الشبكة موثق |
| Cache | لا تخلط القياس مع تعطيل Cache |
| التنظيف | تعطيل أو حذف Overrides بعد الاختبار |

## أخطاء شائعة عند استخدام Overrides

- الاعتقاد أن التعديل المحلي وصل إلى الخادم أو المستودع.
- نسيان أن Local Overrides يعطل Cache.
- ترك Override قديم نشطاً في جلسة قياس الأداء.
- استخدام حظر نطاق واسع يؤدي إلى تعطيل موارد لا علاقة لها بالاختبار.
- اعتبار استجابة JSON معدلة محاكاة كاملة لحالة HTTP 4xx أو 5xx.
- محاولة تعديل ملف source-mapped من النسخة المصغرة بدلاً من مصدره.

Local Overrides وRequest Blocking أدوات اختبار محلية تقلل الاعتماد على الخادم أثناء التشخيص. استخدمها لمحاكاة الحالات الصعبة، وسجل كل تغيير، ثم أعد التحقق من الإصلاح في بيئة حقيقية قبل نشره.
