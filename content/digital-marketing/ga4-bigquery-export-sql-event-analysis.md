---
date: "2026-12-19T21:00:00+00:00"
title: "تصدير GA4 إلى BigQuery وتحليل الأحداث باستخدام SQL"
description: "اربط GA4 بـBigQuery، وافهم جداول الأحداث اليومية والآنية وبنية event_params وitems، واكتب استعلامات SQL للتحقق من عمليات الشراء وجودة القياس."
aliases:
  - "/blog/articles/ga4-bigquery-export-sql-event-analysis.html"
url: "/digital-marketing/ga4-bigquery-export-sql-event-analysis/"
authors: ["عماد لمراني"]
categories: ["التحليلات وقياس الأداء"]
tags: ["GA4", "BigQuery", "SQL", "Data Export", "Analytics Engineering", "التحليلات وقياس الأداء"]
type: blog
draft: false
---

تمنحك تقارير GA4 واجهة جاهزة لمتابعة الأداء، لكن بعض الأسئلة تحتاج إلى فحص أحداث أكثر تفصيلاً أو دمجها مع بيانات داخلية. يتيح تصدير GA4 إلى BigQuery الوصول إلى بيانات الأحداث الخام بصيغة قابلة للاستعلام باستخدام SQL، ما يساعد على تدقيق القياس وبناء تحليلات تتجاوز التقارير القياسية.

هذا المسار ليس بديلاً عن إعداد القياس الصحيح. ابدأ بـ[خطة أحداث GA4](/blog/articles/ga4-measurement-plan-events.html)، ثم استخدم [لوحة Looker Studio](/blog/articles/looker-studio-ga4-dashboard-guide.html) لمؤشرات المتابعة، وراجع [قياس الرحلة بين النطاقات](/blog/articles/ga4-cross-domain-measurement-referral-attribution.html) إذا كانت الجلسة تنتقل بين أكثر من نطاق.

## اربط خاصية GA4 بمشروع BigQuery

من GA4 افتح Admin ثم BigQuery Links، واختر المشروع وموقع مجموعة البيانات وإعدادات التصدير المتاحة. يتطلب الربط صلاحيات مناسبة في Google Analytics وGoogle Cloud، وقد تحتاج إلى تفعيل الفوترة وفق إعدادات مشروعك وحجم الاستخدام.

قبل تفعيل التصدير:

- اختر مشروعاً تملكه المؤسسة وتستطيع إدارة صلاحياته.
- حدد منطقة مجموعة البيانات بما يتوافق مع سياسة البيانات ومتطلبات المؤسسة.
- قرر ما إذا كنت تحتاج إلى Daily export أو Streaming export أو كليهما.
- راجع تكاليف التخزين والاستعلام، وحدد ميزانية وتنبيهات.
- امنح محللي البيانات أقل صلاحية لازمة، ولا تجعل مجموعة البيانات عامة.

لا تفترض أن الربط سيملأ تلقائياً كل التاريخ السابق. تحقق من تاريخ بدء التصدير والبيانات المتاحة فعلياً في مجموعة البيانات.

## افهم الجداول اليومية والآنية

تُنشئ عملية التصدير جداول أحداث يومية بأسماء مثل `events_YYYYMMDD`. وقد تظهر جداول مؤقتة أو آنية بالبادئة `events_intraday_` عند استخدام التصدير المتدفق. تختلف حداثة البيانات واكتمالها بحسب نوع التصدير ومعالجة Analytics؛ لذلك لا تخلط الجدول الآني بالجدول اليومي النهائي في تقرير واحد دون سياسة واضحة.

| نوع الجدول | الغرض | ملاحظة تشغيلية |
|---|---|---|
| `events_YYYYMMDD` | بيانات أحداث اليوم بعد التصدير اليومي | مناسب للتحليلات الدورية بعد اكتمال المعالجة |
| `events_intraday_YYYYMMDD` | بيانات آنية أو شبه آنية | قد تتغير أو تُستبدل ببيانات الجدول اليومي |
| `users_YYYYMMDD` عند توفر تصدير بيانات المستخدم | معلومات مستخدم وفق مخطط التصدير | لا تخلطه مع صفوف الأحداث |

تأكد من إعدادات الخاصية ونوع التصدير قبل بناء الاعتماد على جدول بعينه. كما أن بيانات BigQuery الخام قد تختلف عن بعض التقارير القياسية التي تتضمن نمذجة أو معالجة أو تعريفات واجهة GA4.

## افهم بنية الصفوف والحقول المتكررة

كل صف في جدول الأحداث يمثل حدثاً، ويحتوي حقولاً مثل `event_name` و`event_timestamp` و`user_pseudo_id` و`event_params`. بعض الحقول مثل `event_params` و`items` عبارة عن مصفوفات من سجلات متكررة، ولذلك تستخدم SQL تعليمة `UNNEST` للوصول إلى القيم الداخلية.

في `event_params` تخزن القيمة ضمن أحد الحقول المناسبة لنوعها، مثل `string_value` أو `int_value` أو `double_value`. لا تفترض أن كل معلمة نصية أو أن جميع القيم موجودة في العمود نفسه. أما بيانات المنتجات فتوجد في مصفوفة `items` التي تحمل حقولاً على مستوى العنصر.

## استخرج عمليات الشراء ومعرفات المعاملات

