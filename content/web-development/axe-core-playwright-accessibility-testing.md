---
date: "2026-12-19T17:00:00+00:00"
title: "اختبار إمكانية الوصول آلياً باستخدام axe-core وPlaywright"
description: "دمج axe-core مع Playwright لاكتشاف مشكلات WCAG الشائعة في الصفحات والحالات التفاعلية، مع توضيح حدود الفحص الآلي والمراجعة اليدوية."
aliases:
  - "/blog/articles/axe-core-playwright-accessibility-testing.html"
url: "/web-development/axe-core-playwright-accessibility-testing/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["axe-core", "Playwright", "Accessibility Testing", "WCAG", "Automated Testing", "أدوات المطورين"]
type: blog
draft: false
---

قائمة مراجعة إمكانية الوصول اليدوية مهمة، لكنها لا تمنع تكرار أخطاء مثل حقل بلا اسم واضح أو علاقة ARIA غير صالحة بعد كل تغيير في الواجهة. يمكن دمج axe-core مع Playwright لتشغيل فحص آلي ضمن اختبارات المتصفح، بحيث تظهر بعض المشكلات مبكراً قبل النشر.

الفحص الآلي ليس شهادة امتثال كاملة؛ فهو لا يستطيع الحكم على كل تجربة لوحة المفاتيح أو ترتيب التركيز أو وضوح رسائل الخطأ أو جودة الاستخدام مع قارئ الشاشة. استخدمه كطبقة متكررة إلى جانب الاختبار اليدوي، وليس بديلاً عنه. يرتبط هذا الدليل بـ[قائمة التحقق لإمكانية الوصول في المواقع المتجاوبة](/blog/articles/responsive-website-accessibility-checklist.html) و[اختبارات Playwright من البداية إلى النهاية](/blog/articles/playwright-end-to-end-testing-stable-tests.html) و[تصحيح JavaScript في المتصفح](/blog/articles/2026-12-18-javascript-debugging-chrome-devtools-console-breakpoints.html).

## أضف الحزمة إلى مشروع Playwright

ثبّت @playwright/test و@axe-core/playwright كاعتمادات تطوير، ثم استخدم AxeBuilder مع كائن Page من Playwright. توفر الحزمة واجهة قابلة للتسلسل وتحقن محرك axe في الصفحة والإطارات المدعومة.

```ts
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test('homepage has no automatically detectable accessibility violations', async ({ page }) => {
  await page.goto('/');

  const results = await new AxeBuilder({ page })
    .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
    .analyze();

  expect(results.violations).toEqual([]);
});
```

اختر مجموعة القواعد التي تناسب معيار المشروع، وثبّت إصدار الحزمة في lockfile. إذا حدث تحديث لقواعد axe-core فقد تظهر نتائج جديدة؛ راجعها كجزء من تحديث الاعتمادات ولا تتعامل معها كضجيج تلقائياً.

## افحص الحالة التي يراها المستخدم

AxeBuilder يحلل الصفحة في حالتها الحالية عند استدعاء analyze. لذلك لا يكفي فتح الصفحة إذا كانت المشكلة في قائمة منسدلة أو نافذة حوار أو تبويب لا يظهر إلا بعد التفاعل.

افتح المكوّن أولاً، وانتظر ظهوره، ثم نفّذ الفحص:

```ts
test('navigation menu is accessible when expanded', async ({ page }) => {
  await page.goto('/');

  await page.getByRole('button', { name: 'Navigation Menu' }).click();
  await expect(page.getByRole('navigation')).toBeVisible();

  const results = await new AxeBuilder({ page })
    .include('nav')
    .analyze();

  expect(results.violations).toEqual([]);
});
```

يمكن استخدام include لتحديد جزء من الصفحة، أو exclude لاستثناء منطقة محددة عند وجود سبب موثق. لا تستثنِ مكوّناً كاملاً لمجرد إسكات فشل؛ أصلح المشكلة أو وثق الاستثناء ومالكه وتاريخ مراجعته.

