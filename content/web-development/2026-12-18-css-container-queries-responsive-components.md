---
date: "2026-12-18T23:10:00+00:00"
title: "CSS Container Queries: تصميم مكونات تتكيف مع مساحة الحاوية"
description: "شرح عملي لـ CSS Container Queries لبناء بطاقات ومكونات مرنة تستجيب لعرض الحاوية بدلاً من حجم الشاشة."
aliases:
  - "/blog/articles/2026-12-18-css-container-queries-responsive-components.html"
url: "/web-development/2026-12-18-css-container-queries-responsive-components/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["CSS", "Container Queries", "Responsive Design", "CSS Layout", "Frontend", "تطوير الويب والبرمجة"]
type: blog
draft: false
---

في التصميم المتجاوب التقليدي، ترتبط نقاط التحول غالباً بعرض نافذة المتصفح عبر Media Queries. لكن المكون الواحد قد يظهر في أماكن مختلفة داخل الصفحة: بطاقة في عمود جانبي ضيق، ثم في شبكة واسعة، أو داخل نافذة منبثقة. في هذه الحالات لا يعبر عرض الشاشة دائماً عن المساحة المتاحة فعلياً للمكون.

تسمح **CSS Container Queries** بكتابة قواعد تستجيب لحجم الحاوية التي يوجد فيها العنصر، لا لحجم نافذة العرض وحده. وهذا يجعل المكونات أكثر استقلالاً وقابلية لإعادة الاستخدام، خصوصاً في المواقع التي تعتمد البطاقات والشبكات ولوحات التحكم.

## متى تحتاج إلى Container Queries؟

استخدم Media Queries عندما يتعلق القرار بتخطيط الصفحة ككل، مثل تحويل قائمة التنقل أو تغيير عدد أعمدة الشبكة بحسب عرض الشاشة. أما Container Queries فتناسب القرارات المحلية داخل المكون، مثل تحويل البطاقة من تخطيط أفقي إلى عمودي عندما تضيق المساحة المخصصة لها.

| الحالة | الأداة الأنسب غالباً | السبب |
|---|---|---|
| تغيير عدد أعمدة الصفحة | Media Query | القرار متعلق بعرض نافذة العرض |
| تحويل بطاقة داخل عمود جانبي | Container Query | المساحة المحلية هي العامل الحاسم |
| إخفاء قائمة تنقل على الهاتف | Media Query | سلوك عام للواجهة |
| تغيير توزيع صورة ونص داخل مكون | Container Query | المكون قد يظهر بأحجام مختلفة |
| تعديل حجم الخط العام | Media Query أو وحدات مرنة | يعتمد على نظام التصميم وسياق الصفحة |

لا يعني ذلك أن إحدى التقنيتين تلغي الأخرى. غالباً ما يستخدم التصميم الجيد Media Queries لتخطيط الصفحة، وContainer Queries لتكييف المكونات داخل ذلك التخطيط.

## عرّف الحاوية أولاً

حتى يستجيب عنصر لاستعلام الحجم، يجب تعريف حاوية مؤهلة باستخدام الخاصية `container-type`. أكثر قيمة استخداماً في واجهات الويب هي `inline-size` لأنها تتيح الاستعلام عن المحور الأفقي دون فرض احتواء كامل على المحورين:

```css
.card-region {
  container-type: inline-size;
  container-name: card-region;
}
```

يمكن اختصار التعريف باستخدام الخاصية المركبة `container`:

```css
.card-region {
  container: card-region / inline-size;
}
```

بعد ذلك، اكتب الاستعلام على العنصر الذي تريد تغيير تصميمه:

```css
.product-card {
  display: grid;
  grid-template-columns: 1fr;
  gap: 1rem;
}

@container card-region (min-width: 34rem) {
  .product-card {
    grid-template-columns: 10rem minmax(0, 1fr);
    align-items: center;
  }
}
```

لاحظ أن الاستعلام يراقب الحاوية المسماة `card-region`، بينما تتغير قواعد `.product-card`. يجب أن تكون الحاوية سلفاً للعنصر الذي يستهدفه الاستعلام؛ لا يمكن للعنصر أن يستعلم عن حجمه بنفسه بالطريقة نفسها.

## ابنِ مكوناً مرناً قابلاً لإعادة الاستخدام

يمكن أن تستخدم البطاقة نفسها في الصفحة الرئيسية وصفحة التصنيف والشريط الجانبي دون إنشاء نسخ مختلفة من HTML. اجعل بنية المكون مستقرة، ثم اترك مساحة الحاوية تحدد شكل العرض:

```html
<div class="article-slot">
  <article class="article-card">
    <img src="/images/article.webp" alt="وصف موجز لصورة المقال">
    <div class="article-card__body">
      <p class="article-card__title">عنوان المقال</p>
      <p>وصف مختصر يشرح محتوى المقال.</p>
      <a href="/blog/articles/example.html">اقرأ المقال</a>
    </div>
  </article>
</div>
```

```css
.article-slot {
  container: article / inline-size;
}

.article-card {
  display: grid;
  grid-template-columns: 1fr;
  overflow: hidden;
  border-radius: 1rem;
}

.article-card img {
  width: 100%;
  aspect-ratio: 16 / 9;
  object-fit: cover;
}

.article-card__body {
  min-width: 0;
  padding: 1rem;
}

@container article (min-width: 38rem) {
  .article-card {
    grid-template-columns: minmax(10rem, 0.8fr) minmax(0, 1.2fr);
    align-items: center;
  }
}
```

