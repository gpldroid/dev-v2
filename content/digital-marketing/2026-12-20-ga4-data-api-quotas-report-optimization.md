---
date: "2026-12-20T00:00:00+00:00"
title: "إدارة GA4 Data API Quotas وتحسين تقارير runReport"
description: "افهم Quota Tokens و429 وPropertyQuota، واستخدم limit وoffset وbatchRunReports لتقليل الطلبات وبناء تقارير GA4 مستقرة."
aliases:
  - "/blog/articles/2026-12-20-ga4-data-api-quotas-report-optimization.html"
url: "/digital-marketing/2026-12-20-ga4-data-api-quotas-report-optimization/"
authors: ["عماد لمراني"]
categories: ["التحليلات وقياس الأداء"]
tags: ["GA4", "Google Analytics Data API", "runReport", "API Quotas", "PropertyQuota", "Reporting", "التحليلات وقياس الأداء"]
type: blog
draft: false
---

عندما تنقل تقارير GA4 إلى لوحة تحكم داخلية أو خدمة تقارير دورية، قد تعمل الطلبات في البداية ثم تبدأ بإرجاع أخطاء `429 RESOURCE_EXHAUSTED` عند زيادة عدد المستخدمين أو أبعاد التقرير أو تكرار التحديث. لا يعتمد استهلاك **Google Analytics Data API** على عدد الطلبات وحده؛ بل يتأثر أيضاً بحجم البيانات المطلوبة وتعقيد الفلاتر وعدد الأعمدة والفترة الزمنية والتزامن.

يساعد فهم Quotas على تصميم تقارير مستقرة، وتقليل إعادة الطلبات، ومعرفة متى يجب تقسيم البيانات أو تخزين النتائج مؤقتاً. إذا كنت تستخدم GA4 BigQuery لتقارير SQL واسعة النطاق، راجع [دليل تحليل أحداث GA4 عبر BigQuery](/blog/articles/ga4-bigquery-export-sql-event-analysis.html)، أما هذا الدليل فيركز على Data API وطرق `runReport`.

## افهم فئات Quota في Data API

تفرض Google حدوداً على Data API حسب نوع الطلب والخاصية والمشروع. تشمل الفئات Core وRealtime وFunnel، كما تتضمن الوثائق الحالية فئات إضافية بحسب الوظائف المتاحة للحساب. تُقاس الحدود بمزيج من Tokens والطلبات المتزامنة وأخطاء الخادم، وتختلف سعة الحصة حسب نوع الخاصية.

| نوع الحصة | ما الذي تقيده؟ |
|---|---|
| Tokens per property | استهلاك تقارير الخاصية |
| Tokens per project | استهلاك المشروع المرتبط بطلبات API |
| Concurrent requests | عدد الطلبات المتزامنة |
| Server errors | معدل الأخطاء التي تؤثر في الحصة |
| Realtime quota | طلبات التقارير الفورية |
| Funnel quota | تقارير Funnel |

قد يستهلك تقرير واحد عدداً أكبر من Tokens عندما يطلب صفوفاً وأبعاداً كثيرة أو فلاتر معقدة وفترة طويلة. لذلك لا تتعامل مع كل `runReport` كأنه يستهلك المقدار نفسه.

