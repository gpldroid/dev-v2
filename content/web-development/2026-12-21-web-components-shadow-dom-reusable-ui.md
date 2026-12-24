---
date: "2026-12-21T00:10:00+00:00"
title: "بناء مكونات واجهة قابلة لإعادة الاستخدام باستخدام Web Components"
description: "تعلم إنشاء Custom Elements وShadow DOM وواجهات مكونات مستقلة، مع أمثلة عملية للتسجيل والتواصل وإدارة دورة الحياة."
aliases:
  - "/blog/articles/2026-12-21-web-components-shadow-dom-reusable-ui.html"
url: "/web-development/2026-12-21-web-components-shadow-dom-reusable-ui/"
authors: ["عماد الدين لمراني"]
categories: ["أدوات المطورين"]
tags: ["Web Components", "Custom Elements", "Shadow DOM", "HTML Templates", "JavaScript", "Frontend Architecture", "تطوير الويب والبرمجة"]
type: blog
draft: false
image_alt: "مخطط يوضح العلاقة بين Custom Elements وShadow DOM وHTML Template داخل مكون ويب مستقل"
---

تزداد صعوبة صيانة الواجهات عندما تتكرر الأزرار والنوافذ والبطاقات في صفحات متعددة، أو عندما تتعارض أنماط CSS بين أجزاء التطبيق. توفر Web Components مجموعة معايير متصفح لبناء عناصر HTML مخصصة يمكن إعادة استخدامها دون ربطها بإطار عمل واحد. وهي ليست بديلاً إلزامياً عن React أو Vue؛ بل خيار مناسب عندما تحتاج مكونات مستقلة قابلة للتضمين في مواقع أو أنظمة مختلفة.

## ما الذي تتكون منه Web Components؟

يعتمد المصطلح على ثلاث تقنيات أساسية تعمل معاً:

| التقنية | دورها | متى تحتاجها؟ |
|---|---|---|
| Custom Elements | تعريف عنصر HTML مخصص | إنشاء عنصر مثل `<user-card>` |
| Shadow DOM | عزل بنية المكون وأنماطه | منع تسرب CSS وتقليل التعارض |
| HTML Template | حفظ هيكل غير نشط حتى استنساخه | إعادة استخدام markup |

![مخطط يوضح العلاقة بين Custom Elements وShadow DOM وHTML Template داخل مكون ويب مستقل](/images/posts/web-components-architecture.svg)

لا يلزم استخدام التقنيات الثلاث في كل حالة. يمكن تعريف عنصر مخصص دون Shadow DOM. اختر أقل بنية تحقق العزل وإعادة الاستخدام المطلوبين.

## أنشئ أول Custom Element

يجب أن يحتوي اسم العنصر المخصص على شرطة، وألا يتعارض مع العناصر القياسية:

```javascript
class WelcomeCard extends HTMLElement {
  connectedCallback() {
    const name = this.getAttribute("name") || "زائر";
    this.textContent = `مرحباً، ${name}`;
  }
}
if (!customElements.get("welcome-card")) {
  customElements.define("welcome-card", WelcomeCard);
}
```

يمكن استخدام العنصر هكذا: `<welcome-card name="سارة"></welcome-card>`. التحقق من التسجيل يمنع خطأ تعريف الاسم مرتين عندما تُحمّل الشيفرة من أكثر من نقطة دخول.

## اعزل الأنماط باستخدام Shadow DOM

يسمح Shadow DOM بإنشاء شجرة فرعية داخل العنصر، بحيث لا تؤثر قواعد CSS العامة في تفاصيل المكون بالطريقة المعتادة:

```javascript
class StatusBadge extends HTMLElement {
  constructor() {
    super();
    const root = this.attachShadow({ mode: "open" });
    root.innerHTML = `
      <style>
        :host { display: inline-block; }
        span { padding: .25rem .6rem; border-radius: 999px;
               background: #e7f5ec; color: #14532d; }
      </style>
      <span><slot></slot></span>
    `;
  }
}
customElements.define("status-badge", StatusBadge);
```

يتيح `<slot>` تمرير محتوى من الصفحة إلى موضع محدد. استخدم `mode: "closed"` فقط لسبب واضح؛ فهو ليس حاجزاً أمنياً.

## تعامل مع السمات ودورة الحياة

تُستدعى `connectedCallback()` عند إدراج العنصر في DOM، و`disconnectedCallback()` عند إزالته. أما `attributeChangedCallback()` فتسمح بتحديث المكون عند تغير سمات محددة:

```javascript
class RatingValue extends HTMLElement {
  static observedAttributes = ["value"];
  connectedCallback() { this.render(); }
  attributeChangedCallback() { this.render(); }
  render() {
    const value = Math.max(0, Math.min(5, Number(this.getAttribute("value")) || 0));
    this.textContent = `التقييم: ${value} من 5`;
  }
}
customElements.define("rating-value", RatingValue);
```

في المكونات التي تضيف مستمعات إلى `window` أو `document`، أزل المستمعات عند فصل العنصر، أو استخدم AbortController لإدارة دورة حياتها. لا تفترض أن العنصر يُنشأ مرة واحدة فقط.

## متى تختار Web Components؟

| الحالة | التوصية |
|---|---|
| عنصر يستخدم في عدة مواقع أو أطر | خيار قوي |
| مكتبة مكونات عامة مستقلة | مناسب |
| تطبيق مرتبط بالكامل بـ React | مكونات React غالباً أبسط |
| واجهة ذات حالة مشتركة واسعة | قيّم إطار العمل أولاً |
| تحسين تدريجي لصفحة HTML تقليدية | مناسب |

انتبه إلى الوصولية: استخدم عناصر HTML الدلالية، ووفّر أسماء واضحة للأزرار، ولا تعتمد على اللون وحده. اختبر لوحة المفاتيح وقارئات الشاشة، خاصة عند بناء عناصر تفاعلية مخصصة.

## اختبر المكون قبل نشره

اختبر التسجيل مرة واحدة، وتغير السمات، والفصل وإعادة الإدراج، وحالات غياب السمات، والسلوك في المتصفحات المستهدفة. اختبر المكون داخل الصفحة الفعلية للتأكد من عدم تعارضه مع CSS أو أدوات التحليل.

للتوسع راجع [MDN: Using custom elements](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_custom_elements) و[MDN: Using shadow DOM](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM).

## روابط متابعة

- [بنية CSS باستخدام المتغيرات والتدرج والخصوصية](/blog/articles/2026-12-18-css-architecture-cascade-specificity-variables.html)
- [استعلامات CSS Container Queries للمكونات المتجاوبة](/blog/articles/2026-12-18-css-container-queries-responsive-components.html)
- [إتاحة نماذج الويب والتحقق من المدخلات](/blog/articles/2026-12-14-website-forms-accessibility-validation.html)

**الخلاصة:** تمنح Web Components طريقة معيارية لبناء عناصر مستقلة قابلة للنقل بين المشاريع. ابدأ بمكون صغير، وأضف Shadow DOM عندما تحتاج العزل، ثم اختبر الوصولية ودورة الحياة.

## مصادر رسمية

- [MDN — Web Components](https://developer.mozilla.org/en-US/docs/Web/API/Web_components)
- [WHATWG — HTML Living Standard: Custom elements](https://html.spec.whatwg.org/multipage/custom-elements.html)
- [MDN — Using templates and slots](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_templates_and_slots)

مصطلحات التغطية: Web Components، Custom Elements، Shadow DOM، HTML Templates، JavaScript، Frontend Architecture.
