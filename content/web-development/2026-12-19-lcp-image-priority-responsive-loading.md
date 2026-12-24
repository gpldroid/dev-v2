---
date: "2026-12-19T15:00:00+00:00"
title: "تحسين LCP لصورة الصفحة الرئيسية وأولوية تحميل الصور"
description: "اكتشف عنصر LCP، واجعل صورة Hero قابلة للاكتشاف مبكراً، واستخدم fetchpriority وpreload وsrcset وsizes دون تحميل موارد زائدة."
aliases:
  - "/blog/articles/2026-12-19-lcp-image-priority-responsive-loading.html"
url: "/web-development/2026-12-19-lcp-image-priority-responsive-loading/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["LCP", "Largest Contentful Paint", "Core Web Vitals", "fetchpriority", "Responsive Images", "Performance", "أدوات المطورين"]
type: blog
draft: false
---

قد تكون صورة الواجهة الرئيسية هي أكبر عنصر مرئي في الشاشة، ومع ذلك لا تبدأ في التحميل إلا بعد تنفيذ JavaScript أو تنزيل ملف CSS. عندها لا تكون المشكلة حجم الصورة فقط؛ بل تأخر اكتشاف المورد أو حصوله على أولوية منخفضة. تحسين **Largest Contentful Paint (LCP)** يبدأ بتحديد العنصر الذي يقيسه المتصفح ثم التأكد من أن المورد المسؤول عنه قابل للاكتشاف في HTML الأولي.

هذا الدليل مخصص لصورة Hero أو الغلاف التي تظهر في الجزء المرئي الأول. أما تشخيص مراحل طلب الشبكة بصورة عامة فيمكن أن يبدأ من [تحليل Network Waterfall في Chrome DevTools](/blog/articles/2026-12-14-chrome-devtools-network-waterfall-debugging.html)، ولمنهج أوسع لمشكلات WordPress راجع [تشخيص بطء WordPress](/blog/articles/wordpress-performance-diagnostics.html).

## حدد عنصر LCP قبل تعديل التحميل

استخدم PageSpeed Insights أو Chrome DevTools لمعرفة العنصر الذي أصبح LCP في الزيارة المختبرة. قد يكون صورة، أو كتلة نصية، أو صورة خلفية في CSS. لا تفترض أن صورة الشعار أو أول صورة في HTML هي العنصر الأكبر؛ فقد يتغير عنصر LCP بحسب حجم الشاشة والمحتوى وترتيب العرض.

يقسم تحليل LCP العملي إلى وقت استجابة الخادم، وتأخر اكتشاف المورد، ومدة تنزيله، وتأخر عرضه. إذا بدأ تنزيل الصورة متأخراً، فلن تعالج المشكلة بمجرد ضغط الملف. وإذا بدأ مبكراً لكن حجمه ضخم، فهنا تصبح الصيغة والأبعاد والاستجابة للشبكة عوامل مهمة.

## اجعل صورة LCP قابلة للاكتشاف من HTML

يفضل أن تظهر صورة Hero في HTML مع `src` أو `srcset` بدلاً من إضافتها لاحقاً بواسطة JavaScript أو إخفاء مسارها في `data-src`. الصورة التي لا يكتشفها المتصفح إلا بعد تنفيذ سكربت أو تنزيل CSS قد تبدأ متأخرة.

مثال لصورة رئيسية مع أبعاد صريحة:

```html
<img
  src="/images/hero-1280.webp"
  width="1280"
  height="720"
  alt="وصف دقيق لمحتوى الصورة"
  fetchpriority="high"
  decoding="async"
/>
```

لا تضف `loading="lazy"` لصورة LCP الظاهرة فوراً؛ فالتحميل الكسول يؤخر طلبها حتى يقرر المتصفح أنها قريبة من مجال العرض. استخدم Lazy Loading للصور البعيدة أسفل الصفحة، لا للصورة الرئيسية التي يعتمد عليها LCP.

## استخدم preload وfetchpriority بحذر

إذا كانت صورة LCP مرجعية داخل CSS كخلفية، فقد لا يكتشفها ماسح HTML مبكراً. يمكن استخدام preload في هذه الحالة:

```html
<link
  rel="preload"
  as="image"
  href="/images/hero-1280.webp"
  fetchpriority="high"
  type="image/webp"
/>
```

