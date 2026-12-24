---
date: "2026-12-20T00:00:00+00:00"
title: "تشخيص اختبارات Playwright المتقطعة باستخدام Trace Viewer"
description: "سجّل Trace عند إعادة المحاولة، وافحص DOM snapshots وNetwork وConsole وTimeline لتحديد أسباب Flaky Tests داخل CI دون زيادة المهلات عشوائياً."
aliases:
  - "/blog/articles/2026-12-20-playwright-trace-viewer-flaky-test-debugging.html"
url: "/web-development/2026-12-20-playwright-trace-viewer-flaky-test-debugging/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["Playwright", "Trace Viewer", "E2E Testing", "Flaky Tests", "CI", "Debugging", "DOM Snapshots", "أدوات المطورين"]
type: blog
draft: false
---

قد ينجح اختبار المتصفح عشر مرات محلياً ثم يفشل مرة واحدة داخل CI، أو يتعطل عند انتظار عنصر لا يظهر إلا بعد اكتمال طلب شبكة معين. تسمى هذه الحالات **Flaky Tests**: اختبارات لا تعطي النتيجة نفسها رغم عدم وجود تغيير مقصود في التطبيق أو الاختبار.

بدلاً من إضافة انتظار ثابت أو مضاعفة المهلات مباشرة، استخدم **Playwright Trace Viewer** لفهم ما حدث أثناء التنفيذ. يسجل Trace تسلسل الأوامر وحالة الصفحة ولقطات DOM وطلبات الشبكة ورسائل Console، ثم يسمح لك بالتنقل بين الخطوات كما لو كنت تعيد فحص الاختبار بعد انتهائه.

هذا الدليل يركز على تسجيل Trace عند الحاجة، قراءته، وربطه بسبب الفشل، ثم حفظه من CI بطريقة لا ترفع تكلفة كل تشغيل. إذا كنت تبدأ ببناء اختبارات المتصفح، راجع [دليل اختبارات Playwright End-to-End المستقرة](/blog/articles/playwright-end-to-end-testing-stable-tests.html)، ويمكنك استخدام [اختبارات Visual Regression](/blog/articles/playwright-visual-regression-testing.html) لمقارنة المظهر بعد إصلاح السلوك. وعند تحليل أداء الصفحة نفسها، يفيدك [Chrome DevTools Performance Flame Chart](/blog/articles/2026-12-19-chrome-devtools-performance-flame-chart.html) في تتبع مهام Main Thread التي قد تؤثر في التفاعل.

## ما الذي يسجله Trace Viewer؟

ملف Trace عبارة عن أرشيف ZIP ينتجه Playwright. لا يقتصر على لقطة شاشة نهائية؛ بل يجمع أدلة زمنية مرتبطة بكل Action، ما يجعل التحقيق في فشل حدث داخل CI ممكناً حتى بعد انتهاء العملية.

| الجزء | ما الذي تراه؟ | السؤال الذي يساعدك على الإجابة عنه |
|---|---|---|
| Actions | تسلسل الأوامر ومدة كل خطوة | عند أي إجراء بدأ الفشل؟ |
| Timeline | توقيت الإجراءات والتنقل بينها | هل سبق الفشل طلب شبكة أو انتظار طويل؟ |
| Before / After | حالة DOM قبل الإجراء وبعده | هل تغيرت الصفحة كما توقعت؟ |
| Snapshots | نسخة قابلة للفحص من DOM | هل كان العنصر موجوداً أو مخفياً؟ |
| Network | الطلبات والاستجابات والتوقيت | هل فشل API أو تأخر؟ |
| Console | رسائل المتصفح والأخطاء | هل وقع JavaScript error؟ |
| Source | موضع السطر في الاختبار | أي تعليمة أنتجت هذا السلوك؟ |

