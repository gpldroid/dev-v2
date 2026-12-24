---
date: "2026-12-21T00:25:00+00:00"
title: "WordPress Interactivity API: بناء تفاعلات حديثة لكتل Gutenberg"
description: "دليل لفهم Interactivity API في WordPress وربط الحالة والإجراءات بقوالب الكتل مع مراعاة الأداء وإمكانية الوصول."
aliases:
  - "/blog/articles/2026-12-21-wordpress-interactivity-api-block-themes.html"
url: "/web-development/2026-12-21-wordpress-interactivity-api-block-themes/"
authors: ["عماد لمراني"]
categories: ["إدارة المحتوى والمنصات"]
tags: ["WordPress", "Interactivity API", "Gutenberg", "Block Themes", "JavaScript", "Performance", "إدارة المحتوى والمنصات"]
type: blog
draft: false
image_alt: "واجهة كتل WordPress تفاعلية باستخدام Interactivity API"
---

تحتاج بعض كتل WordPress إلى تفاعل يتجاوز الرابط العادي، مثل فتح قائمة، أو تحديث كمية منتج، أو إظهار تفاصيل إضافية دون إعادة تحميل الصفحة. يمكن بناء هذه الوظائف بطرق JavaScript متعددة، لكن اختلاف الأساليب بين الإضافات والقوالب يصعّب الصيانة ويزيد احتمال تعارض السلوك.

توفر WordPress Interactivity API نمطاً موحداً لإضافة التفاعلات إلى كتل Gutenberg، مع ربط الحالة والإجراءات بعناصر HTML من خلال directives. يجب مراجعة إصدار WordPress المستهدف ووثائق API الحالية قبل الاعتماد عليها في مشروع إنتاجي.

## المفاهيم الأساسية

تستخدم الواجهة directives داخل HTML لتحديد نطاق التفاعل، وربط عناصر DOM بالحالة، وتنفيذ إجراءات عند وقوع حدث. تنظم الوحدات البرمجية الحالة والإجراءات ضمن store، ويمكن أن تكون الحالة محلية لمكوّن أو مشتركة بحسب تصميم التطبيق.

| المفهوم | دوره | مثال استخدام |
|---|---|---|
| Namespace | يميز مساحة التفاعل | فصل وظائف الإضافة عن القالب |
| Store | يجمع الحالة والإجراءات | حالة فتح قائمة |
| State | بيانات تعتمد عليها الواجهة | هل القائمة مفتوحة؟ |
| Actions | إجراءات تغير الحالة | فتح القائمة أو إغلاقها |
| Directives | تربط HTML بمنطق التفاعل | ربط click بالحالة |

## اختر وظيفة صغيرة أولاً

ابدأ بمكوّن مستقل، مثل زر إظهار وصف إضافي. حدد الحالة الابتدائية، والإجراء الذي يغيرها، والعنصر الذي يعرض النتيجة. لا تبدأ بتحويل كل واجهة الموقع دفعة واحدة؛ اختبر التوافق مع القالب والإضافات وسلوك التحرير في Gutenberg.

مثال تصوري مبسط لعلامات التفاعل:

~~~html
<div data-wp-interactive="site/details">
  <button
    data-wp-on--click="actions.toggle"
    data-wp-bind--aria-expanded="state.isOpen">
    عرض التفاصيل
  </button>
  <p data-wp-bind--hidden="!state.isOpen">
    تفاصيل إضافية للمستخدم.
  </p>
</div>
~~~

هذا مثال لشرح شكل الربط وليس إضافة مكتملة قابلة للنسخ دون تسجيل namespace وتعريف store في JavaScript وتجهيز الأصول المطلوبة. استخدم أمثلة التوثيق الرسمية المطابقة لإصدار WordPress الذي يشغّل الموقع.

## صمم الحالة وإمكانية الوصول معاً

لا تجعل حالة الواجهة مرئية بصرياً فقط؛ حدّث aria-expanded أو الخصائص الدلالية المناسبة، وحافظ على إمكانية تشغيل الوظيفة بلوحة المفاتيح. إذا كان التفاعل يفتح لوحة أو نافذة، فحدد سلوك التركيز والإغلاق والتنقل داخلها. لا تستخدم عنصر div كزر دون إضافة السلوك الدلالي المطلوب.

## الأداء وتحميل JavaScript

حمّل كود التفاعل في الصفحات التي تحتاج إليه فقط عندما تسمح بنية القالب بذلك. تجنب تكرار store أو تسجيل namespace نفسه أكثر من مرة، وراجع حجم الحزمة وأثرها على التفاعل. اختبر الصفحة عند تعطيل JavaScript للتأكد من أن المحتوى الأساسي لا يختفي بلا سبب، وراجع سلوك الكتل في المحرر والواجهة الأمامية.

راجع [إدارة إضافات WordPress بأقل تعارض ومخاطر](/blog/articles/wordpress-plugin-management.html) قبل إدخال اعتماد جديد، و[بناء هيكل موقع WordPress](/blog/articles/wordpress-site-setup-structure.html) لفهم علاقة القالب والإضافات والكتل. وعند بطء الصفحة، ابدأ بـ[تشخيص أداء WordPress](/blog/articles/wordpress-performance-diagnostics.html) لقياس الموارد قبل إضافة مزيد من JavaScript.

## خطة اختبار قبل النشر

1. تحقق من إصدار WordPress ودعم Interactivity API المطلوب.
2. اختبر التفاعل في المحرر والواجهة العامة.
3. افحص لوحة المفاتيح وقارئات الشاشة وحالة ARIA.
4. اختبر أكثر من نسخة من الكتلة في الصفحة نفسها.
5. راقب أخطاء JavaScript وحجم الموارد وأداء الهاتف.
6. اختبر تحديث القالب والإضافات في بيئة مرحلية.

**الخلاصة:** تساعد Interactivity API على توحيد طريقة بناء التفاعلات في WordPress، لكن نجاحها يتطلب نطاقاً واضحاً للحالة، وتحميلاً منضبطاً للموارد، واختبارات وصول وتوافق قبل اعتمادها على موقع حي.

## مصادر موثوقة

- [WordPress Developer Blog — Interactivity API](https://developer.wordpress.org/news/2024/03/introducing-the-interactivity-api/) — مقدمة رسمية إلى واجهة التفاعل.
- [WordPress Developer Handbook — Interactivity API](https://developer.wordpress.org/block-editor/reference-guides/interactivity-api/) — المرجع الفني للـ directives والحالة والإجراءات.
- [WordPress — Block Editor Handbook](https://developer.wordpress.org/block-editor/) — توثيق بناء الكتل وتطوير Gutenberg.

**المفاهيم الدلالية:** WordPress Interactivity API، Gutenberg، Block Themes، directives، wp-interactive، state management، WordPress JavaScript، أداء WordPress.
