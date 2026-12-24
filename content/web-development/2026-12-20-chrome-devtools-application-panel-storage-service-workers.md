---
date: "2026-12-20T00:00:00+00:00"
title: "استخدام Chrome DevTools Application لفحص Storage وService Workers"
description: "افحص Cookies وLocal Storage وIndexedDB وCache Storage وWeb App Manifest، وشخّص Service Workers وبيانات الموقع دون حذف جلسات مهمة."
aliases:
  - "/blog/articles/2026-12-20-chrome-devtools-application-panel-storage-service-workers.html"
url: "/web-development/2026-12-20-chrome-devtools-application-panel-storage-service-workers/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["Chrome DevTools", "Application Panel", "Service Workers", "Local Storage", "IndexedDB", "PWA", "أدوات المطورين"]
type: blog
draft: false
---

عندما لا يظهر تحديث في الصفحة، أو يستمر المستخدم في رؤية بيانات قديمة بعد نشر إصدار جديد، قد تكون المشكلة في Service Worker أو Cache Storage أو بيانات المتصفح، وليس في الخادم وحده. تساعد لوحة **Application** في Chrome DevTools على فحص الموارد والبيانات التي يحتفظ بها الموقع داخل المتصفح، ومراجعة حالة تطبيق الويب التقدمي (PWA).

تجمع اللوحة أدوات Manifest وService Workers وStorage وCookies وCache Storage وIndexedDB. وهي تكمل فحص الشبكة عبر [Chrome DevTools Network وLocal Overrides](/blog/articles/2026-12-20-chrome-devtools-local-overrides-request-blocking.html)، لكنها تركز على حالة المتصفح والتخزين المحلي بدلاً من استجابة الخادم فقط.

## افتح Application panel

افتح DevTools ثم Command Menu باستخدام Ctrl+Shift+P على Windows/Linux أو Cmd+Shift+P على macOS، واكتب Show Application. يمكنك أيضاً اختيار Application من قائمة More Tools.

ابدأ بصفحة تمثل المشكلة، ثم افحص Origin الصحيح. إذا كان الموقع يستخدم نطاقات فرعية أو أكثر من نطاق، تذكر أن Storage وCookies وService Workers قد ترتبط بأصول مختلفة.

| القسم | ما الذي يفحصه؟ |
|---|---|
| Manifest | بيانات PWA والأيقونات وإعدادات التثبيت |
| Service Workers | التسجيل والحالة والتحديث والنطاق |
| Storage | Local Storage وSession Storage وIndexedDB وCache Storage |
| Cookies | قيم Cookies وخصائصها |
| Background Services | بعض أنشطة الخلفية المدعومة |
| Clear Storage | حذف بيانات الموقع من المتصفح |

