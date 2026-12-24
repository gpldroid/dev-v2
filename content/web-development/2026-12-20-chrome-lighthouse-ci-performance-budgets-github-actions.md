---
date: "2026-12-20T00:00:00+00:00"
title: "أتمتة Lighthouse CI ووضع Performance Budgets في GitHub Actions"
description: "اضبط collect وassert وupload، وحدد حدود الأداء وLCP وحجم الموارد، واستخدم قياسات متعددة لمنع تراجع الصفحات بين Pull Requests."
aliases:
  - "/blog/articles/2026-12-20-chrome-lighthouse-ci-performance-budgets-github-actions.html"
url: "/web-development/2026-12-20-chrome-lighthouse-ci-performance-budgets-github-actions/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["Lighthouse CI", "Performance Budgets", "GitHub Actions", "Core Web Vitals", "Frontend Testing", "CI/CD", "أدوات المطورين"]
type: blog
draft: false
---

قد يحصل الموقع على درجة Lighthouse مرتفعة عند فحصه يدوياً، ثم يتراجع الأداء بعد دمج تغيير يزيد حجم JavaScript أو يضيف صوراً غير محسنة. يساعد **Lighthouse CI** على تشغيل قياسات متكررة مع كل Pull Request، وحفظ التقارير، وفشل البناء عندما تتجاوز مؤشرات محددة حدود الجودة المتفق عليها.

لا يكفي وضع شرط على Performance score وحده؛ فقد يخفي تحسن مقياس تراجع مقياس آخر. اجمع بين درجات الفئات ومؤشرات مثل LCP وحجم الموارد، وحدد حدوداً تناسب صفحاتك الفعلية. هذا يكمل قياس التفاعل عبر [Chrome DevTools Performance Monitor](/blog/articles/2026-12-20-chrome-devtools-performance-monitor-runtime-metrics.html) وقياس رحلات المستخدم باستخدام [Recorder](/blog/articles/2026-12-20-chrome-devtools-recorder-user-flow-replay.html).

## ما الذي يضيفه Lighthouse CI؟

يحول Lighthouse CI الفحص اليدوي إلى خطوات قابلة للتكرار ضمن CI. يتكون التدفق المعتاد من جمع التقارير Collect، والتحقق من Assertions، ثم رفع النتائج Upload. ويمكن استخدامه مع GitHub Actions أو خادم Lighthouse CI لمقارنة تقارير الإصدارات.

| المرحلة | الوظيفة |
|---|---|
| Collect | تشغيل Lighthouse على مجموعة URLs |
| Assert | مقارنة النتائج بالحدود المحددة |
| Upload | حفظ التقارير محلياً أو في خدمة تقارير |
| Compare | مقارنة الأداء بين Builds عند استخدام خادم مناسب |
| PR status | إظهار نتيجة الاختبار ضمن Pull Request |

تشرح [وثائق Lighthouse CI Architecture](https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/architecture.md) مراحل التنفيذ، بينما توضح [وثائق Configuration](https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/configuration.md) خيارات الجمع والحدود والرفع.

## حدد صفحات الاختبار قبل كتابة الإعدادات

لا تختبر الصفحة الرئيسية فقط. اختر مسارات تمثل أنماطاً مختلفة: Landing Page، مقال، صفحة منتج، صفحة قائمة، وصفحة تعتمد على JavaScript. لا تضع عشرات URLs دون سبب؛ ابدأ بأكثر المسارات استخداماً أو أهمية للأعمال.

| نوع الصفحة | سبب إدراجها |
|---|---|
| Home | نقطة الدخول الأساسية |
| Article | الصور والخطوط والمحتوى الطويل |
| Product | صور المنتج والبيانات المنظمة |
| Category | القوائم والتصفح |
| Search/Tool | تفاعل JavaScript |
| Checkout أو Login | لاختبار خاص يتطلب جلسة آمنة |

إذا كانت الصفحات تحتاج إلى مصادقة، استخدم بيئة اختبار وبيانات اصطناعية، ولا ترفع تقارير تحتوي على معلومات شخصية إلى تخزين عام.

## أنشئ lighthouserc.json

يمكن أن يبدأ إعداد Lighthouse CI بهذا المثال. عدّل URLs وأمر تشغيل الخادم حسب إطار العمل وبيئة Build الخاصة بمشروعك:

```json
{
  "ci": {
    "collect": {
      "url": [
        "http://127.0.0.1:4173/",
        "http://127.0.0.1:4173/blog/"
      ],
      "numberOfRuns": 3,
      "startServerCommand": "npm run preview -- --host 127.0.0.1",
      "startServerReadyPattern": "127\\.0\\.0\\.1:4173"
    },
    "assert": {
      "assertions": {
        "categories:performance": [
          "error",
          { "minScore": 0.85, "aggregationMethod": "median" }
        ],
        "categories:accessibility": [
          "error",
          { "minScore": 0.95, "aggregationMethod": "median" }
        ],
        "categories:seo": [
          "error",
          { "minScore": 0.95, "aggregationMethod": "median" }
        ],
        "largest-contentful-paint": [
          "warn",
          { "maxNumericValue": 2500, "aggregationMethod": "median" }
        ],
        "resource-summary:total-byte-weight": [
          "warn",
          { "maxNumericValue": 2000000, "aggregationMethod": "median" }
        ]
      }
    },
    "upload": {
      "target": "filesystem",
      "outputDir": "./artifacts/lighthouse"
    }
  }
}
```

الأمر `npm run preview` مجرد مثال؛ استخدم أمر Preview الذي يشغل نسخة الإنتاج المبنية فعلياً، واضبط Ready Pattern على الرسالة التي يطبعها خادمك. لا تستخدم Development Server إذا كان يغير طريقة تحميل الأصول أو الأداء مقارنة بالإنتاج.

