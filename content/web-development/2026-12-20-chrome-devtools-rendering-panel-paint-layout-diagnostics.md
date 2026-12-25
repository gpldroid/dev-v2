---
date: "2026-12-20T00:00:00+00:00"
title: "تشخيص Repaints وLayers وRendering باستخدام Chrome DevTools"
description: "استخدم Rendering panel وPaint Flashing وLayout Shift Regions وLayer Borders وFrame Rendering Stats لتحديد مشاكل الرسم والتحريك."
aliases:
  - "/blog/articles/2026-12-20-chrome-devtools-rendering-panel-paint-layout-diagnostics.html"
url: "/web-development/2026-12-20-chrome-devtools-rendering-panel-paint-layout-diagnostics/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["Chrome DevTools", "Rendering", "Paint Flashing", "Layers", "Layout Shift", "Frontend Performance", "أدوات المطورين"]
type: blog
draft: false
---

قد تبدو الصفحة سريعة عند تحميلها، ثم تتقطع الحركة عند فتح قائمة أو تمرير لوحة جانبية أو تحديث عنصر يتغير باستمرار. في هذه الحالات لا يكفي النظر إلى JavaScript وحده؛ قد تكون المشكلة في إعادة الرسم (Repaint) أو تركيب الطبقات أو تغيّر التخطيط أثناء التفاعل.

تقدم **Rendering panel** في Chrome DevTools مجموعة أدوات مرئية تساعد على تحديد المناطق التي يعاد رسمها، ومواقع تغيّر التخطيط، وحدود الطبقات، وإحصاءات الإطارات. وهي مكملة لتحليل Main Thread في [Performance Flame Chart](/blog/articles/2026-12-19-chrome-devtools-performance-flame-chart.html) وقياس DOM وCPU عبر [Performance Monitor](/blog/articles/2026-12-20-chrome-devtools-performance-monitor-runtime-metrics.html)، وليست بديلاً عن القياس الميداني لـ Core Web Vitals.

## افتح Rendering panel

افتح DevTools ثم Command Menu باستخدام Ctrl+Shift+P على Windows/Linux أو Cmd+Shift+P على macOS. اكتب Show Rendering واختر النتيجة. تظهر اللوحة عادة في Drawer أسفل DevTools، ويمكنك أيضاً فتحها من More Tools.

ابدأ بصفحة تمثل المشكلة الفعلية، وكرر التفاعل نفسه قبل وبعد تفعيل كل خيار. لا تفعّل جميع Overlays مرة واحدة؛ لأن كثرة الطبقات الملونة قد تجعل قراءة الشاشة أصعب.

| الخيار | ما الذي يعرضه؟ | متى تستخدمه؟ |
|---|---|---|
| Paint Flashing | المناطق التي يعاد رسمها | كشف Repaints غير المتوقعة |
| Layout Shift Regions | المناطق التي تغير موضعها | تتبع قفزات التخطيط |
| Layer Borders | حدود الطبقات والبلاطات | فهم Compositing |
| Frame Rendering Stats | معلومات الإطارات وFPS | فحص سلاسة الحركة |
| Emulate CSS media | محاكاة تفضيلات العرض | اختبار أنماط CSS البديلة |

