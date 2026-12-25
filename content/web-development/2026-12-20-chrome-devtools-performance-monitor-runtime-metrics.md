---
date: "2026-12-20T00:50:00+00:00"
title: "مراقبة CPU وDOM وJavaScript في Chrome DevTools Performance Monitor"
description: "استخدم Performance Monitor لقياس CPU وJS heap وعقد DOM ومستمعات الأحداث وعمليات Layout أثناء التفاعل والتنقل."
aliases:
  - "/blog/articles/2026-12-20-chrome-devtools-performance-monitor-runtime-metrics.html"
url: "/web-development/2026-12-20-chrome-devtools-performance-monitor-runtime-metrics/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["Chrome DevTools", "Performance Monitor", "CPU Usage", "DOM Nodes", "JavaScript Heap", "Runtime Performance", "أدوات المطورين"]
type: blog
draft: false
---

قد تكون الصفحة سريعة عند التحميل الأول، ثم يبدأ التمرير أو فتح القوائم أو الانتقال بين مسارات التطبيق في استهلاك CPU أو إنشاء عقد DOM ومستمعات أحداث إضافية. توفر لوحة **Performance Monitor** في Chrome DevTools رسوماً زمنية لمؤشرات وقت التشغيل، وتبقى ظاهرة أثناء التنقل بين صفحات التطبيق، مما يجعلها مفيدة لمراقبة سلوك الواجهة خلال جلسة استخدام فعلية.