المثال التالي يستخرج أحداث `purchase` من جداول فترة محددة. استبدل اسم المشروع ورقم الخاصية والتواريخ بقيم بيئتك:

```sql
SELECT
  event_date,
  TIMESTAMP_MICROS(event_timestamp) AS event_time_utc,
  user_pseudo_id,
  (
    SELECT value.string_value
    FROM UNNEST(event_params)
    WHERE key = 'transaction_id'
  ) AS transaction_id,
  (
    SELECT value.double_value
    FROM UNNEST(event_params)
    WHERE key = 'value'
  ) AS purchase_value,
  (
    SELECT value.string_value
    FROM UNNEST(event_params)
    WHERE key = 'currency'
  ) AS currency
FROM `my-project.analytics_123456789.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20261201' AND '20261231'
  AND event_name = 'purchase';
```

استخدام `_TABLE_SUFFIX` يحد من الجداول التي يفحصها الاستعلام، ويقلل قراءة البيانات عند العمل على مجموعة جداول يومية. إذا كانت قيمة `value` في مشروعك ممثلة بنوع مختلف، افحص بنية الأحداث الفعلية وعدّل استخراج الحقل وفق نوعه.

## اكتشف معرفات الشراء المكررة

يساعد الاستعلام التالي في العثور على معرفات المعاملات التي ظهرت أكثر من مرة خلال الفترة:

```sql
WITH purchases AS (
  SELECT
    (
      SELECT value.string_value
      FROM UNNEST(event_params)
      WHERE key = 'transaction_id'
    ) AS transaction_id
  FROM `my-project.analytics_123456789.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261201' AND '20261231'
    AND event_name = 'purchase'
)
SELECT
  transaction_id,
  COUNT(*) AS event_count
FROM purchases
WHERE transaction_id IS NOT NULL
  AND transaction_id != ''
GROUP BY transaction_id
HAVING COUNT(*) > 1
ORDER BY event_count DESC;
```

ظهور معرف مكرر يستحق التحقيق، لكنه لا يثبت وحده أن الإيراد احتُسب مرتين في كل تقرير. افحص توقيت الأحداث ومصدر إطلاقها وتطابق المستخدم والطلب، وراجع تنفيذ `purchase` في الموقع أو GTM. لا تحذف صفوفاً من المصدر الخام؛ عالج الازدواج في طبقة التحليل بعد توثيق قاعدة إزالة التكرار.

## حلل عناصر المنتجات باستخدام UNNEST

يمكنك الوصول إلى مصفوفة `items` لتحليل المنتجات والكميات. المثال التالي يحصي الوحدات حسب معرف المنتج:

```sql
SELECT
  item.item_id,
  item.item_name,
  SUM(item.quantity) AS units_sold
FROM `my-project.analytics_123456789.events_*`,
UNNEST(items) AS item
WHERE _TABLE_SUFFIX BETWEEN '20261201' AND '20261231'
  AND event_name = 'purchase'
GROUP BY item.item_id, item.item_name
ORDER BY units_sold DESC;
```

انتبه إلى مستوى الصف: بعد استخدام `UNNEST(items)` يصبح لكل عنصر صف مستقل. لا تجمع قيمة الحدث الإجمالية بعد توسيع العناصر دون فهم أثر التكرار، وإلا قد تضاعف الإيراد بعدد العناصر في الطلب.

## ضع ضوابط الجودة والتكلفة

- استخدم نطاق تاريخ محدداً عبر `_TABLE_SUFFIX` عند الاستعلام من جداول الأحداث.
- تجنب `SELECT *` على نطاقات كبيرة إذا كنت تحتاج إلى أعمدة قليلة.
- راقب Bytes processed وحدود التكلفة قبل تشغيل استعلامات واسعة.
- تحقق من المنطقة الزمنية عند تحويل `event_timestamp`؛ القيمة تمثل توقيتاً بوحدة الميكروثانية.
- وثق تعريفات الإيراد والطلبات والاستردادات حتى لا تختلف بين الفرق.
- طبّق سياسات الاحتفاظ والصلاحيات، ولا تنسخ بيانات شخصية إلى مجموعات تحليلية غير مصرح بها.

إذا أردت دمج بيانات الطلبات الداخلية مع أحداث Analytics، استخدم معرفاً تقنياً مناسباً، وحدد أساس الربط وصلاحيات الوصول، وتأكد من أن الدمج لا يكشف هوية المستخدم لمحللين لا يحتاجون إليها.

## قائمة مراجعة قبل الاعتماد

- تم ربط خاصية GA4 بمشروع BigQuery الصحيح.
- المنطقة والصلاحيات والفوترة وسياسة التكلفة مراجعة.
- عُرفت الجداول اليومية والآنية وحدود كل منها.
- الاستعلامات تستخدم نطاق تواريخ واضحاً.
- تم فحص أنواع قيم `event_params` قبل تحويلها.
- تم فهم مستوى الصف بعد `UNNEST(items)`.
- تم فحص معرفات المعاملات الفارغة والمكررة.
- لا توجد بيانات شخصية غير لازمة في التحليل.

## مراجع رسمية

- [Google for Developers — BigQuery export for Google Analytics](https://developers.google.com/analytics/bigquery/overview)
- [Google for Developers — BigQuery export schemas](https://developers.google.com/analytics/bigquery/schemas)
- [Google for Developers — Basic queries for event data export](https://developers.google.com/analytics/bigquery/basic-queries)
