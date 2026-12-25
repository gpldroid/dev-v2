---
date: "2026-12-20T00:00:00+00:00"
title: "إدارة مخزون WooCommerce وHold Stock وBackorders دون Overselling"
description: "اضبط Stock Management وHold Stock وLow Stock Threshold وBackorders، وافهم حجز المخزون للطلبات المعلقة واختبر تقارير المخزون."
aliases:
  - "/blog/articles/2026-12-20-woocommerce-stock-reservations-backorders-management.html"
url: "/digital-marketing/2026-12-20-woocommerce-stock-reservations-backorders-management/"
authors: ["عماد لمراني"]
categories: ["التجارة الإلكترونية"]
tags: ["WooCommerce", "Inventory", "Hold Stock", "Backorders", "Stock Management", "Overselling", "التجارة الإلكترونية"]
type: blog
draft: false
---

قد يستقبل المتجر طلبين على آخر قطعة متاحة خلال فترة قصيرة، أو يبقى المخزون محجوزاً لطلب لم يكتمل دفعه، أو يسمح للعميل بشراء منتج غير متوفر دون أن تظهر له مدة الانتظار بوضوح. تساعد إعدادات **Stock Management** و**Hold Stock** و**Backorders** في WooCommerce على تنظيم هذه الحالات، لكنها تحتاج إلى إعداد متوافق مع دورة الطلب الفعلية.

هذا الدليل يركز على منطق المخزون وحجز الكميات، وليس على إدارة المتغيرات أو الشحن. إذا كان المنتج يحتوي على مقاسات أو ألوان، راجع [إدارة المنتجات المتغيرة في WooCommerce](/blog/articles/woocommerce-inventory-variable-products.html)، وإذا أردت فحص سير الطلب بعد الدفع، راجع [إدارة الطلبات والاستردادات](/blog/articles/woocommerce-order-management-refunds-workflow.html).

## فعّل Stock Management على مستوى المتجر والمنتج

من WooCommerce > Settings > Products > Inventory فعّل Manage stock لتتبع الكميات. بعد ذلك افتح المنتج نفسه وتأكد من تفعيل Track stock quantity وإدخال الكمية الصحيحة. إذا كان المخزون غير مفعل على مستوى المنتج، فقد يعتمد WooCommerce على Stock Status فقط مثل In stock أو Out of stock أو On backorder دون حساب كمية دقيقة.

| الإعداد | وظيفته |
|---|---|
| Manage stock | تفعيل إدارة الكميات |
| Stock quantity | الكمية المتاحة المسجلة |
| Stock status | In stock أو Out of stock أو On backorder |
| Low stock threshold | الحد الذي يطلق إشعار انخفاض المخزون |
| Out of stock threshold | الحد الذي يحول المنتج إلى غير متوفر |
| Out of stock visibility | إظهار أو إخفاء المنتجات غير المتوفرة |