لا تحل هذه اللوحة محل Performance recordings أو Heap Snapshots؛ بل تساعد على اكتشاف متى وأي مؤشر يتغير، ثم توجيهك إلى الأداة الأعمق المناسبة. راجع [دليل Chrome لتسجيل وتحليل الأداء](https://developer.chrome.com/docs/devtools/performance/) لفهم تسجيل traces وتحليل Main thread. عند ظهور بطء في دالة معينة، انتقل إلى [تحليل Performance Flame Chart](/blog/articles/2026-12-19-chrome-devtools-performance-flame-chart.html)، وإذا كان عدد الكائنات يرتفع باستمرار فراجع [Heap Snapshots وتشخيص تسرب الذاكرة](/blog/articles/2026-12-20-chrome-devtools-heap-snapshots-memory-leaks.html).

## ما الذي يقيسه Performance Monitor؟

تعرض اللوحة مؤشرات وقت التشغيل بشكل مباشر، ويمكن إظهار أو إخفاء كل رسم حسب الحاجة. تشمل المؤشرات CPU usage وJavaScript heap size وعدد DOM nodes ومستمعات JavaScript والوثائق والإطارات، إضافة إلى عدد عمليات Layout وStyle recalculations في الثانية.

| المؤشر | ماذا يقيس؟ | إشارة تستحق التحقيق |
|---|---|---|
| CPU usage | نشاط المعالج في الصفحة | ارتفاع مستمر أثناء التفاعل |
| JS heap size | حجم JavaScript heap | نمو لا يعود إلى مستوى مستقر |
| DOM Nodes | عدد عناصر DOM | ارتفاع متكرر بعد فتح وإغلاق مكون |
| JS event listeners | مستمعات الأحداث | زيادة مع كل تنقل أو إعادة تركيب |
| Documents / Frames | المستندات والإطارات | إنشاء إطارات لا يتم التخلص منها |
| Layout/sec | عمليات التخطيط | ارتفاع أثناء التمرير أو تغيير الحجم |
| Style recalculations/sec | إعادة حساب الأنماط | تحديثات متكررة أو Layout thrashing |

توضح [وثائق Chrome DevTools Performance Monitor](https://developer.chrome.com/docs/devtools/performance-monitor) المؤشرات التي تعرضها اللوحة وكيفية فتحها واستخدامها.

## افتح اللوحة وسجل خط أساس

افتح DevTools ثم Command Menu باستخدام Ctrl+Shift+P في Windows/Linux أو Cmd+Shift+P في macOS، واكتب Performance monitor ثم اختر Show Performance monitor. ويمكن فتحها من More tools. اترك الصفحة في حالة مستقرة لبضع ثوانٍ وسجل القيم الأساسية قبل تنفيذ أي تفاعل.

لا تعتبر رقماً منفرداً مشكلة تلقائياً؛ فعدد DOM nodes وحجم JS heap يختلفان باختلاف التطبيق والجهاز والبيانات المحملة. الأهم هو الاتجاه أثناء سيناريو ثابت: هل ترتفع القيمة بعد كل مرة تفتح فيها نافذة؟ هل يعود المؤشر إلى مستوى قريب بعد إغلاقها؟ هل ترتفع عمليات Layout بشكل متكرر أثناء التمرير؟

## راقب رحلة المستخدم أثناء التنقل والتفاعل

نفذ رحلة واقعية تشمل تحميل الصفحة والتمرير وفتح القائمة وتبديل التبويب والانتقال بين مسارات SPA. لأن Performance Monitor يبقى مفتوحاً عبر التنقل، يمكنك رؤية ما إذا كان عدد DOM nodes أو event listeners يتزايد مع كل مسار، بدلاً من إعادة ضبط القياس في كل صفحة.

| السيناريو | المؤشرات التي تراقبها | ما قد تشير إليه الزيادة |
|---|---|---|
| فتح وإغلاق Modal | DOM Nodes وJS heap | عناصر أو مراجع لا تنظف |
| التنقل بين مسارات SPA | Documents وListeners | اشتراكات أو مستمعات متراكمة |
| التمرير الطويل | CPU وLayout/sec | حسابات متكررة أثناء scroll |
| فتح قائمة كبيرة | CPU وJS heap | بناء عناصر كثيرة أو بيانات ضخمة |
| تغيير حجم الشاشة | Layout/sec وStyle recalculations | تحديثات تخطيط مكلفة |

كرر السيناريو أكثر من مرة، وسجل القيم قبل التفاعل وبعده. لا تخلط بين ارتفاع طبيعي عند تحميل بيانات جديدة وبين نمو لا يتوقف بعد إغلاق المكون أو مغادرة المسار.

## اربط المؤشر بالأداة التشخيصية المناسبة

إذا ارتفع CPU، استخدم Performance recording لتحديد الدوال والمهام الطويلة. إذا ارتفع JS heap أو DOM nodes بعد تكرار التفاعل، التقط Heap Snapshots وقارن المراجع. إذا ارتفعت Layout/sec مع التمرير أو تغيير الحجم، راجع عمليات قراءة وكتابة layout وStyle recalculation.

| المؤشر المتغير | الأداة التالية | سؤال التشخيص |
|---|---|---|
| CPU | Performance panel | أي دالة أو مهمة تستهلك الوقت؟ |
| JS heap | Memory / Heap Snapshot | ما الكائنات التي تبقى في الذاكرة؟ |
| DOM Nodes | Memory / Detached DOM | من يحتفظ بعناصر محذوفة؟ |
| Event listeners | Heap Snapshot / Event Listeners | هل تتكرر الاشتراكات دون cleanup؟ |
| Layout/sec | Performance recording | هل يوجد Layout thrashing؟ |
| Style recalculations | Performance recording | ما الذي يسبب إعادة حساب الأنماط؟ |

يمكنك مقارنة نتائج الأداء مع [مؤشرات INP واستجابة التفاعل](/blog/articles/2026-12-19-inp-interaction-responsiveness-diagnostics.html) إذا كان المستخدم يلاحظ تأخراً عند النقر أو الكتابة.

## افهم حدود القياس ولا تشخص السبب من الرسم وحده

Performance Monitor يعطيك نظرة عامة على runtime، لكنه لا يحدد بمفرده السطر الذي يسبب البطء أو المرجع الذي يحتفظ بكائن. وقد تتغير القيم بسبب بيانات جديدة أو تحميل صورة أو فتح إطار أو امتداد متصفح. لذلك اختبر في نافذة نظيفة وعلى جهاز معروف، وكرر السلوك نفسه، ثم استخدم التسجيل التفصيلي.

لا توجد قيمة CPU أو DOM واحدة تصلح كحد ثابت لكل المواقع. قارن الاتجاه على الجهاز نفسه، وركز على النمو المستمر أو الارتفاع المتكرر المرتبط بتفاعل محدد، لا على قراءة واحدة.

## اختبر التحسين بعد التعديل

بعد إصلاح السبب، أعد تنفيذ الرحلة نفسها وبنفس البيانات والحجم. يجب أن يقل التراكم غير المتوقع في DOM أو listeners، وأن تستقر الذاكرة بعد انتهاء التفاعل، وأن تنخفض عمليات Layout المتكررة إذا كان ذلك هو مصدر المشكلة. قارن قبل وبعد وسجل نسخة المتصفح والجهاز وسيناريو الاختبار.

| الفحص | معيار القبول |
|---|---|
| خط الأساس | قيم مستقرة قبل التفاعل |
| التكرار | نفس الرحلة تنفذ عدة مرات |
| DOM Nodes | لا يوجد نمو غير مبرر |
| Event listeners | لا تتراكم بعد التنقل |
| JS heap | يعود إلى نطاق مستقر بعد GC |
| CPU/Layout | لا توجد ارتفاعات مستمرة غير مبررة |
| إعادة القياس | التحسن قابل للتكرار |

## قائمة تحقق سريعة

- افتح Performance Monitor قبل تنفيذ الرحلة.
- سجل CPU وJS heap وDOM وListeners وLayout.
- نفذ سيناريو مستخدم متكرر لا خطوة واحدة فقط.
- حدد المؤشر الذي يتغير أولاً.
- انتقل إلى Performance أو Memory لتحديد السبب.
- أعد الاختبار بعد الإصلاح بنفس الظروف.

Performance Monitor أداة مراقبة سريعة توجه التحقيق، وليست تقريراً نهائياً عن سبب البطء. استخدم اتجاه المؤشرات لاختيار أداة التحليل المناسبة، ثم أثبت الإصلاح بإعادة قياس الرحلة نفسها.
