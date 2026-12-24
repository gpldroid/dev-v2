---
date: "2026-12-20T00:36:00+00:00"
title: "تطبيق Consent Mode v2 في GA4 والتحقق من إشارات الموافقة"
description: "اضبط default consent قبل تحميل الوسوم، وحدّث ad_user_data وad_personalization وanalytics_storage وفق اختيار المستخدم، ثم تحقق عبر Tag Assistant."
aliases:
  - "/blog/articles/2026-12-20-ga4-consent-mode-v2-implementation-verification.html"
url: "/digital-marketing/2026-12-20-ga4-consent-mode-v2-implementation-verification/"
authors: ["عماد لمراني"]
categories: ["التحليلات وقياس الأداء"]
tags: ["GA4", "Consent Mode v2", "Google Tag Manager", "Consent Management", "Privacy", "Analytics", "التحليلات وقياس الأداء"]
type: blog
draft: false
---

إذا كان الموقع يعرض نافذة موافقة للكوكيز، فلا يكفي أن يخفي النافذة بعد اختيار المستخدم؛ يجب أن تنعكس حالة الموافقة فعلياً على سلوك Google tags. يوفر **Google Consent Mode** واجهة لإبلاغ Google بحالة التخزين والبيانات الإعلانية، حتى تتصرف الوسوم وفق الخيارات التي اختارها المستخدم. ويضيف Consent Mode v2 إشارتين هما `ad_user_data` و`ad_personalization` إلى جانب `ad_storage` و`analytics_storage`.

هذا دليل تقني لربط حل الموافقة الموجود بالموقع أو Google Tag Manager، وليس بديلاً عن تحديد الأساس القانوني أو سياسة الخصوصية المناسبة. ابدأ بتوثيق الأحداث في [خطة قياس GA4](/blog/articles/ga4-measurement-plan-events.html)، واختبر الإشارات بعد التنفيذ عبر [DebugView والتحقق من أحداث GA4](/blog/articles/2026-12-20-ga4-debugview-event-validation-workflow.html)، ثم راجع [إدارة الاحتفاظ بالبيانات وطلبات الحذف](/blog/articles/2026-12-20-ga4-data-retention-user-data-deletion.html).

## افهم أنواع Consent Signals وBasic مقابل Advanced

تتحكم أنواع الموافقة في جوانب مختلفة من التخزين والاستخدام:

| الإشارة | ما الذي تتحكم به؟ |
|---|---|
| `analytics_storage` | تخزين بيانات التحليلات مثل ملفات تعريف الارتباط |
| `ad_storage` | تخزين بيانات الإعلانات |
| `ad_user_data` | إرسال بيانات المستخدم لأغراض الإعلانات |
| `ad_personalization` | تخصيص الإعلانات |

في Basic Consent Mode يتم حظر تحميل Google tags حتى يتفاعل المستخدم مع واجهة الموافقة، ثم تُحمّل الوسوم بعد الموافقة وفق الإعداد. في Advanced Consent Mode يمكن تحميل الوسوم مع حالات افتراضية مثل denied، وتُرسل إشارات محدودة دون ملفات تعريف الارتباط بحسب سلوك الوسوم، ثم تتغير بعد اختيار المستخدم. لا تختَر Basic أو Advanced اعتماداً على القياس وحده؛ يجب أن يطابق التنفيذ سياسة الخصوصية ومتطلبات مؤسستك.