تشرح [وثائق Google Data API Quotas](https://developers.google.com/analytics/devguides/reporting/data/v1/quotas) الفئات وكيفية احتساب Tokens ومراقبة الرصيد.

## استخدم returnPropertyQuota لمراقبة الاستهلاك

يمكنك إضافة `returnPropertyQuota: true` إلى طلب `runReport` حتى تتضمن الاستجابة معلومات عن الحصة الحالية للخاصية. هذا يساعد على رصد Tokens المتبقية والطلبات المتزامنة قبل أن تصل الخدمة إلى حدها.

مثال طلب HTTP باستخدام متغيرات بيئة للهوية:

```bash
: "${GA4_PROPERTY_ID:?Set GA4_PROPERTY_ID}"
: "${GA4_ACCESS_TOKEN:?Set GA4_ACCESS_TOKEN}"

curl --fail-with-body --silent --show-error \
  -X POST "https://analyticsdata.googleapis.com/v1beta/properties/${GA4_PROPERTY_ID}:runReport" \
  -H "Authorization: Bearer ${GA4_ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "dateRanges": [
      { "startDate": "7daysAgo", "endDate": "yesterday" }
    ],
    "dimensions": [
      { "name": "sessionDefaultChannelGroup" }
    ],
    "metrics": [
      { "name": "sessions" },
      { "name": "totalUsers" }
    ],
    "limit": 1000,
    "returnPropertyQuota": true
  }'
```

يجب أن يحمل Access Token نطاق OAuth مناسباً مثل `analytics.readonly`، وأن يكون حساب الخدمة أو المستخدم مخولاً للوصول إلى الخاصية. لا تضع Token في الشيفرة أو سجل CI أو عنوان URL.

توضح [واجهة runReport الرسمية](https://developers.google.com/analytics/devguides/reporting/data/v1/rest/v1beta/properties/runReport) بنية الطلب ومعلمات `limit` و`offset` و`returnPropertyQuota`.

## قلل تعقيد الطلب قبل زيادة الحصة

قبل طلب رفع الحصة أو توزيع الطلبات على مشاريع متعددة، قلل العمل غير الضروري. لا تطلب عشرات الأبعاد إذا كانت لوحة التحكم تحتاج إلى خمسة فقط، ولا تعيد سحب الفترة نفسها عند كل تحديث إذا لم تتغير البيانات.

| تحسين | الأثر |
|---|---|
| تقليل dimensions | تقليل عدد تركيبات الصفوف |
| تقليل metrics | استجابة أبسط |
| تقليل date range | بيانات أقل |
| تبسيط filters | استهلاك أقل |
| Cache النتائج | تقليل الطلبات المتكررة |
| Batch requests | جمع تقارير متعددة في طلب مناسب |
| Scheduled refresh | تجنب تحديث كل مستخدم لنفس التقرير |

إذا كانت لوحة التحكم تعرض البيانات نفسها لعدد كبير من المستخدمين، اجلب التقرير مرة واحدة وفق جدول تحديث، وخزن النتيجة في Cache أو قاعدة بيانات مناسبة بدلاً من استدعاء API لكل زيارة.

## استخدم limit وoffset للتقسيم

تُرجع Data API عدداً افتراضياً من الصفوف، ويمكن ضبط `limit` و`offset` لتقسيم النتائج الطويلة. تعرض الاستجابة `rowCount` الذي يوضح إجمالي الصفوف، حتى إذا كانت الصفحة الحالية تحتوي على عدد أقل.

مثال تقسيم:

| الطلب | limit | offset |
|---|---:|---:|
| الصفحة الأولى | 10,000 | 0 |
| الصفحة الثانية | 10,000 | 10,000 |
| الصفحة الثالثة | 10,000 | 20,000 |

لا ترفع limit إلى الحد الأعلى تلقائياً؛ فطلب عشرات أو مئات آلاف الصفوف يستهلك موارد أكثر وقد لا يكون مناسباً لتقرير تفاعلي. استخدم Pagination عند الحاجة إلى تفاصيل كثيرة، أو انتقل إلى BigQuery إذا كان الهدف تحليلاً تفصيلياً واسع النطاق.

## تعامل مع 429 و403 دون Retry عشوائي

قد تشير `429 RESOURCE_EXHAUSTED` إلى نفاد حصة أو ضغط على الطلبات، بينما قد تشير `403` إلى تجاوز حصة أو نقص صلاحيات أو سياسة وصول. اقرأ رسالة الخطأ وسببها قبل إعادة الطلب.

عند وجود خطأ مؤقت مرتبط بالحدود، استخدم Exponential Backoff مع Jitter، وحدد عدداً أقصى للمحاولات. لا تعاود الطلبات فوراً داخل حلقة ضيقة؛ فهذا يزيد الضغط وقد يطيل فترة التعافي.

| الحالة | التصرف |
|---|---|
| 429 quota exhausted | إيقاف مؤقت وتقليل الحمل |
| 403 permission denied | مراجعة OAuth scope وصلاحيات الخاصية |
| 5xx | إعادة محاولة محدودة مع Backoff |
| Invalid dimension/metric | تصحيح اسم الحقل |
| Invalid date range | تصحيح الفترة |
| Too many concurrent requests | Queue أو خفض التزامن |

## استخدم Batch Requests وCache وفق طبيعة التقرير

إذا كانت لديك تقارير متعددة لنفس الخاصية والفترة، افحص إمكان استخدام `batchRunReports` لتجميع عدة طلبات متوافقة. لا يعني Batch أن الاستهلاك يصبح صفراً؛ كل تقرير يظل خاضعاً لحدود الفئة والحصة، لذلك راقب PropertyQuota بعد التنفيذ.

استخدم Cache بمدة تناسب طبيعة البيانات: تقارير يومية قد لا تحتاج إلى تحديث كل دقيقة، بينما تقرير Realtime له متطلبات مختلفة. وثّق وقت آخر تحديث في لوحة التحكم حتى لا يظن المستخدم أن البيانات لحظية وهي مخزنة.

إذا كنت تصنف مصادر الزيارات في تقاريرك، يمكن استخدام [Custom Channel Groups في GA4](/blog/articles/2026-12-20-ga4-custom-channel-groups-traffic-classification.html) كبعد تحليلي، مع تثبيت قواعد التصنيف والفترة الزمنية عند المقارنة. ابدأ أيضاً بتحديد الأحداث والمؤشرات في [خطة قياس GA4](/blog/articles/ga4-measurement-plan-events.html)، ويمكنك استخدام [Audience Triggers والجماهير السلوكية](/blog/articles/2026-12-20-ga4-audiences-predictive-triggers-activation.html) لتوسيع التقارير.

## صمم مراقبة للـ Quota والأخطاء

سجل اسم التقرير والفترة والأبعاد والمقاييس وزمن التنفيذ وحالة الاستجابة ومعلومات PropertyQuota عند توفرها. تجنب تسجيل بيانات شخصية أو رموز وصول. راقب الاستهلاك عبر الوقت حتى تعرف إن كان السبب زيادة المستخدمين أو إضافة Dimension مرتفع الكلفة أو تكرار الطلبات.

| القياس | ما الذي تراقبه؟ |
|---|---|
| Quota remaining | الرصيد المتبقي |
| Token consumption | استهلاك كل نوع تقرير |
| 429/403 | أسباب الرفض |
| Latency | زمن تنفيذ التقرير |
| Concurrency | عدد الطلبات المتزامنة |
| Cache hit ratio | نسبة الطلبات المخدومة من Cache |
| Rows returned | عدد الصفوف والصفحات |

## قائمة تحقق قبل نشر تكامل Data API

| الفحص | معيار القبول |
|---|---|
| OAuth | نطاق وصلاحيات مناسبة |
| Property ID | معرف الخاصية صحيح |
| Request design | أبعاد ومقاييس ضرورية فقط |
| Quota | returnPropertyQuota مفعل في المراقبة |
| Pagination | limit وoffset يعالجان rowCount |
| Retry | Backoff مع Jitter وحد أقصى |
| Cache | لا تكرر الطلب نفسه لكل مستخدم |
| Logging | لا تسجل Tokens أو بيانات حساسة |

تحتاج تقارير GA4 API إلى تصميم واعٍ للحصة وليس مجرد زيادة عدد الطلبات. راقب PropertyQuota، وقلل الأبعاد والفترات غير الضرورية، واستخدم Cache وPagination وBackoff حتى تبقى لوحات التقارير مستقرة مع نمو الاستخدام.
