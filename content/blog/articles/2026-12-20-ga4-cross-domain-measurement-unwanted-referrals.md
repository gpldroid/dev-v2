---
date: "2026-12-20T00:51:00+00:00"
title: "إعداد GA4 Cross-Domain Measurement ومنع Self-Referrals"
description: "اربط نطاق المتجر وبوابة الدفع أو المواقع التابعة عبر linker parameter _gl، واضبط unwanted referrals دون إخفاء أخطاء القياس."
url: "/blog/articles/2026-12-20-ga4-cross-domain-measurement-unwanted-referrals.html"
authors: ["عماد لمراني"]
categories: ["التحليلات وقياس الأداء"]
tags: ["GA4", "Cross-Domain Measurement", "Unwanted Referrals", "Linker", "Attribution", "Google Analytics"]
type: blog
draft: false
---

إذا انتقل المستخدم من موقع الشركة إلى نطاق متجر أو منصة حجز ثم عاد إلى الموقع، فقد يسجل GA4 الزيارة كأنها مستخدم أو جلسة جديدة، أو ينسب العودة إلى نطاق وسيط بدلاً من المصدر الأصلي. يساعد **Cross-Domain Measurement** على استمرار هوية المستخدم والجلسة عبر نطاقات متعددة عندما تستخدم المواقع نفس إعداد Google tag، بينما تعالج قائمة **Unwanted Referrals** النطاقات التي لا تريد اعتبارها مصادر إحالة.

يجب عدم الخلط بين الوظيفتين: Cross-domain measurement يمرر معلومات الربط بين النطاقات عبر `_gl`، أما unwanted referrals فتستبعد نطاقاً من إسناد مصدر الزيارة. ابدأ بتوثيق رحلة المستخدم في [خطة قياس GA4](/blog/articles/ga4-measurement-plan-events.html)، واختبر الأحداث بعد التغيير عبر [DebugView](/blog/articles/2026-12-20-ga4-debugview-event-validation-workflow.html) وراجع [إعداد الأبعاد المخصصة في GA4](/blog/articles/2026-12-20-ga4-custom-dimensions-metrics-scope-setup.html).

## متى تحتاج إلى Cross-Domain Measurement؟

استخدمه عندما يتنقل المستخدم بين نطاقات مختلفة تمثل أجزاء من الرحلة نفسها، مثل موقع تسويقي ومتجر على نطاق آخر أو منصة حجز خارج النطاق الأساسي. يجب أن تستخدم الصفحات المعنية نفس Google tag ID من Web data stream نفسه حتى تتمكن Analytics من ربط المعرفات.

| رحلة المستخدم | الإجراء |
|---|---|
| `example.com` إلى `shop.example.net` | أضف النطاقين إلى Configure your domains |
| موقع الشركة إلى بوابة دفع مستقلة | قيّم دعم البوابة للـ linker وإمكانية استمرار المعرف |
| نطاقان فرعيان ضمن النطاق نفسه | تحقق من إعداد cookie domain وظهور self-referrals |
| نطاقات مستقلة لا تمثل رحلة واحدة | لا تربطها لمجرد أنها مملوكة للشركة |