تشرح [نظرة Google العامة إلى Consent Mode](https://developers.google.com/tag-platform/security/concepts/consent-mode) الفرق بين النمطين وكيف تتصرف الوسوم عند منح الموافقة أو رفضها.

## أرسل Default Consent قبل أي أمر قياس

يجب ضبط الحالة الافتراضية قبل أوامر Google tag التي ترسل القياس مثل `config` أو `event`. مثال توضيحي لـ gtag.js:

```javascript
window.dataLayer = window.dataLayer || [];
function gtag() {
  dataLayer.push(arguments);
}

gtag('consent', 'default', {
  analytics_storage: 'denied',
  ad_storage: 'denied',
  ad_user_data: 'denied',
  ad_personalization: 'denied'
});

// حمّل Google tag بعد ضبط الحالة الافتراضية.
gtag('js', new Date());
gtag('config', 'G-XXXXXXXXXX');
```

القيم في المثال تمثل حالة افتراضية توضيحية وليست توصية قانونية موحدة لكل بلد أو موقع. يمكن تطبيق defaults مختلفة حسب المنطقة باستخدام إعدادات region عندما تقتضي سياسة الموقع ذلك. لا تضع default granted لمجرد زيادة عدد الزيارات المقاسة؛ يجب أن تعكس القيم سياسة الموافقة الفعلية.

## حدّث حالة الموافقة عند اختيار المستخدم

عندما يختار المستخدم الموافقة أو الرفض، أرسل update يعكس الاختيار الحالي، واحفظ القرار في آلية إدارة الموافقة حتى يطبق على الصفحات التالية. مثال:

```javascript
function updateConsent({ analytics, ads, adUserData, personalization }) {
  gtag('consent', 'update', {
    analytics_storage: analytics ? 'granted' : 'denied',
    ad_storage: ads ? 'granted' : 'denied',
    ad_user_data: adUserData ? 'granted' : 'denied',
    ad_personalization: personalization ? 'granted' : 'denied'
  });
}
```

لا تفترض أن منح ad_storage يعني تلقائياً منح ad_user_data أو ad_personalization؛ لكل إشارة معنى منفصل. إذا سحب المستخدم موافقته لاحقاً، أرسل update إلى denied فوراً، ولا تنتظر إعادة تحميل الصفحة. وتذكر أن Consent Mode لا يخزن تفضيل المستخدم نيابة عنك؛ يجب أن يحفظه نظام الموافقة أو CMP.

## اربط Consent Mode مع Google Tag Manager

إذا كان الموقع يستخدم GTM، فاستعمل Consent APIs الخاصة بالقوالب مثل `setDefaultConsentState` و`updateConsentState` عند بناء Consent Template. لا تستخدم `gtag('consent', ...)` داخل قالب GTM بديلاً عن واجهات Consent API الخاصة به؛ ترتيب معالجة Data Layer مهم وقد يؤدي استدعاء غير مناسب إلى بدء الحدث قبل تحديث الحالة.

إذا كان نظام الموافقة يحمّل بشكل غير متزامن، يمكن استخدام `wait_for_update` لتحديد مهلة قصيرة تسمح لوحدة الموافقة بإرسال الحالة قبل متابعة الوسوم. لا تجعل المهلة بديلاً عن ضبط ترتيب تحميل صحيح؛ اختبر على اتصال بطيء وعلى الصفحات التي تتغير فيها الموافقة.

تشرح [وثائق Google للمطورين حول إعداد Consent Mode على المواقع](https://developers.google.com/tag-platform/security/guides/consent) ترتيب default/update وطرق gtag.js وGTM، بما فيها الإشارات الإضافية في الإصدار الثاني.

## اختبر الموافقة والرفض وتغيير الاختيار

اختبر جميع الحالات في بيئة Staging قبل النشر. افتح Tag Assistant وتحقق من أوامر consent التي تصل إلى الوسوم، ثم اختبر أن القيم الافتراضية سبقت أوامر القياس، وأن تحديث الاختيار حدث على الصفحة نفسها قبل الانتقال أو إعادة التحميل.

| حالة الاختبار | النتيجة المتوقعة |
|---|---|
| زائر جديد قبل الاختيار | default consent يطبق قبل القياس |
| رفض التحليلات والإعلانات | إشارات التخزين والإعلانات denied |
| الموافقة على التحليلات فقط | analytics_storage granted والباقي حسب الاختيار |
| الموافقة على الإعلانات | كل إشارة إعلانية تتبع قرار المستخدم |
| سحب الموافقة | update يعيد القيم ذات الصلة إلى denied |
| انتقال إلى صفحة أخرى | الحالة المحفوظة تطبق قبل إرسال الأحداث |
| منطقة مختلفة | region-specific defaults مطبقة كما خُطط |

بعد إرسال الإشارات، قد يستغرق ظهور تنبيهات الحالة في Analytics من 48 إلى 72 ساعة. لذلك لا تعتمد على تغير إشعار Admin فوراً كاختبار وحيد؛ راجع Tag Assistant وسلوك الوسوم أولاً. تشرح [وثائق Google للتحقق من إعدادات الموافقة في Analytics](https://support.google.com/analytics/answer/14275483) الإشارات التي يتوقعها Analytics والوقت اللازم لتحديث التنبيهات.

## تجنب أخطاء التنفيذ الشائعة

- تحميل Google tag وإرسال event قبل default consent.
- تحديث واجهة Banner دون إرسال Consent update إلى Google.
- اعتبار الموافقة على التحليلات موافقة تلقائية على الإعلانات.
- عدم تحديث الحالة عندما يسحب المستخدم موافقته.
- نسيان حفظ اختيار المستخدم بين الصفحات.
- استخدام gtag commands داخل GTM template بدلاً من Consent APIs.
- افتراض أن Consent Mode وحده يثبت الامتثال القانوني أو يحدد سياسة الموافقة.

## قائمة تحقق قبل النشر

| الفحص | معيار القبول |
|---|---|
| Consent defaults | تُرسل قبل config/event |
| Consent Mode v2 | الإشارات الأربع معرفة |
| اختيار المستخدم | update يعكس كل قرار |
| سحب الموافقة | الحالة تتغير فوراً |
| الاستمرارية | القرار محفوظ بين الصفحات |
| GTM | استخدام Consent APIs المناسبة |
| Tag Assistant | تسلسل الإشارات صحيح |
| سياسة الخصوصية | القيم متوافقة مع سياسة الموقع |

Consent Mode يربط اختيار المستخدم بسلوك Google tags، لكنه لا ينشئ نظام موافقة ولا يقرر عنك ما يجب جمعه. نفذ default/update بالترتيب الصحيح، واختبر كل حالة، ووثق الإشارات التي ترسلها قبل تشغيل القياس في الإنتاج.