تشرح [وثائق Chrome Rendering tab](https://developer.chrome.com/docs/devtools/rendering/) خيارات اللوحة وكيفية فتحها واستخدامها، ويعرض [مرجع تشخيص Rendering Performance](https://developer.chrome.com/docs/devtools/rendering/performance) دلالات Paint Flashing وLayout Shift Regions وLayer Borders. ولتحليل أثر خصائص CSS المتحركة على الإطارات والرسم، راجع أيضاً [دليل web.dev لتحسين Animation](https://web.dev/articles/animations-guide).

## استخدم Paint Flashing لتحديد Repaints

فعّل Paint Flashing ثم مرر الصفحة أو افتح القائمة أو غيّر حالة المكون. تومض المناطق التي يعاد رسمها باللون الأخضر. إذا كانت مساحة كبيرة تومض عند تغيير عنصر صغير، افحص ما إذا كان التحديث يسبب إعادة رسم غير ضرورية لعناصر مجاورة.

مثلاً، إذا كان لديك عداد يتغير كل ثانية داخل Header ثابت، فقد تلاحظ إعادة رسم مساحة أكبر من العداد نفسه. قارن النتيجة بعد عزل المكون أو تقليل تأثيرات CSS التي توسع نطاق الرسم.

| الملاحظة | ما الذي تفحصه؟ |
|---|---|
| الصفحة كلها تومض | خصائص واسعة التأثير أو تغييرات متكررة في ancestor |
| منطقة كبيرة تومض عند تحريك عنصر | استخدام خصائص تؤدي إلى Paint بدلاً من Composite |
| وميض متكرر دون تفاعل | Timer أو Animation مستمر |
| صور أو ظلال يعاد رسمها | تكلفة filters وshadows وlarge paint areas |

Paint Flashing أداة تشخيص وليست مقياس أداء نهائياً؛ استخدم Performance recording لمعرفة الزمن الذي استغرقته مهام الرسم الفعلية.

## اكتشف تغيّر التخطيط عبر Layout Shift Regions

فعّل Layout Shift Regions ثم أعد تحميل الصفحة أو نفذ التفاعل الذي يسبب قفزة في المحتوى. تعرض اللوحة المناطق التي تغير موضعها أثناء العرض. استخدمها لتحديد العنصر الذي يتحرك بصرياً، ثم راجع CSS وأبعاد الصور والخطوط والمحتوى المحقون ديناميكياً.

قد تكون المشكلة بسبب صورة بلا أبعاد ثابتة، أو إعلان يظهر بعد تحميل الصفحة، أو خط ويب يغير قياسات النص، أو عنصر يضاف أعلى المحتوى. بعد تحديد العنصر، قارن ذلك مع بيانات CLS في [دليل تشخيص Cumulative Layout Shift](/blog/articles/2026-12-19-cls-layout-shift-debugging.html).

لا تخلط بين Layout Shift Regions وسبب كل تغيير؛ إنها تحدد المناطق بصرياً، بينما Performance panel وWeb Vitals تساعدك على ربط التغيير بالتوقيت والمصدر.

## افحص Layer Borders وCompositing

فعّل Layer Borders لرؤية حدود الطبقات والبلاطات. قد يساعد ذلك على فهم لماذا يتحرك عنصر على طبقة مستقلة أو لماذا يستهلك المتصفح موارد إضافية عند إنشاء طبقات كثيرة.

لا تضف `will-change: transform` لكل عنصر متحرك لمجرد إنشاء طبقة. الإفراط في ذلك قد يزيد استهلاك الذاكرة ويؤثر في إدارة الطبقات. ابدأ بقياس السلوك، ثم اختبر خاصية واحدة في بيئة قابلة للمقارنة.

| السلوك | التفسير المحتمل |
|---|---|
| طبقات كثيرة بلا حاجة | إنشاء Layers مفرط |
| عنصر ثابت يتغير مع Scroll | علاقة بين Scroll وCompositing |
| Animation يسبب Paint متكرراً | خاصية CSS غير مناسبة للحركة |
| Tiles كبيرة تتغير باستمرار | مساحة رسم واسعة أو محتوى متغير |

استخدم هذه الرؤية لتكوين فرضية، ثم تحقق منها في Performance recording ولا تعتبر كثرة الطبقات مشكلة تلقائية.

## راقب Frame Rendering Stats

فعّل Frame Rendering Stats أثناء الحركة أو التمرير. تعرض اللوحة إحصاءات مرتبطة بالإطارات تساعدك على ملاحظة التقطّع أو هبوط معدل الإطارات. قارن المشهد نفسه مع تعطيل المؤثرات أو تقليل عدد العناصر المتحركة.

اختبر على جهاز متوسط أو محاكاة جهاز أبطأ، ولا تعتمد على جهاز المطور القوي فقط. إذا كان التقطّع يظهر عند فتح قائمة أو عند Scroll، سجل Performance trace بالتزامن مع التفاعل لتحديد ما إذا كان السبب JavaScript أو Style recalculation أو Layout أو Paint.

## اختبر CSS Media Features دون تعديل الشيفرة

تتيح Rendering panel محاكاة بعض تفضيلات المستخدم مثل `prefers-reduced-motion` و`prefers-color-scheme` ووسائط أخرى مدعومة. استخدمها للتحقق من أن الحركة لا تفرض تجربة مزعجة على من يفضل تقليل الحركة، وأن الألوان تتكيف مع الوضع الداكن إذا كان الموقع يدعمه.

مثال CSS:

```css
.hero-card {
  transition: transform 180ms ease, opacity 180ms ease;
}

@media (prefers-reduced-motion: reduce) {
  .hero-card {
    transition: none;
  }
}
```

فعّل محاكاة Reduced Motion ثم اختبر التفاعل. لا يكفي أن يختفي الانتقال فقط؛ تأكد من أن المحتوى والحالة النهائية ما زالا واضحين وقابلين للاستخدام.

## سير عمل تشخيص عملي

استخدم هذا الترتيب لتجنب تغيير عدة متغيرات في وقت واحد:

1. أعد إنتاج التفاعل الذي يسبب المشكلة.
2. فعّل Paint Flashing ولاحظ نطاق إعادة الرسم.
3. عطّل Paint Flashing وفعّل Layout Shift Regions.
4. افحص Layer Borders إذا كانت المشكلة مرتبطة بالحركة أو التمرير.
5. راقب Frame Rendering Stats على جهاز مستهدف.
6. سجل Performance trace للتفاعل نفسه.
7. عدّل سبباً واحداً ثم أعد الاختبار.

| الفحص | قبل التعديل | بعد التعديل |
|---|---|---|
| مساحة Repaint | المنطقة المرئية | نطاق أصغر متوقع |
| Layout Shift | العنصر وموقع القفزة | لا توجد قفزة غير مقصودة |
| Layers | الطبقات المطلوبة فقط | لا توجد طبقات إضافية بلا داع |
| Frames | تقطع عند التفاعل | حركة أكثر استقراراً |
| Reduced Motion | انتقالات كاملة | الحركة مخففة أو معطلة |

## قائمة تحقق قبل اعتماد الإصلاح

| الفحص | معيار القبول |
|---|---|
| Repaint | نطاق الرسم مفهوم ومبرر |
| Layout | لا توجد قفزات غير متوقعة |
| Layers | لا توجد طبقات مفرطة |
| Animation | الخصائص المستخدمة مناسبة للحركة |
| FPS | الحركة مستقرة على جهاز مستهدف |
| Reduced Motion | تفضيل المستخدم محترم |
| Performance trace | السبب مدعوم ببيانات زمنية |
| Regression | لا توجد آثار جانبية على التفاعل |

تساعد Rendering panel على تحويل مشكلة بصرية مبهمة إلى مناطق يمكن ملاحظتها وقياسها. استخدم Paint Flashing وLayout Shift Regions وLayer Borders لتكوين فرضية، ثم أكد السبب ببيانات Performance قبل اعتماد التغيير.