تشرح [وثائق WooCommerce إعدادات Inventory](https://woocommerce.com/document/configuring-woocommerce-settings/products/) مكان الإعدادات وسلوك الكميات والتنبيهات.

## افهم Hold Stock للطلبات غير المدفوعة

يحدد Hold Stock (minutes) المدة التي يحتفظ فيها WooCommerce بمخزون الطلبات التي ما زالت في حالة Pending payment. عند انتهاء المدة، يمكن إلغاء الطلب المعلق وإعادة الكمية إلى المخزون المتاح.

لا ينطبق هذا الإعداد على كل الحالات؛ تفرق WooCommerce بين Pending payment وOn hold. لذلك لا تضبط Hold Stock على مدة قصيرة قبل فهم بوابة الدفع وطريقة تحديث حالة الطلب، خصوصاً إذا كانت هناك تحويلات بنكية أو وسائل دفع غير فورية.

| حالة الطلب | سلوك المخزون |
|---|---|
| Pending payment | يمكن حجز المخزون مؤقتاً وفق Hold Stock |
| On hold | لا ينطبق عليه Hold Stock بالطريقة نفسها |
| Processing | الطلب انتقل إلى المعالجة |
| Completed | الطلب مكتمل |
| Cancelled | يعود المخزون وفق إعدادات وإجراءات الطلب |
| Refunded | يعتمد أثر المخزون على عملية الاسترداد وإعادة التخزين |

حدد مدة Hold Stock بناءً على متوسط وقت إتمام الدفع، لا على قيمة افتراضية دون اختبار. إذا كان الدفع يحتاج مراجعة يدوية، وضح ذلك للعملاء ولا تعتمد على Pending payment لتمثيل كل مراحل الانتظار.

## اضبط Backorders بوضوح

تسمح Backorders للعميل بطلب منتج نفد مخزونه. يمكن منع الطلبات اللاحقة، أو السماح بها مع إشعار العميل، أو السماح بها دون إشعار واضح. اختر السلوك وفق قدرة التوريد والمدة المتوقعة لإعادة التخزين.

| الخيار | سلوك العميل |
|---|---|
| Do not allow | لا يمكن شراء المنتج عند نفاد المخزون |
| Allow, but notify customer | يسمح بالطلب ويعرض تنبيهاً بأنه Backorder |
| Allow | يسمح بالطلب دون إشعار ظاهر مماثل |

إذا كان المنتج سيصل بعد أسبوعين، يجب أن تكون رسالة Backorder واضحة على صفحة المنتج والسلة وCheckout ورسائل الطلب. لا تستخدم Allow دون Notify إذا كانت مدة التوريد مؤثرة في قرار العميل.

تشرح [وثائق WooCommerce Product Editor](https://woocommerce.com/document/managing-products/product-editor-settings/) إعدادات Stock Status وQuantity وBackorders وسلوك المنتجات المتغيرة.

## اضبط Low Stock Notifications

من إعدادات Inventory فعّل إشعارات Low Stock وOut of Stock وBackorder، وحدد المستلمين والحدود المناسبة. يمكن أيضاً تعديل Low Stock Threshold على مستوى المنتج أو Variation عند الحاجة.

لا تجعل الحد منخفضاً جداً بحيث لا يصل التنبيه إلا بعد نفاد المنتج، ولا تجعله مرتفعاً جداً فينتج عنه عدد كبير من الإشعارات غير المفيدة. استخدم متوسط المبيعات اليومية ومدة التوريد لتحديد نقطة إعادة الطلب.

| المؤشر | ما الذي يحدده؟ |
|---|---|
| Average daily sales | سرعة استهلاك المخزون |
| Lead time | مدة توريد كمية جديدة |
| Safety stock | مخزون احتياطي |
| Low stock threshold | نقطة إطلاق التنبيه |
| Backorder count | الطلبات التي تنتظر توريداً |

## راقب المخزون عبر Analytics

افتح Analytics ثم Stock لمراجعة المنتجات والـ Variations حسب In stock وLow stock وOut of stock وOn backorder. استخدم SKU موحداً، وتحقق من أن التقارير تشمل المنتجات التي لا تتبع الكميات أيضاً؛ فقد تظهر حالتها دون كمية محددة.

توضح [وثائق WooCommerce Stock Report](https://woocommerce.com/document/woocommerce-analytics/stock-report/) طريقة قراءة تقرير المخزون وتصفيته حسب الحالة.

إذا كانت الكميات لا تتحدث كما تتوقع، افحص إعدادات Manage stock على المنتج، وحالات الطلبات، وعمليات Refund/Cancel، وأي تكامل خارجي يعدل المخزون عبر API.

## اختبر سيناريوهات الحجز والطلب قبل الإنتاج

نفذ الاختبارات في Staging باستخدام منتجات اختبار ذات كميات صغيرة. راقب المخزون قبل وبعد كل حالة، وتأكد من أن الكمية لا تصبح سالبة بسبب تزامن الطلبات أو التكاملات.

| الاختبار | النتيجة المتوقعة |
|---|---|
| شراء آخر قطعة | ينخفض المخزون إلى صفر |
| طلب Pending payment | يحجز المخزون مؤقتاً |
| انتهاء Hold Stock | يلغي الطلب المؤهل ويحرر الكمية |
| طلب On hold | لا يفترض أن يطبق Hold Stock عليه |
| Backorder مع Notify | يظهر التنبيه في رحلة الشراء |
| Backorder ممنوع | لا يسمح بإضافة المنتج |
| Refund/Cancel | المخزون يتبع إعدادات وإجراء إعادة التخزين |
| Variation | تتغير كمية المتغير الصحيح |

اختبر كذلك السلوك مع أكثر من مستخدم يشتري آخر قطعة في الوقت نفسه، وتحقق من أن نظام الدفع لا يترك طلبات معلقة إلى أجل غير محدد.

## قلل Overselling في المتجر

لا تعتمد على إخفاء المنتج غير المتوفر وحده؛ تأكد من تفعيل إدارة الكميات، وضبط مدة الحجز، وتحديد سياسة Backorders، ومراقبة إشعارات انخفاض المخزون. إذا كان المتجر يستخدم تكامل ERP أو نظام مخزون خارجي، حدد أي نظام هو مصدر الحقيقة للكميات، وتجنب تحديث المخزون من مصدرين دون آلية مزامنة واضحة.

راجع [WooCommerce Cart Fragments وMini Cart](/blog/articles/2026-12-20-woocommerce-cart-fragments-mini-cart-performance.html) للتأكد من أن واجهة السلة تعرض حالة حديثة، و[ترحيل HPOS والتحقق من توافق الإضافات](/blog/articles/2026-12-20-woocommerce-hpos-migration-compatibility-verification.html) عند اختبار أنظمة الطلبات والتكاملات.

## قائمة تحقق قبل تفعيل سياسة المخزون

| الفحص | معيار القبول |
|---|---|
| Global stock | Manage stock مضبوط |
| Product stock | الكميات والحالات صحيحة |
| Hold Stock | المدة تناسب الدفع |
| Backorders | السياسة واضحة للعميل |
| Notifications | الحدود والمستلمون مضبوطون |
| Stock report | التقارير متطابقة |
| Integrations | مصدر حقيقة واحد للمخزون |
| Concurrency | اختبار شراء آخر قطعة ناجح |

تمنع إدارة المخزون الجيدة حالات Overselling وتوضح للعميل ما إذا كان المنتج متاحاً أو محجوزاً أو في Backorder. اضبط الإعدادات حسب دورة الدفع والتوريد، واختبر انتقالات الطلب والمخزون قبل تطبيق السياسة على المتجر الحي.
