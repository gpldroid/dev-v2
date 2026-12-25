---
date: "2026-12-21T00:20:00+00:00"
title: "View Transitions API: انتقالات سلسة بين صفحات ومكونات الويب"
description: "تعلم استخدام View Transitions API لتحسين التنقل وتحديث الواجهة تدريجياً، مع دعم المتصفحات واحترام تقليل الحركة."
aliases:
  - "/blog/articles/2026-12-21-view-transitions-api-progressive-enhancement.html"
url: "/web-development/2026-12-21-view-transitions-api-progressive-enhancement/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["View Transitions API", "CSS", "JavaScript", "Progressive Enhancement", "Web Animations", "Accessibility", "تطوير الويب والبرمجة"]
type: blog
draft: false
image_alt: "توضيح انتقال بصري بين حالتين لواجهة موقع باستخدام View Transitions API"
---

تساعد الانتقالات البصرية على توضيح العلاقة بين حالة واجهة وأخرى، لكنها قد تتحول إلى عبء إذا أخرت التنقل أو أربكت المستخدم. تقدم View Transitions API طريقة معيارية لالتقاط الحالة القديمة والجديدة للواجهة ثم تنسيق الانتقال بينهما باستخدام CSS. يمكن استخدامها لتحديث جزء من الصفحة، كما يمكن دعم انتقالات بين مستندات في البيئات المتوافقة.

الفكرة ليست إضافة حركة إلى كل عنصر؛ بل استخدام انتقال قصير يوضح تغيراً له معنى، مع إبقاء الموقع قابلاً للاستخدام عندما لا تتوفر الميزة.

## نوعا الانتقال

في الانتقال داخل المستند، يستدعي التطبيق document.startViewTransition ثم يحدّث DOM داخل callback. يلتقط المتصفح الحالة قبل التحديث وبعده ويعرض طبقات الانتقال. أما الانتقال بين المستندات فيعتمد على قواعد CSS وتهيئة الصفحات وفق دعم المتصفح وإعدادات المشروع.

| الحالة | الاستخدام | ما ينبغي مراعاته |
|---|---|---|
| Same-document | تبديل تبويب أو قائمة أو نتائج بحث | تحديث DOM داخل callback |
| Cross-document | التنقل بين صفحتين متوافقتين | دعم المتصفح وتهيئة المستندين |
| بدون API | المتصفح لا يدعم الميزة | تنفيذ التحديث المعتاد دون حركة |

## مثال بسيط لتحديث جزء من الصفحة

يمكنك فحص وجود الدالة قبل استخدامها، ثم تنفيذ التحديث بالطريقة المعتادة عند غيابها:

~~~javascript
function updatePanel(nextMarkup) {
  const render = () => {
    document.querySelector("#panel").innerHTML = nextMarkup;
  };

  if (!document.startViewTransition) {
    render();
    return;
  }

  document.startViewTransition(() => {
    render();
  });
}
~~~

المثال توضيحي فقط؛ لا تضع HTML غير موثوق مباشرة في innerHTML. في التطبيق الحقيقي استخدم عقد DOM آمنة أو مكونات موثوقة، وتحقق من أن التحديث لا يفقد حالة التركيز أو قارئ الشاشة.

## نسق pseudo-elements بعناية

يوفر المتصفح طبقات انتقال يمكن تخصيصها عبر CSS، مثل ::view-transition-old و::view-transition-new. ابدأ بتأثير بسيط مثل تلاشي قصير، وتجنب الحركة الكبيرة أو التمويه الثقيل الذي يرفع كلفة الرسم. لا تضف انتقالاً لكل عقدة في الصفحة؛ اختر المنطقة التي تغيرت فعلاً.

~~~css
::view-transition-old(root),
::view-transition-new(root) {
  animation-duration: 180ms;
  animation-timing-function: ease-out;
}
~~~

تحقق من دعم الخصائص في المتصفحات المستهدفة، ولا تجعل نجاح الوظيفة يعتمد على اكتمال الحركة. يجب أن تظهر الحالة الجديدة حتى إذا أوقف المستخدم الرسوم أو لم يدعم المتصفح API.

## احترم تفضيل تقليل الحركة

يجب أن يعمل الموقع دون انتقالات للمستخدم الذي يفضل تقليل الحركة. يمكن إلغاء أو تقليل مدة الرسوم باستخدام prefers-reduced-motion:

~~~css
@media (prefers-reduced-motion: reduce) {
  ::view-transition-old(root),
  ::view-transition-new(root) {
    animation-duration: 1ms;
  }
}
~~~

اختبر التنقل بلوحة المفاتيح، وتأكد من بقاء التركيز على عنصر منطقي بعد التحديث. لا تستخدم الحركة وحدها لإيصال معلومة؛ يجب أن يظل المحتوى والنص يوضحان التغير.

## اختبر الأداء والتوافق

قارن تجربة التنقل مع الميزة وبدونها على هاتف متوسط الأداء، وراقب زمن استجابة التفاعل واستهلاك الذاكرة ومعدل الإطارات. اختبر حالات التحديث السريع المتكرر، والضغط على زر الرجوع، والانتقال أثناء تحميل بيانات غير متزامنة. لا تبدأ انتقالاً جديداً لكل استجابة متأخرة إذا كانت هناك حالة أحدث حلت محلها.

يمكنك الاستفادة من [مراجعة الموقع بمنهج Mobile First](/blog/articles/mobile-first-website-review.html) لتقييم تجربة الهاتف، ومن [قائمة إمكانية الوصول والتصميم المتجاوب](/blog/articles/responsive-website-accessibility-checklist.html) لمراجعة التركيز والحركة. أما تنظيم قواعد CSS فيساعد فيه [دليل معمارية CSS وCascade وSpecificity](/blog/articles/2026-12-18-css-architecture-cascade-specificity-variables.html).

## قائمة تحقق

- أضف fallback يعمل دون View Transitions API.
- استخدم الانتقال فقط عندما يوضح تغيراً حقيقياً.
- حافظ على التركيز وتسلسل القراءة بعد تحديث DOM.
- احترم prefers-reduced-motion.
- تجنب إدخال HTML غير موثوق في DOM.
- اختبر الأداء والتنقل السريع والمتصفحات المستهدفة.

**الخلاصة:** View Transitions API أداة لتحسين وضوح الانتقال، وليست شرطاً لعمل الواجهة. ابدأ بتجربة بسيطة، واجعل التحديث الأساسي مستقلاً عن الحركة، ثم وسع الاستخدام بعد اختبار الوصول والأداء.

## مصادر موثوقة

- [MDN — View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API) — واجهة المتصفح وحالات الاستخدام.
- [Chrome for Developers — View Transitions](https://developer.chrome.com/docs/web-platform/view-transitions/) — شروحات تطبيقية للانتقالات.
- [W3C — Media Queries: prefers-reduced-motion](https://www.w3.org/TR/mediaqueries-5/#prefers-reduced-motion) — معيار تفضيل تقليل الحركة.

**المفاهيم الدلالية:** View Transitions API، document.startViewTransition، CSS View Transitions، Same-document transitions، Cross-document transitions، Progressive Enhancement، prefers-reduced-motion.