## افهم نتيجة الفحص

تعرض نتائج axe مجموعات مثل violations وpasses وincomplete. تعني violations وجود قواعد لم تتحقق، أما incomplete فتشير إلى حالات لا يستطيع المحرك حسمها ويجب مراجعتها. اقرأ وصف كل مخالفة والعنصر المتأثر ورابط المساعدة قبل تعديل HTML أو ARIA.

| النتيجة | الإجراء |
|---|---|
| Violation | أصلح السبب في HTML أو CSS أو سلوك المكوّن ثم أعد الاختبار |
| Incomplete | راجع الحالة يدوياً أو باستخدام أداة مساعدة |
| Pass | احتفظ بالاختبار حتى لا تعود المشكلة مع تغيير لاحق |

ابدأ بالمخالفات ذات التأثير العالي، مثل غياب اسم يمكن الوصول إليه عن زر أساسي أو تباين غير كافٍ في نص مهم. أصلح السبب المشترك في المكوّن بدلاً من ترقيع كل صفحة على حدة.

## ما الذي لا يستطيع الفحص الآلي ضمانه؟

توضح وثائق axe-core أن نسبة كبيرة من مشكلات WCAG يمكن اكتشافها آلياً، لكن بعض النتائج تحتاج مراجعة بشرية. من أمثلة ما يتطلب اختباراً يدوياً:

- هل يمكن إكمال الرحلة بلوحة المفاتيح فقط؟
- هل ترتيب Tab منطقي ولا يقفز خارج نافذة الحوار؟
- هل ينتقل التركيز إلى المكان الصحيح بعد فتح Modal وإغلاقه؟
- هل رسائل الأخطاء مفهومة ومعلنة لقارئ الشاشة؟
- هل النص البديل للصورة يشرح غرضها في سياق الصفحة؟
- هل يمكن فهم المحتوى دون الاعتماد على اللون وحده؟

نفّذ جولة باستخدام لوحة المفاتيح وقارئ شاشة، وراجع الصفحات ذات الحالات التفاعلية. يمكنك استخدام Accessibility Insights أو أدوات المتصفح لتوسيع التغطية، لكن لا تخلط بين نجاح فحص آلي وبين تحقق شامل من تجربة المستخدم.

## اربط الفحص ببوابة CI

شغّل الاختبارات على المسارات المهمة في كل Pull Request. اجعل التقرير يوضح معرف القاعدة والعنصر والصفحة، واحفظ نتيجة الفحص كـ artifact عند الفشل. لا تسمح بتجاهل كل المخالفات في إعداد عام؛ إذا احتجت إلى استثناء مؤقت، ضيّق نطاقه وضع موعداً لإزالته.

في التطبيقات متعددة الأدوار، اختبر الصفحات بعد تسجيل الدخول بكل دور، لأن قائمة الإدارة أو نافذة الحساب قد لا تظهر للمستخدم العام. ولا تفحص محتوى غير موثوق أو بيانات حقيقية في بيئة CI.

## قائمة تنفيذ مختصرة

- تثبيت @axe-core/playwright بإصدار مقفل.
- تشغيل الفحص على الصفحات ذات الأولوية.
- فتح القوائم والنوافذ والحالات المخفية قبل تحليلها.
- معالجة violations وعدم إسكاتها جماعياً.
- مراجعة incomplete يدوياً.
- اختبار لوحة المفاتيح وقارئ الشاشة بشكل مستقل.
- حفظ تقارير CI دون بيانات حساسة.

## مراجع رسمية

- [Playwright — Accessibility testing](https://playwright.dev/docs/accessibility-testing)
- [Deque — axe-core](https://github.com/dequelabs/axe-core)
- [@axe-core/playwright — package documentation](https://www.npmjs.com/package/@axe-core/playwright)