أما عندما تكون صورة `img` موجودة بالفعل في HTML، فابدأ غالباً بتعيين `fetchpriority="high"` للصورة الصحيحة بدلاً من إضافة preload مكرر. تكرار التحميل أو اختلاف URL بين preload وsrcset قد يهدر النطاق الترددي. لا ترفع أولوية عدة صور في الصفحة؛ الهدف تمييز مورد حرج واحد أو عدد قليل جداً من الموارد.

| الحالة | الإجراء الأنسب | انتبه إلى |
|---|---|---|
| صورة Hero موجودة في HTML | `fetchpriority="high"` | لا تضف preload مكرراً دون دليل |
| خلفية CSS هي LCP | preload للصورة | يجب أن يطابق عنوان المورد الفعلي |
| صورة أسفل الصفحة | `loading="lazy"` | لا تطبقها على LCP |
| صور متعددة المقاسات | `srcset` و`sizes` | اكتب أحجام العرض المتوقعة بدقة |

## قدم صوراً متجاوبة دون تنزيل أكبر ملف للجميع

استخدم `srcset` لتوفير نسخ متعددة العرض، و`sizes` لوصف المساحة التي ستشغلها الصورة في التخطيط. يختار المتصفح المورد الأنسب وفق مساحة العرض وكثافة الشاشة.

```html
<img
  src="/images/hero-960.webp"
  srcset="
    /images/hero-480.webp 480w,
    /images/hero-960.webp 960w,
    /images/hero-1440.webp 1440w
  "
  sizes="(max-width: 640px) 100vw, (max-width: 1100px) 90vw, 1100px"
  width="1440"
  height="810"
  fetchpriority="high"
  alt="مشهد يوضح الخدمة الرئيسية"
/>
```

القيم في `sizes` يجب أن تعكس عرض الصورة الفعلي في التصميم. إذا كانت الصورة بعرض نصف الشاشة على الحاسوب، فلا تصفها بأنها بعرض كامل الشاشة؛ وإلا قد يختار المتصفح ملفاً أكبر من الحاجة. عند اختلاف القص الفني بين الهاتف والحاسوب، استخدم عنصر `picture` مع `source media` بدلاً من إجبار صورة واحدة على كل المقاسات.

## قلل وقت التنزيل دون الإضرار بالجودة

اختر WebP أو AVIF عندما تكون مناسبة لسير العمل ودعم المتصفحات، واضبط أبعاد النسخة المرسلة لتقارب العرض الفعلي. لا تحوّل كل الصور إلى ملفات صغيرة جداً إذا أدى ذلك إلى تشوه واضح، ولا تستخدم صورة 3000px في مساحة لا تتجاوز بضع مئات من البكسلات.

تحقق من Cache-Control وإعادة استخدام النسخ المولدة، ومن عدم وجود تحويلات HTTP إضافية قبل الصورة. افحص أيضاً الخطوط وCSS الحاجب للرسم؛ فقد يكون LCP نصاً وليس صورة. يساعد [دليل أداء الموقع](/blog/articles/2026-12-14-website-performance-checklist.html) على وضع هذه التغييرات ضمن مراجعة شاملة.

## تحقق من الأثر على الهاتف والحاسوب

أعد القياس على الهاتف والحاسوب، لأن عنصر LCP نفسه قد يختلف باختلاف مساحة العرض. افحص Network لمعرفة وقت بدء طلب الصورة، وراجع Priority وInitiator وTiming. ثم قارن LCP قبل التعديل وبعده في ظروف متقاربة، ولا تعتمد على نتيجة واحدة أو على Lighthouse وحده إذا كانت بيانات الاستخدام الميدانية متاحة.

تأكد أن الصورة لا تُحمّل مرتين بسبب preload وsrcset، وأن الصور غير الحرجة ما زالت كسولة التحميل، وأن النص البديل يصف المحتوى الفعلي. الهدف ليس زيادة أولوية كل شيء، بل جعل المورد الذي يرسم أكبر محتوى مرئي يبدأ في الوقت المناسب.

**مصادر رسمية**

- [web.dev — Optimize LCP](https://web.dev/articles/optimize-lcp) — اكتشاف مورد LCP وتقليل تأخر بدء التحميل.
- [web.dev — Fetch Priority API](https://web.dev/articles/fetch-priority) — تلميح أولوية تنزيل الموارد.
- [MDN — Responsive images](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images) — استخدام srcset وsizes وpicture.

**المفاهيم الدلالية:** LCP، Largest Contentful Paint، Hero Image، fetchpriority، preload، srcset، sizes، Responsive Images، Lazy Loading، Resource Discovery، Image Optimization.