## افهم Assertions وPerformance Budgets

يمكن لـ Lighthouse CI التحقق من درجات الفئات أو نتائج Audits منفردة. استخدم `minScore` لدرجات الفئات و`maxNumericValue` للمقاييس الرقمية. يسمح `aggregationMethod: median` باستخدام وسيط عدة تشغيلات بدلاً من الاعتماد على نتيجة واحدة متقلبة.

| النوع | مثال | متى تستخدمه؟ |
|---|---|---|
| Category score | categories:performance | حد عام لجودة الفئة |
| LCP | largest-contentful-paint | حد زمني لعنصر المحتوى الأكبر |
| Resource size | resource-summary:total-byte-weight | ضبط حجم الموارد |
| Accessibility audit | color-contrast | منع تراجع قابلية الاستخدام |
| SEO audit | canonical أو meta description | منع أخطاء صفحات محددة |

لا تضع Performance score عند 100 كشرط صارم دون دراسة تذبذب بيئة CI. ابدأ بحدود قابلة للتحقيق، واجعل التحذيرات Warn عندما يكون المقياس متقلباً، ثم ارفعها إلى Error بعد استقرار القياس.

## أضف Lighthouse CI إلى GitHub Actions

بعد بناء الموقع، شغّل Lighthouse CI باستخدام ملف الإعداد:

```yaml
name: Lighthouse CI

on:
  pull_request:
  push:
    branches:
      - main

jobs:
  lighthouse:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-node@v4
        with:
          node-version: 22
          cache: npm

      - run: npm ci
      - run: npm run build
      - run: npx --yes @lhci/cli autorun
```

إذا كان المشروع يحتاج إلى إعدادات بيئة أو Static Server مختلف، أضفها إلى خطوات البناء أو `startServerCommand`. ثبّت إصدارات Node وLighthouse CI لتقليل تغير النتائج الناتج عن تحديث الأدوات.

## اختر طريقة رفع التقارير بعناية

يمكنك حفظ النتائج في مجلد Artifacts داخل CI، أو رفعها إلى Temporary Public Storage، أو خادم Lighthouse CI خاص. التخزين العام مناسب لصفحات عامة غير حساسة، لكنه ليس الخيار الصحيح لتقارير صفحات داخلية أو بيانات اختبار سرية.

| Upload target | متى تستخدمه؟ |
|---|---|
| filesystem | حفظ تقارير CI كـ Artifacts |
| temporary-public-storage | مشاركة تقارير صفحات عامة بسرعة |
| lhci server | تاريخ ومقارنة وتقارير طويلة الأجل |
| GitHub status | عرض نتيجة التحقق في PR |

## قلل Flakiness قبل تشديد الحدود

تتغير نتائج Lighthouse بسبب CPU وNetwork وThird-party scripts وA/B tests وعمليات الخلفية. لتقليل التذبذب، استخدم بيئة CI مستقرة، وشغّل عدة مرات، وثبت نسخة Chrome والأدوات، وقلل الاعتماد على خدمات خارجية متغيرة.

| مصدر التذبذب | طريقة المعالجة |
|---|---|
| CI runner ضعيف | استخدم موارد CPU وذاكرة مستقرة |
| إعلانات خارجية | استخدم بيئة اختبار أو استبعد الاعتماديات المتغيرة |
| بيانات عشوائية | ثبّت Fixtures وSeed data |
| عدد تشغيلات قليل | ارفع numberOfRuns |
| صفحة مختلفة كل مرة | ثبّت حالة الاختبار والـ Cache |
| Threshold صارم | استخدم Median وابدأ بتحذيرات |

تشرح [وثائق Lighthouse CI Troubleshooting](https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/troubleshooting.md) أسباب التذبذب وكيفية تحسين ثبات القياس.

## افصل Lab Metrics عن Real User Monitoring

يقيس Lighthouse ظروفاً مخبرية محددة، ولا يصف وحده تجربة كل مستخدمي الموقع. قارن نتائج CI مع بيانات Real User Monitoring وCore Web Vitals عند توفرها. قد تنجح الصفحة في Lighthouse على جهاز CI لكنها تتباطأ على هاتف منخفض الأداء أو شبكة بطيئة.

إذا ظهر تراجع في LCP، افحص أولوية صورة Hero وتحميلها باستخدام [دليل تشخيص LCP](/blog/articles/2026-12-19-lcp-image-priority-responsive-loading.html). وإذا كانت المشكلة مرتبطة بتغيّر التخطيط، راجع [CLS وLayout Shift Debugging](/blog/articles/2026-12-19-cls-layout-shift-debugging.html).

## قائمة تحقق قبل اعتماد Performance Budgets

| الفحص | معيار القبول |
|---|---|
| URLs | تمثل أنواع الصفحات المهمة |
| Build | نسخة الإنتاج هي التي يتم قياسها |
| Runs | عدة تشغيلات لكل مجموعة |
| Assertions | حدود مفهومة ومستقرة |
| Aggregation | Median عند الحاجة |
| Resource budgets | أحجام الموارد محددة |
| Artifacts | التقارير محفوظة ومحمية |
| RUM | نتائج المختبر تقارن ببيانات المستخدمين |

يجعل Lighthouse CI الأداء جزءاً من مراجعة الكود بدلاً من فحص متأخر بعد النشر. ابدأ بمسارات أساسية وحدود واقعية، ثم زد صرامة Assertions مع استقرار القياس، وراقب أثر كل تغيير على صفحات الموقع المهمة.