تشرح [وثائق Chrome Application panel](https://developer.chrome.com/docs/devtools/application/) أقسام اللوحة وخيارات الفحص والتعديل.

## افحص Local Storage وSession Storage

من Storage افتح Local Storage أو Session Storage ثم اختر Origin. يمكنك رؤية المفاتيح والقيم وتعديلها وحذفها أثناء التطوير. الفرق الأساسي أن Local Storage يستمر بين جلسات التصفح، بينما Session Storage يرتبط بجلسة التبويب.

استخدم هذه الأدوات لتحديد ما إذا كانت الواجهة تعتمد على قيمة قديمة أو مفتاح تخزين غير متوقع. لا تضع أسراراً أو Tokens طويلة الأجل في Local Storage لمجرد سهولة الوصول إليها من JavaScript؛ أي XSS يمكنه قراءة بيانات الصفحة.

| نوع التخزين | مدة البقاء | الاستخدام الشائع |
|---|---|---|
| Local Storage | حتى الحذف أو سياسة المتصفح | تفضيلات بسيطة |
| Session Storage | ضمن جلسة التبويب | حالة مؤقتة |
| Cookies | حسب Expires/Max-Age والسياسة | جلسة ومعلومات يرسلها المتصفح |
| IndexedDB | تخزين منظم محلي | بيانات أكبر أو Offline |
| Cache Storage | استجابات Request/Response | موارد Service Worker |

إذا كنت تفحص بيانات حساسة، استخدم حساب اختبار وبيئة Staging، ولا تنسخ قيماً خاصة إلى تقارير أو لقطات شاشة.

## راجع Cookies وخصائصها

اختر Cookies ثم Origin لمراجعة الاسم والقيمة والنطاق والمسار ووقت الانتهاء وخصائص Secure وHttpOnly وSameSite. يمكن أن يساعد ذلك في تشخيص جلسة لا تستمر أو Cookie لا تُرسل مع طلب معين.

| الخاصية | أثرها |
|---|---|
| Secure | يقيّد إرسال Cookie إلى اتصالات آمنة |
| HttpOnly | يمنع الوصول إليها عبر JavaScript |
| SameSite | يحدد سلوك الإرسال عبر المواقع |
| Domain | يحدد النطاقات التي تستقبل Cookie |
| Path | يحدد مسارات الطلبات التي تشمل Cookie |
| Expires/Max-Age | يحدد مدة صلاحيتها |

لا تعدّل Cookies في جلسة إنتاج لمستخدم حقيقي. استخدم ملف متصفح مخصصاً للاختبار، وتأكد من أن التغيير لا يخلق حالة غير قابلة لإعادة الإنتاج.

## افحص IndexedDB وCache Storage

تسمح IndexedDB بتخزين بيانات منظمة داخل المتصفح، بينما Cache Storage يخزن استجابات Request/Response وغالباً ما يستخدمه Service Worker لدعم Offline أو تسريع الموارد. افتح كل مخزن وافحص أسماء قواعد البيانات وObject Stores والمفاتيح والاستجابات المخزنة.

إذا كانت الصفحة تعرض نسخة قديمة، قارن Cache Storage مع الملفات المنشورة حالياً. راجع كذلك [HTTP Cache-Control وETag](/blog/articles/2026-12-19-http-cache-control-etag-validation.html) و[Cloudflare Cache Rules](/blog/articles/cloudflare-cache-rules-practical.html) لأن تخزين المتصفح وCache الخادم أو CDN طبقات منفصلة.

| العرض | مكان الفحص |
|---|---|
| بيانات مستخدم قديمة | Local Storage أو IndexedDB |
| ملف CSS قديم | Cache Storage أو HTTP Cache |
| الصفحة تعمل Offline | Service Worker وCache Storage |
| طلب API يعيد بيانات قديمة | Cache Storage أو CDN أو API cache |
| اختلاف بين تبويبين | Session Storage أو Cookies |

لا تمسح كل البيانات قبل تحديد المخزن المسؤول؛ فقد يؤدي Clear Storage إلى حذف جلسة تسجيل الدخول أو بيانات Offline أو محتوى محلي مهم.

## شخّص Service Worker lifecycle

افتح Service Workers داخل Application panel. راجع Script URL وScope والحالة الحالية، ثم استخدم Update عند اختبار نسخة جديدة أو Unregister لإزالة التسجيل في بيئة التطوير. يمكن تفعيل Bypass for network مؤقتاً لمعرفة ما إذا كان Service Worker هو سبب الاستجابة القديمة.

لا تخلط بين Unregister وحذف Cache Storage؛ إزالة التسجيل لا تعني بالضرورة حذف كل Cache أو بيانات الموقع. افحص الاثنين على حدة.

| الإجراء | متى تستخدمه؟ |
|---|---|
| Update | اختبار توفر نسخة أحدث من Worker |
| Unregister | إزالة التسجيل في بيئة اختبار |
| Bypass for network | مقارنة الطلبات دون تحكم Worker |
| Update on reload | اختبار دورة التحديث أثناء إعادة التحميل |
| Inspect | فتح سياق فحص Worker |
| Cache Storage | مراجعة الملفات المخزنة بواسطة Worker |

تشرح [وثائق Chrome لفحص Service Workers](https://developer.chrome.com/docs/devtools/progressive-web-apps/) أدوات التشخيص والتحديث، بينما يشرح [مرجع Service Worker API](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API) دورة الحياة والنطاق والتحكم بالصفحات.

## تحقق من Web App Manifest

افتح Manifest داخل Application panel، وراجع اسم التطبيق وShort name وStart URL وDisplay وTheme Color والأيقونات. إذا كان التطبيق لا يظهر كقابل للتثبيت، افحص التحذيرات المعروضة وتأكد من أن ملف Manifest متاح وأن قيمه وأيقوناته صحيحة.

| الحقل | ما الذي تتحقق منه؟ |
|---|---|
| name وshort_name | اسم واضح للتطبيق |
| start_url | وجهة بدء صحيحة |
| display | وضع العرض المتوقع |
| icons | ملفات صحيحة بأحجام مناسبة |
| theme_color | لون واجهة المتصفح |
| scope | نطاق الصفحات التي يغطيها التطبيق |

## استخدم Clear Storage بحذر

يتيح Clear Storage حذف أنواع مختلفة من بيانات Origin، مثل Cookies وLocal Storage وIndexedDB وCache Storage وService Worker registrations. هذه خطوة مفيدة لإعادة إنتاج أول زيارة أو اختبار تثبيت PWA من الصفر، لكنها مدمرة لبيانات المتصفح المحلية.

قبل الضغط على Clear site data، تأكد من أنك على Origin الاختبار، وأنك لا تحتاج إلى جلسة أو بيانات Offline. بعد الحذف، أعد تحميل الصفحة وسجل ما إذا كانت المشكلة اختفت، ثم أعد الاختبار مع كل مخزن على حدة إن أمكن.

## سير عمل لتشخيص مشكلة بيانات قديمة

1. افتح الصفحة في ملف متصفح مخصص للاختبار.
2. راجع Network لمعرفة الاستجابة وCache status.
3. افحص Service Worker وScope ووقت آخر تحديث.
4. افحص Cache Storage وIndexedDB وLocal Storage.
5. فعّل Bypass for network وقارن النتيجة.
6. احذف المخزن المسؤول فقط ثم أعد الاختبار.
7. تحقق من Manifest عند وجود مشكلة PWA أو Installability.

| الفحص | النتيجة المتوقعة |
|---|---|
| Origin | النطاق الصحيح محدد |
| Cookies | الخصائص والقيم متوافقة |
| Storage | لا توجد بيانات قديمة غير متوقعة |
| Service Worker | النسخة والنطاق صحيحان |
| Cache Storage | الملفات تتوافق مع الإصدار المنشور |
| Manifest | القيم والأيقونات صالحة |
| Clear Storage | يستخدم في بيئة اختبار فقط |

تساعد Application panel على فهم ما يحتفظ به المتصفح وما يتحكم في تحميل الصفحة. افحص التخزين والـ Service Worker وManifest كلّاً على حدة، ولا تمسح بيانات الموقع قبل تحديد مصدر المشكلة.