توضح [وثائق Playwright Trace Viewer](https://playwright.dev/docs/trace-viewer) تفاصيل واجهة Actions وSnapshots وNetwork وConsole، كما تشرح [مقدمة Trace Viewer](https://playwright.dev/docs/trace-viewer-intro) كيفية فتح تقرير HTML والانتقال إلى Trace الخاص بالاختبار.

## فعّل التسجيل عند إعادة المحاولة

في CI، لا تسجل Trace لكل اختبار ناجح؛ فهذا يضيف وقتاً وحجماً غير ضروريين، وقد يحتفظ ببيانات صفحة لا تحتاجها. النمط العملي هو تشغيل Trace عند أول Retry، مع إبقاء إعادة المحاولة محدودة حتى لا تخفي الاختبارات غير المستقرة.

أنشئ أو حدّث ملف playwright.config.ts:

    import { defineConfig, devices } from "@playwright/test";

    export default defineConfig({
      testDir: "./tests",
      fullyParallel: true,
      forbidOnly: Boolean(process.env.CI),
      retries: process.env.CI ? 2 : 0,
      workers: process.env.CI ? 2 : undefined,
      reporter: process.env.CI
        ? [["list"], ["html", { open: "never" }]]
        : [["list"], ["html", { open: "on-failure" }]],
      use: {
        baseURL: process.env.BASE_URL ?? "http://127.0.0.1:3000",
        trace: "on-first-retry",
        screenshot: "only-on-failure",
        video: "retain-on-failure",
      },
      projects: [
        {
          name: "chromium",
          use: { ...devices["Desktop Chrome"] },
        },
      ],
    });

خيار on-first-retry يسجل Trace عند أول إعادة محاولة فقط. أما retain-on-failure فيسجل كل تشغيل ويحتفظ بما فشل؛ اختر الوضع وفق تكلفة التشغيل وحجم الأدلة التي تحتاجها. لا تستخدم on لكل الاختبارات في CI بصورة دائمة إلا إذا كان هناك سبب تشخيصي واضح.

## شغّل Trace محلياً عند إعادة إنتاج المشكلة

إذا أمكن إعادة إنتاج الفشل محلياً، اطلب من Playwright تسجيل Trace لكل اختبار في ذلك التشغيل:

    npx playwright test --trace on

بعد انتهاء الاختبارات افتح تقرير HTML:

    npx playwright show-report

يمكنك أيضاً فتح ملف Trace مباشرة بعد معرفة مساره:

    npx playwright show-trace test-results/example-test/trace.zip

إذا لم يكن لديك تقرير HTML، ابحث عن ملف trace.zip داخل مجلد test-results. تأكد من أن مسار الملف يطابق المجلد الذي عيّنه مشروعك في Playwright؛ فقد يختلف اسم المجلد باختلاف اسم الاختبار والمشروع.

## احفظ Trace من GitHub Actions

في CI، يجب رفع نتائج الاختبارات حتى بعد فشلها. المثال التالي يشغّل الاختبارات ثم يرفع مجلد النتائج دائماً، مع مدة احتفاظ محدودة:

    name: Playwright E2E

    on:
      pull_request:
      push:
        branches: [main]

    jobs:
      e2e:
        runs-on: ubuntu-latest
        timeout-minutes: 20
        steps:
          - name: Check out repository
            uses: actions/checkout@v4

          - name: Set up Node.js
            uses: actions/setup-node@v4
            with:
              node-version: 22
              cache: npm

          - name: Install dependencies
            run: npm ci

          - name: Install Playwright browsers
            run: npx playwright install --with-deps chromium

          - name: Run browser tests
            run: npx playwright test

          - name: Upload Playwright evidence
            if: always()
            uses: actions/upload-artifact@v4
            with:
              name: playwright-test-results
              path: |
                test-results/
                playwright-report/
              if-no-files-found: ignore
              retention-days: 14

لا تنسَ أن always() لا تعني أن كل خطوة سابقة نجحت؛ بل تسمح بتنفيذ رفع الأدلة حتى عندما تفشل خطوة الاختبار. استخدم اسماً فريداً للأثر عند تشغيل عدة Jobs أو Matrix حتى لا تتداخل الملفات.

## اقرأ Trace بترتيب زمني

ابدأ من الخطوة التي فشلت في تقرير HTML، ثم افتح Trace المرتبط بها. اتبع التسلسل التالي بدلاً من التنقل العشوائي بين اللوحات:

1. **Actions:** حدد الأمر الذي انتهى بخطأ، واقرأ رسالة Playwright والمدة التي استغرقها.
2. **Timeline:** راجع ما سبق الإجراء مباشرة؛ فقد يكون هناك Navigation أو طلب API أو انتظار.
3. **Before:** افحص DOM قبل النقر أو الكتابة. هل العنصر موجود؟ هل هو مغطى بعنصر آخر؟ هل حالته Disabled؟
4. **Action:** افحص Locator المستخدم، وموضع العنصر، والانتظار الذي نفذه Playwright.
5. **After:** تحقق مما إذا كان الإجراء أحدث التغيير المتوقع.
6. **Network وConsole:** اربط الفشل بطلب فاشل أو خطأ JavaScript أو استجابة غير متوقعة.
7. **Source:** ارجع إلى سطر الاختبار وعدّله وفق السبب الذي أثبتته الأدلة.

قد يظهر في سجل الإجراء أن Playwright انتظر العنصر حتى يصبح مرئياً وقابلاً للتفاعل وثابتاً. هذا لا يعني أن كل فشل سببه Timeout؛ ربما كان Locator غير دقيق أو أن التطبيق لم ينتقل إلى الحالة المتوقعة.

## ميّز بين أسباب Flaky Tests

| ما يظهر في Trace | السبب المحتمل | الإصلاح الأفضل |
|---|---|---|
| العنصر غير موجود في Before | الصفحة لم تصل إلى الحالة المطلوبة | انتظر شرطاً وظيفياً أو استجابة محددة |
| عنصران يطابقان Locator | محدد غير فريد | استخدم Role وName أو Locator أكثر تحديداً |
| العنصر موجود لكنه Disabled | حالة التطبيق لم تكتمل | انتظر تفعيل الزر بسبب واضح |
| طلب API يعيد 4xx أو 5xx | بيانات أو خدمة غير مستقرة | افحص الاستجابة وتهيئة الاختبار |
| Navigation يتأخر | شبكة أو خادم أو انتظار غير مناسب | انتظر URL أو حالة الصفحة المطلوبة |
| Console يحتوي استثناء | خطأ في التطبيق | أصلح الخطأ قبل تعديل توقيت الاختبار |
| ينجح محلياً ويفشل في CI | اختلاف بيئة أو تزامن أو بيانات | قارن المتصفح والموارد والبيانات في Trace |

لا تستخدم انتظاراً ثابتاً لعدة ثوانٍ لإخفاء السباق الزمني. استبدله بانتظار قابل للتحقق، مثل:

    import { expect, test } from "@playwright/test";

    test("يؤكد نجاح حفظ الملف الشخصي", async ({ page }) => {
      await page.goto("/profile");

      await page.getByRole("button", { name: "حفظ التغييرات" }).click();

      await expect(
        page.getByRole("status")
      ).toHaveText("تم حفظ التغييرات بنجاح");

      await expect(page).toHaveURL(/\/profile(?:\?.*)?$/);
    });

يجب أن يعكس النص والـ URL الحالة الحقيقية في تطبيقك؛ لا تنسخ المثال دون مطابقة عناصر الواجهة. وإذا كان الحفظ يعتمد على API، أضف تحققاً من الاستجابة أو من حالة البيانات التي تهم المستخدم بدلاً من الاعتماد على مرور عدد ثابت من الثواني.

## افحص Network وConsole دون القفز إلى الاستنتاج

عندما يفشل اختبار بعد النقر، افتح Network وحدد الطلب المرتبط بالإجراء. افحص Method وURL وStatus ووقت الإرسال والاستجابة. قد يكون الطلب ناجحاً لكن الواجهة لم تتحدث بسبب خطأ في معالجة الاستجابة، أو قد يكون الاختبار قد نقر قبل اكتمال تهيئة المكون.

في Console، ابحث عن أخطاء JavaScript ورفض Promise ورسائل CORS أو أخطاء تحميل الموارد. لا تعتبر كل رسالة Warning سبباً للفشل؛ اربطها بالتوقيت وبالإجراء المتعطل.

إذا كان الاختبار يعتمد على API خارجي، ففكر في تثبيت بياناته أو اعتراض الطلبات غير التابعة لنطاق الاختبار. يجب أن تظل اختبارات التكامل التي تقيس الخدمة الحقيقية منفصلة عن اختبارات الواجهة المعزولة حتى لا تختلط أعطال الطرف الثالث بأخطاء التطبيق.

## افتح Trace داخل المتصفح أو محلياً

يمكنك استخدام CLI:

    npx playwright show-trace ./test-results/trace.zip

أو فتح [trace.playwright.dev](https://trace.playwright.dev) واختيار ملف ZIP. وفق وثائق Playwright، تعمل نسخة Trace Viewer المستضافة داخل المتصفح، ولا ترسل محتوى Trace إلى خدمة خارجية أثناء عرضه. مع ذلك، يظل الملف نفسه حساساً ويجب التعامل معه كأثر اختبار قد يحتوي بيانات جلسة أو صفحات داخلية.

لا ترفع Trace يحتوي بيانات مستخدم حقيقية أو Tokens أو بيانات اعتماد إلى مستودع عام. قيّد صلاحيات Artifacts في CI، وقلل مدة الاحتفاظ، واستخدم بيانات اختبار اصطناعية. راجع [أفضل ممارسات Playwright](https://playwright.dev/docs/best-practices) لتحديد إعداد التسجيل المناسب لبيئة التطوير وCI.

## قائمة تحقق قبل إغلاق العطل

- حددت أول Action فاشل بدلاً من الاعتماد على رسالة Timeout وحدها.
- قارنت DOM في Before وAfter.
- راجعت Network وConsole في النطاق الزمني نفسه.
- أثبتت السبب بتكرار الاختبار بعد إصلاحه.
- أزلت الانتظار الثابت إن كان يخفي السباق الزمني.
- أبقيت Trace على أول Retry أو عند الفشل فقط.
- تحققت من عدم احتواء Artifacts على بيانات حساسة.

## الخلاصة

Trace Viewer يحول فشل اختبار المتصفح من رسالة عامة إلى تسلسل أدلة يمكن مراجعته: Action، DOM، Network، Console، وSource. ابدأ بتسجيل Trace عند أول Retry في CI، ثم اربط أول خطوة فاشلة بحالة الصفحة والطلب المرتبط بها. أصلح السبب، لا العرض؛ فزيادة Timeout قد تؤخر ظهور المشكلة لكنها لا تجعل الاختبار مستقراً.

للمراجع الرسمية: [Trace Viewer](https://playwright.dev/docs/trace-viewer)، [Trace Viewer Introduction](https://playwright.dev/docs/trace-viewer-intro)، و[Playwright Best Practices](https://playwright.dev/docs/best-practices).
