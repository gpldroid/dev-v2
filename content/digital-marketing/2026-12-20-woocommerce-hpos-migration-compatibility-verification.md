---
date: "2026-12-20T01:42:00+00:00"
title: "ترحيل WooCommerce إلى HPOS والتحقق من توافق الإضافات والطلبات"
description: "خطط للانتقال من WordPress Posts Storage إلى High-Performance Order Storage، واستخدم Compatibility Mode وأدوات WP-CLI للتحقق والتراجع الآمن."
aliases:
  - "/blog/articles/2026-12-20-woocommerce-hpos-migration-compatibility-verification.html"
url: "/digital-marketing/2026-12-20-woocommerce-hpos-migration-compatibility-verification/"
authors: ["عماد لمراني"]
categories: ["التجارة الإلكترونية"]
tags: ["WooCommerce", "HPOS", "High-Performance Order Storage", "Order Migration", "WP-CLI", "Plugin Compatibility", "التجارة الإلكترونية"]
type: blog
draft: false
---

تخزن إصدارات WooCommerce القديمة بيانات الطلبات ضمن جداول WordPress العامة مثل `_posts` و`_postmeta`. أما **High-Performance Order Storage (HPOS)** فيستخدم جداول مخصصة للطلبات وعناوينها وبياناتها التشغيلية والبيانات الوصفية. يساعد هذا التصميم على فصل بيانات الطلبات عن المحتوى العام وتحسين مسارات القراءة والكتابة في المتاجر.

تفعيل HPOS ليس مجرد تغيير خيار في لوحة التحكم؛ يجب التأكد من توافق الإضافات، ومزامنة البيانات، ومراجعة التقارير والمهام المجدولة، واختبار مسارات الطلبات قبل التحويل في الإنتاج. هذا الدليل يركز على الترحيل والتحقق، وليس على إعدادات المتجر الأساسية أو إدارة الطلبات اليومية. راجع [إدارة الطلبات والاستردادات في WooCommerce](/blog/articles/woocommerce-order-management-refunds-workflow.html) و[اختبار الدفع والشحن](/blog/articles/woocommerce-payment-shipping-testing.html) ضمن خطة الاختبار الشاملة.

## ما الذي يتغير مع HPOS؟

في وضع WordPress Posts Storage القديم تُحفظ بيانات الطلب ضمن جداول المنشورات والبيانات الوصفية. في HPOS تنتقل البيانات إلى جداول مخصصة، منها:

- `wp_wc_orders`
- `wp_wc_order_addresses`
- `wp_wc_order_operational_data`
- `wp_wc_orders_meta`

بادئة `wp_` قد تختلف حسب تثبيت WordPress. لا تتعامل مع أسماء الجداول أو بنيتها كواجهة تطبيق عامة؛ استخدم WooCommerce CRUD APIs بدلاً من كتابة SQL مباشر على جداول الطلبات.

| التخزين | مكان بيانات الطلب | ملاحظة |
|---|---|---|
| WordPress Posts Storage | `_posts` و`_postmeta` | التخزين التقليدي |
| HPOS | جداول WooCommerce المخصصة | نموذج التخزين الحديث |
| Compatibility Mode | مزامنة بين المخزنين | مرحلة انتقال وتوافق |