استخدم `minmax(0, 1fr)` أو `min-width: 0` عند الحاجة لمنع النصوص الطويلة من فرض عرض أكبر من المساحة المتاحة. لا تضع عرضاً ثابتاً للصورة أو النص يجعل المكون يتجاوز الحاوية في الشاشات الضيقة.

## اختر نقاط التحول وفق المحتوى

لا تنقل أرقام Media Queries تلقائياً إلى Container Queries. نقطة التحول يجب أن تأتي من اللحظة التي يحتاج فيها المحتوى إلى مساحة إضافية. جرّب المكون مع عنوان قصير وآخر طويل، وصورة بنسبة مختلفة، ونص عربي وإنجليزي، ثم حدد الحد الأدنى الذي يحافظ على القراءة.

يمكنك استخدام أكثر من نقطة تحول:

```css
@container article (min-width: 32rem) {
  .article-card {
    grid-template-columns: 9rem minmax(0, 1fr);
  }
}

@container article (min-width: 52rem) {
  .article-card {
    grid-template-columns: 14rem minmax(0, 1fr);
    gap: 1.5rem;
  }
}
```

لا تكثر نقاط التحول لمجرد ضبط كل عرض على حدة. ابدأ بتخطيط أساسي يعمل في المساحة الصغيرة، ثم أضف تحولاً عندما يصبح هناك مبرر واضح لتغيير التوزيع.

## افهم أثر container-type على التخطيط

تفعيل `container-type` ينشئ سياق احتواء يؤثر في كيفية حساب التخطيط والرسم. لذلك لا تضفه إلى كل عنصر بشكل عشوائي. اختر الحاوية التي تمثل حدود المكون، واختبر العناصر التي تعتمد على أحجام المحتوى أو التموضع خارجها.

إذا احتجت إلى استعلامات باسم محدد، استخدم `container-name` لتوضيح المقصود وتجنب الالتباس في المكونات المتداخلة. وعند وجود حاويات متداخلة، يختار المتصفح أقرب حاوية مؤهلة تطابق الاسم والشرط.

تشرح وثائق [MDN حول Container Queries](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries) أنواع الاستعلامات وطريقة تعريف الحاويات، كما توضح [مواصفة CSS Containment](https://www.w3.org/TR/css-contain-3/) السلوك المعياري للاحتواء والاستعلامات.

## تعامل مع التوافق التدريجي

تحقق من دعم المتصفحات التي يستخدمها جمهور الموقع قبل اعتماد الميزة كشرط أساسي. يمكن توفير تخطيط أساسي يعمل دون Container Queries، ثم تحسينه داخل `@supports` عند الحاجة:

```css
.article-card {
  display: grid;
  grid-template-columns: 1fr;
}

@supports (container-type: inline-size) {
  .article-slot {
    container-type: inline-size;
  }

  @container (min-width: 38rem) {
    .article-card {
      grid-template-columns: 12rem minmax(0, 1fr);
    }
  }
}
```

لا تضع كل التنسيق الأساسي داخل شرط الدعم؛ فالمتصفح الذي لا يدعم الميزة يجب أن يحصل على مكون مقروء ومفيد، حتى لو لم يتغير تخطيطه بحسب الحاوية.

## اختبر المكون في سياقات مختلفة

اختبر البطاقة في شبكة واسعة، وعمود جانبي، ونافذة منبثقة، وعلى هاتف حقيقي أو محاكاة عرض ضيقة. لا تكتفِ بتغيير عرض نافذة المتصفح؛ غيّر عرض الحاوية نفسها مع إبقاء الشاشة ثابتة لتتأكد من أن الاستعلام المحلي يعمل.

راجع كذلك:

- التفاف العناوين الطويلة وعدم خروجها من البطاقة.
- عدم تمدد الصور أو فقدان أبعادها.
- وضوح التركيز بلوحة المفاتيح وروابط الإجراء.
- التباعد واتجاه النص العربي عند اختلاف مساحة المكون.
- عدم ظهور تمرير أفقي غير مقصود.

إذا كان المشروع يعاني أصلاً من تعارض القواعد، فابدأ بتنظيم الطبقات والخصوصية والمتغيرات كما في دليل [تنظيم CSS في المشاريع الكبيرة](/blog/articles/2026-12-18-css-architecture-cascade-specificity-variables.html). ويمكنك ربط اختبار المساحات مع مراجعة [التصميم المتجاوب وإمكانية الوصول](/blog/articles/responsive-website-accessibility-checklist.html) و[مراجعة الموقع على الأجهزة المحمولة](/blog/articles/mobile-first-website-review.html).

## اجعل المكون مسؤولاً عن نفسه

تنجح Container Queries عندما تصمم المكونات حول المحتوى والمساحة المتاحة، لا حول أسماء الأجهزة. ابدأ بمكون واحد يتكرر في أكثر من موضع، عرّف له حاوية واضحة، ثم أضف استعلاماً أو اثنين عند الحاجة. بهذه الطريقة تحصل على واجهة أكثر مرونة دون مضاعفة ملفات CSS أو إنشاء نسخ HTML مختلفة لكل موضع.