تشرح [وثائق Google لإعداد Cross-Domain Measurement](https://support.google.com/analytics/answer/10071811) كيف يحافظ linker على معرّفات المستخدم والجلسة عبر التنقل بين النطاقات.

## اضبط النطاقات في GA4 وGoogle tag

من Admin افتح Data collection and modification ثم Data streams، واختر Web data stream، ثم Configure tag settings ثم Configure your domains. أضف كل نطاق مطلوب باستخدام نوع المطابقة المناسب، واحفظ الإعداد. يجب أن يكون Google tag ID المستخدم في كل النطاقات هو نفسه ومن الـ stream نفسه.

لا تضف نطاقات لا تشارك في رحلة المستخدم. إذا كان لديك نطاق فرعي فقط، تحقق أولاً من إعداد cookie domain ومن أن الصفحات تستخدم Google tag نفسه؛ قد تظهر self-referrals بسبب إعداد غير متسق حتى عندما لا تحتاج إلى ربط نطاقات جذر مختلفة.

## تحقق من Linker Parameter _gl

يضيف Google tag معامل `_gl` إلى رابط الوجهة عند انتقال المستخدم من نطاق إلى آخر عبر رابط أو نموذج يدعمه linker. اختبر ذلك بفتح صفحة المصدر ثم الضغط على رابط يؤدي إلى النطاق الثاني، وراقب عنوان URL في صفحة الوجهة.

| الاختبار | النتيجة المتوقعة |
|---|---|
| رابط مباشر بين النطاقين | يظهر `_gl` على URL الوجهة |
| نموذج يرسل إلى النطاق الآخر | تنتقل معلمات linker وفق الإعداد |
| Redirect في الوجهة | لا يحذف `_gl` قبل معالجة Google tag |
| تحميل Google tag | نفس Measurement ID على النطاقين |
| تقرير الاكتساب | لا تظهر جلسة جديدة بسبب الانتقال الداخلي |

قد تحذف قواعد Redirect أو أنظمة تنظيف query parameters معامل `_gl` قبل وصول الصفحة. افحص Network وRedirect chain إذا كان المعامل يظهر ثم يختفي، ولا تضف النطاق إلى unwanted referrals لإخفاء المشكلة.

## اضبط Unwanted Referrals للحالات المناسبة

من Web data stream افتح Configure tag settings ثم List unwanted referrals، وأضف النطاقات التي لا تريد أن تنسب إليها الزيارات كـ referral sources. قد تشمل هذه النطاقات بوابات دفع أو خدمات مصادقة تعيد المستخدم إلى المتجر بعد إكمال خطوة، بشرط أن تكون قد فهمت رحلة المستخدم وأن Cross-domain measurement غير متاح أو غير مناسب لهذا النطاق.

لا تضف كل نطاقاتك إلى القائمة كحل عام. إذا كان نطاق تابع جزءاً من رحلة قياس واحدة، فالأفضل إعداد Cross-domain measurement بشكل صحيح. استبعاد المصدر لا يصلح فقدان معرّف المستخدم أو الجلسة، وقد يخفي مشكلة في الربط.

توضح [وثائق Google حول Unwanted Referrals](https://support.google.com/analytics/answer/10327750) كيف تطبق Analytics شروط المطابقة وتضيف `ignore_referrer` إلى الأحداث المناسبة.

## اختبر الإسناد والعودة من بوابة الدفع

نفذ رحلة كاملة من أول صفحة هبوط إلى المتجر ثم إلى بوابة الدفع والعودة إلى صفحة الشكر. راقب معامل `_gl` على النطاقات المدعومة، وتأكد من أن redirect لا يحذفه، ثم افحص تقارير DebugView وRealtime ومصدر الجلسة بعد المعالجة.

إذا كان Consent Mode مفعلاً، اختبر الرحلة في حالات الموافقة والرفض أيضاً؛ فقد تختلف طريقة استخدام ملفات تعريف الارتباط ومعرفات القياس وفق حالة الموافقة. راجع [تطبيق Consent Mode v2](/blog/articles/2026-12-20-ga4-consent-mode-v2-implementation-verification.html) حتى لا تخلط بين مشكلة linker ومشكلة consent state.

## أخطاء Cross-Domain الشائعة

- استخدام Measurement ID مختلف على النطاقين.
- نسيان إضافة نطاق الوجهة في Configure your domains.
- حذف `_gl` بواسطة redirect أو URL cleanup.
- إضافة كل النطاقات إلى unwanted referrals بدلاً من إصلاح linker.
- اعتبار كل بوابة دفع نطاقاً داخلياً دون مراجعة سياسة الإسناد.
- اختبار النقر دون إكمال رحلة العودة من بوابة الدفع.

## قائمة تحقق قبل اعتماد الإعداد

| الفحص | معيار القبول |
|---|---|
| Google tag | نفس ID على النطاقات المطلوبة |
| Domain list | النطاقات المشاركة في الرحلة فقط |
| Linker | `_gl` ينتقل إلى الوجهة |
| Redirects | لا تحذف معامل linker |
| Unwanted referrals | نطاقات محددة لسبب واضح |
| Consent | الحالات granted/denied مختبرة |
| Attribution | لا توجد self-referrals غير مقصودة |
| رحلة الدفع | الدخول والخروج والعودة مختبرة |

Cross-domain measurement يربط رحلة المستخدم عبر النطاقات عندما يكون الإعداد متسقاً، بينما unwanted referrals أداة محدودة لتنظيف مصادر الإحالة. أصلح linker أولاً، ثم استبعد المصادر غير المرغوبة عند وجود سبب تحليلي واضح.