من WooCommerce 8.2، أصبح HPOS مفعلاً افتراضياً للتثبيتات الجديدة، بينما المتاجر الموجودة تستطيع التبديل بعد التحقق من التوافق والمزامنة. راجع [وثائق HPOS الرسمية](https://developer.woocommerce.com/docs/features/orders/high-performance-order-storage/) لمعرفة تفاصيل بنية التخزين وإعدادات التوافق.

## افحص توافق الإضافات قبل الترحيل

ابدأ بجرد الإضافات التي تقرأ الطلبات أو تكتبها أو تضيف حقولاً لها، مثل بوابات الدفع والشحن والاشتراكات والفواتير وERP والتقارير. قد تعتمد إضافة قديمة على `get_post_meta()` أو استعلامات `WP_Query` على `shop_order`، وهذه الافتراضات قد لا تعمل عندما يصبح HPOS مصدر التخزين الأساسي.

راجع قائمة الإضافات غير المتوافقة من WooCommerce > Settings > Advanced > Features. لا توقف إضافات الاشتراكات أو الحجوزات أو أي إضافة تخزن أنواع محتوى مرتبطة بالطلبات أثناء الترحيل؛ تؤكد وثائق WooCommerce أهمية إبقائها مفعلة لتجنب عدم اتساق البيانات.

للمطورين، يجب استخدام واجهات CRUD الخاصة بـ WooCommerce مثل `wc_get_order()` وطرق كائن الطلب بدلاً من قراءة جداول التخزين مباشرة. إذا كنت تطور إضافة، أعلن التوافق فقط بعد اختبارها فعلياً:

```php
<?php
add_action('before_woocommerce_init', function (): void {
    if (class_exists(\Automattic\WooCommerce\Utilities\FeaturesUtil::class)) {
        \Automattic\WooCommerce\Utilities\FeaturesUtil::declare_compatibility(
            'custom_order_tables',
            __FILE__,
            true
        );
    }
});
```

هذا الإعلان يصف توافق الإضافة مع HPOS؛ لا تضفه إلى إضافة لمجرد إخفاء تحذير لوحة التحكم. اختبر إنشاء الطلب وتحديثه واسترجاعه والإلغاء والاسترداد والمهام الخلفية أولاً. راجع [دليل WooCommerce للمطورين حول HPOS](https://developer.woocommerce.com/docs/features/high-performance-order-storage/) قبل نشر التوافق.

## جهز Staging والنسخ الاحتياطي

أنشئ نسخة Staging تمثل حجم الطلبات والإضافات والإعدادات في الإنتاج قدر الإمكان. خذ نسخة احتياطية قابلة للاستعادة من قاعدة البيانات والملفات، وتحقق من استعادة النسخة في بيئة منفصلة. لا تبدأ الترحيل أثناء ضغط المبيعات أو عندما تكون هناك عمليات نشر أو ترحيلات قاعدة بيانات أخرى.

قبل التبديل، سجل عدد الطلبات، وآخر طلب، وحالات الطلبات، والمبالغ والضرائب والعملات، والبيانات الوصفية التي تستخدمها الإضافات. جهز خطة إيقاف مؤقت للمهام التي تكتب إلى الطلبات إذا تطلبت عملية التحقق ذلك، مع تحديد واضح لكيفية استئنافها.

## فعّل Compatibility Mode ومزامنة البيانات

من لوحة التحكم افتح WooCommerce > Settings > Advanced > Features. ابدأ بتفعيل **Enable compatibility mode** مع إبقاء WordPress Posts Storage مصدراً أساسياً للطلبات. يسمح ذلك بمزامنة بيانات الطلبات بين المخزن القديم وجداول HPOS الجديدة قبل جعل HPOS المصدر الأساسي.

تستخدم WooCommerce مهام Action Scheduler لمعالجة المزامنة على دفعات. يمكنك متابعة المهام من WooCommerce > Status > Scheduled Actions، ومراجعة المهام المعلقة أو الفاشلة. لا تفترض أن حفظ الإعداد يعني اكتمال المزامنة فوراً؛ تحقق من انتهاء الدفعات ومن عدم وجود أخطاء.

توضح [خطوات تفعيل HPOS للمتاجر الموجودة](https://developer.woocommerce.com/docs/features/orders/high-performance-order-storage/enable-hpos/) ترتيب Compatibility Mode والمهام المجدولة قبل التبديل.

## استخدم WP-CLI للتحقق من التقدم

في بيئة تملك فيها صلاحية تشغيل WP-CLI، توفر WooCommerce أوامر لفحص ومزامنة البيانات. ابدأ بمعرفة عدد الطلبات التي ما زالت بحاجة إلى المزامنة:

```bash
wp wc hpos count_unmigrated
```

يمكن تشغيل المزامنة وفق إعداد مصدر البيانات الحالي:

```bash
wp wc hpos sync
```

وللتحقق من الاتساق عندما يكون Compatibility Mode مفعلاً:

```bash
wp wc hpos verify_data
```

نفذ الأوامر في Staging أولاً، واحفظ المخرجات، وراقب استهلاك CPU والذاكرة ووقت التنفيذ. في المتاجر الكبيرة، قسّم العمل إلى دفعات وخطط لتشغيله في أوقات منخفضة الحركة. توضح [وثائق WooCommerce CLI الخاصة بـ HPOS](https://developer.woocommerce.com/docs/features/orders/high-performance-order-storage/cli-tools/) خيارات العد والمزامنة والتحقق.

## اختبر الطلبات والإضافات بعد التحويل

بعد اكتمال المزامنة، اختر HPOS كمخزن الطلبات في Features، واحتفظ بوضع التوافق فترة مراقبة مناسبة وفق خطة الترحيل. اختبر تدفقاً كاملاً من إنشاء الطلب إلى الدفع وتحديث الحالة والبريد والشحن والاسترداد، وليس مجرد فتح صفحة الطلب في لوحة التحكم.

| سيناريو | ما الذي تتحقق منه؟ |
|---|---|
| Checkout جديد | إنشاء الطلب وتخزين بياناته |
| بوابة الدفع | تحديث الحالة ومعرف المعاملة |
| Webhook | عدم تكرار المعالجة أو فقدانها |
| تعديل الطلب | حفظ العنوان والحقول المخصصة |
| Refund | القيمة والحالة وسجل الاسترداد |
| Subscriptions/Bookings | توافق الإضافات والبيانات المرتبطة |
| تقارير الإدارة | تطابق الأعداد والإيرادات |
| Scheduled Actions | عدم تراكم مهام فاشلة |

إذا كانت لديك Webhooks، راجع [تأمين WooCommerce Webhooks ومنع التكرار](/blog/articles/2026-12-19-woocommerce-webhooks-idempotency-signatures.html). وإذا كانت رسائل الطلبات جزءاً من سير العمل، تحقق من [إشعارات WooCommerce البريدية](/blog/articles/2026-12-20-woocommerce-order-emails-triggers-delivery-troubleshooting.html).

## راقب الأداء والاتساق

لا تفترض أن HPOS سيحل كل مشكلة أداء في المتجر؛ قد تكون الاستعلامات البطيئة أو الإضافات أو الاستضافة أو مهام Action Scheduler هي السبب الحقيقي. قارن زمن فتح قائمة الطلبات، ووقت البحث والتصفية، وأداء التقارير، وعمليات Checkout قبل الترحيل وبعده. راقب أخطاء PHP وSQL وسجلات WooCommerce خلال فترة المراقبة.

احتفظ بجدول مرجعي قبل وبعد يتضمن عدد الطلبات لكل حالة وإجمالي المبيعات وعدد عمليات الاسترداد، مع مقارنة عينات من الطلبات القديمة والجديدة. لا تعتمد على مقارنة إجمالي واحد فقط إذا كانت الإضافات تضيف حقولاً مخصصة أو تنفذ عمليات مالية خارج مسار WooCommerce الأساسي.

## خطة التراجع

إذا ظهرت مشكلة توافق، لا تحذف الجداول أو تعطل Compatibility Mode فوراً. تحقق من اكتمال المزامنة أولاً، ثم ارجع إلى WooCommerce > Settings > Advanced > Features، واختر WordPress Posts Storage بعد التأكد من أن البيانات متزامنة. احتفظ بوضع التوافق حتى تستقر البيانات وتكتمل مراجعة الطلبات.

توصي WooCommerce بالعودة المؤقتة إلى التخزين القديم عند وجود إضافة غير متوافقة، ثم إعادة المحاولة بعد تحديث الإضافة. راجع [إرشادات تعطيل HPOS والتراجع](https://developer.woocommerce.com/docs/features/orders/high-performance-order-storage/) ولا تنفذ SQL يدوياً لحذف بيانات الترحيل.

## قائمة تحقق قبل تفعيل HPOS في الإنتاج

| الفحص | معيار القبول |
|---|---|
| Backup | نسخة احتياطية تم اختبار استعادتها |
| Extensions | جميع إضافات الطلبات متوافقة ومفعلة |
| Compatibility Mode | المزامنة اكتملت |
| CLI | لا توجد طلبات معلقة أو أخطاء غير معالجة |
| Orders | عينة الطلبات والحقول متطابقة |
| Checkout | الدفع وإنشاء الطلب يعملان |
| Webhooks | المعالجة لا تتكرر ولا تفقد أحداثاً |
| Reports | الإجماليات والتقارير متطابقة |
| Rollback | خطة الرجوع موثقة ومجربة |

HPOS خطوة بنيوية مهمة في WooCommerce، لكن نجاحها يعتمد على التوافق والمزامنة والتحقق، لا على تبديل الإعداد وحده. نفذ الترحيل على Staging أولاً، واستخدم CRUD APIs، واحتفظ بوضع التوافق وخطة رجوع حتى تثبت سلامة الطلبات في الإنتاج.
