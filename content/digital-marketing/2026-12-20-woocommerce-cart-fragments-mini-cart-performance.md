---
date: "2026-12-20T02:02:00+00:00"
title: "تحسين WooCommerce Cart Fragments وأداء Mini Cart"
description: "افهم wc-cart-fragments وget_refreshed_fragments، وشخّص طلبات AJAX المتكررة، واضبط تحديث Mini Cart دون تعطيل تجربة السلة."
aliases:
  - "/blog/articles/2026-12-20-woocommerce-cart-fragments-mini-cart-performance.html"
url: "/digital-marketing/2026-12-20-woocommerce-cart-fragments-mini-cart-performance/"
authors: ["عماد لمراني"]
categories: ["التجارة الإلكترونية"]
tags: ["WooCommerce", "Cart Fragments", "Mini Cart", "AJAX", "Performance", "wc-cart-fragments", "التجارة الإلكترونية"]
type: blog
draft: false
---

قد يفتح المتجر صفحاته بسرعة، لكن المتصفح يرسل طلبات AJAX متكررة لتحديث Mini Cart أو عداد السلة بعد إضافة منتج. في بعض القوالب والإعدادات، يؤدي تحميل **Cart Fragments** في صفحات لا تحتاج إلى تحديث السلة إلى طلبات إضافية واستهلاك غير ضروري للموارد.

يحدث هذا لأن سكربت `wc-cart-fragments` مسؤول عن تحديث أجزاء من واجهة السلة بعد تغيّر محتواها. منذ WooCommerce 7.8، تغير سلوك تحميل السكربت بحيث لا يتم إدراجه على كل صفحات المتجر افتراضياً، بل يرتبط بوجود Mini Cart widget أو الحاجة الصريحة إليه. لذلك يجب تشخيص استخدام القالب قبل تعطيل السكربت أو إعادة تحميله. راجع أيضاً [اختبار الدفع والشحن في WooCommerce](/blog/articles/woocommerce-payment-shipping-testing.html) و[إعداد مناطق الشحن](/blog/articles/2026-12-20-woocommerce-shipping-zones-rates-free-shipping.html).

## ما هي Cart Fragments؟

تسمح Cart Fragments بتحديث أجزاء HTML من الصفحة بعد إضافة منتج إلى السلة دون إعادة تحميل الصفحة بالكامل. يستخدم WooCommerce AJAX endpoint مثل `?wc-ajax=get_refreshed_fragments` لإرجاع HTML fragments وCart Hash، ثم يستبدل العناصر التي تطابق المحددات المسجلة.

| العنصر | الوظيفة |
|---|---|
| `wc-cart-fragments` | سكربت العميل لتحديث أجزاء السلة |
| `get_refreshed_fragments` | طلب AJAX لإعادة جلب HTML fragments |
| `woocommerce_add_to_cart_fragments` | Filter لإضافة أو تعديل fragments |
| `cart_hash` | بصمة حالة السلة |
| Mini Cart widget | واجهة السلة التي تتحدث دون Refresh كامل |

تشرح WooCommerce [أفضل ممارسات Cart Fragments API](https://developer.woocommerce.com/2023/06/16/best-practices-for-the-use-of-cart-fragments-api/) سبب تقليل تحميل السكربت على الصفحات التي لا تحتاج إليه.

## اكتشف الطلبات المتكررة في DevTools

افتح Chrome DevTools ثم Network، واكتب `wc-ajax` في Filter. أعد تحميل الصفحة، ثم راقب الطلبات التي تتضمن `get_refreshed_fragments`. افحص Initiator وTiming وResponse، وكرر الاختبار بعد إضافة منتج إلى السلة وبعد الانتقال بين الصفحات.

| ما تراه في Network | ما الذي تفحصه؟ |
|---|---|
| طلب عند كل تحميل صفحة | هل القالب يحمّل السكربت على نطاق واسع؟ |
| طلبات متكررة بعد Add to Cart | هل أكثر من مكون يطلب تحديث السلة؟ |
| Response بطيء | وقت PHP واستعلامات السلة والجلسة |
| 403 أو 500 | Cache أو Firewall أو خطأ PHP |
| Cart Hash لا يتغير | جلسة المستخدم أو Cache غير متزامن |
| Mini Cart قديم | selector أو fragment لا يطابق HTML |

لا تعتمد على عدد الطلبات وحده؛ تحقق من أن Mini Cart يتحدث فعلاً، وأن عداد السلة والمجموع والمنتجات يعكسون حالة WooCommerce الحالية.

## افهم التغيير منذ WooCommerce 7.8

أوضحت WooCommerce أن سكربت Cart Fragments كان يُحمّل في صفحات كثيرة حتى عندما لا تستخدم الواجهة Mini Cart التي تحتاج إلى تحديثه. ابتداءً من WooCommerce 7.8 أصبح تحميله أكثر ارتباطاً باستخدام Mini Cart widget، ويمكن للمتاجر التي تعتمد على Mini Cart مخصص أن تعيد إدراجه صراحة عند الحاجة.

هذا لا يعني أن تعطيل السكربت آمن لكل متجر. بعض القوالب تضيف Mini Cart مباشرة في ملفاتها أو تستخدم عداداً مخصصاً يعتمد على fragments. راجع [ملاحظات WooCommerce 7.8 للمطورين](https://developer.woocommerce.com/2023/06/13/woocommerce-7-8-released/) قبل تعديل سلوك enqueue.

## حمّل السكربت فقط عندما تحتاج إليه

إذا كان قالبك يوفر Mini Cart مخصصاً يعتمد على Cart Fragments ولا يقوم WooCommerce بتحميل السكربت تلقائياً، يمكنك إدراجه في الصفحات التي تعرض هذه الواجهة فقط. المثال التالي يوضح المبدأ، لكن يجب استبدال شرط الصفحات وفق موضع Mini Cart الحقيقي في قالبك:

```php
<?php
add_action('wp_enqueue_scripts', 'acme_enqueue_cart_fragments', 20);

function acme_enqueue_cart_fragments(): void
{
    if (!function_exists('WC')) {
        return;
    }

    $needs_mini_cart = is_woocommerce() || is_cart() || is_checkout();

    if ($needs_mini_cart) {
        wp_enqueue_script('wc-cart-fragments');
    }
}
```

لا تستخدم هذا الشرط كما هو إذا كان Mini Cart يظهر في Header على جميع الصفحات؛ في هذه الحالة يجب أن يعكس الشرط مكان الواجهة الفعلي. وفي المقابل، لا تدرج السكربت على كل الصفحات لمجرد أن المتجر يستخدم WooCommerce.

توثق WordPress وظيفة [wp_enqueue_script()](https://developer.wordpress.org/reference/functions/wp_enqueue_script/) وكيفية إدراج السكربتات عبر Hook، بينما تشرح WooCommerce سلوك تحميل Cart Fragments في إصدار 7.8.

## أضف Fragment مخصصاً عند الحاجة

إذا كان لديك عداد سلة مخصص، يمكنك إضافة عنصر HTML إلى الاستجابة عبر Filter `woocommerce_add_to_cart_fragments`. يجب أن يكون CSS selector في المفتاح مطابقاً للعنصر الذي تريد استبداله في الصفحة.

```php
<?php
add_filter('woocommerce_add_to_cart_fragments', 'acme_cart_count_fragment');

function acme_cart_count_fragment(array $fragments): array
{
    if (!function_exists('WC') || !WC()->cart) {
        return $fragments;
    }

    ob_start();
    ?>
    <span class="acme-cart-count">
        <?php echo esc_html(WC()->cart->get_cart_contents_count()); ?>
    </span>
    <?php

    $fragments['span.acme-cart-count'] = ob_get_clean();

    return $fragments;
}
```

أضف في القالب عنصراً أولياً يطابق المحدد نفسه:

```html
<span class="acme-cart-count">0</span>
```

لا تضف Fragment مخصصاً إذا كان عداد السلة الحالي يعمل عبر Mini Cart Block أو نظام آخر. كل Fragment إضافي يعني HTML يجب توليده واستبداله عند التحديث، لذلك أبقِ الاستجابة صغيرة.

## تجنب Cache غير الصحيح لجلسة السلة

لا تخزن HTML السلة أو استجابة `get_refreshed_fragments` في Cache مشترك بين المستخدمين. محتوى السلة خاص بجلسة الزائر، وقد يؤدي Cache غير الصحيح إلى عرض عدد أو منتجات مستخدم آخر. تأكد من أن طبقة Cache تستثني الصفحات والطلبات الحساسة وفق إرشادات WooCommerce والاستضافة.

| طبقة | ما الذي يجب مراجعته؟ |
|---|---|
| Page Cache | استثناء Cart وCheckout والصفحات الشخصية |
| AJAX Cache | عدم تخزين استجابة fragments المشتركة |
| Cookies | الحفاظ على جلسة WooCommerce |
| CDN | عدم Cache طلبات wc-ajax |
| Object Cache | اتساق بيانات الجلسة والسلة |
| Mini Cart | تحديث العدّاد والمجموع والمنتجات |

إذا ظهرت سلة قديمة بعد إضافة منتج، افحص Cart Hash وCookies وCache قبل تعديل JavaScript.

## متى تستخدم Mini Cart Block؟

إذا لم تكن بحاجة إلى واجهة Widget قديمة أو تخصيص يعتمد على fragments، فقد يكون Mini Cart Block خياراً مناسباً. تشير WooCommerce إلى أنه بديل لا يعتمد على نفس مشكلة تحميل Cart Fragments على كل صفحة. لكن الانتقال إلى Block قد يتطلب إعادة بناء التصميم والتأكد من توافق القالب والإضافات.

لا تنتقل إلى Block لمجرد تقليل طلب واحد؛ اختبر وظائف الكوبونات والمنتجات المتغيرة والكمية والإزالة والتحديث والـ Drawer على الهاتف والحاسوب. راجع [قيود الكوبونات في WooCommerce](/blog/articles/2026-12-20-woocommerce-coupon-restrictions-usage-limits.html) ضمن حالات اختبار السلة.

## خطة اختبار قبل الإنتاج

| الاختبار | النتيجة المتوقعة |
|---|---|
| تحميل صفحة لا تعرض Mini Cart | لا توجد طلبات fragments غير لازمة |
| Add to Cart | تحديث العداد والواجهة |
| Remove Item | انعكاس التغيير في السلة |
| Variable Product | تحديث صحيح بعد اختيار المتغير |
| Cart/Checkout | إجمالي السلة والخصومات صحيح |
| Cache | لا تظهر بيانات جلسة أخرى |
| Mobile Drawer | يفتح ويحدث دون تأخير غير مبرر |
| Guest/Login | استمرار السلوك بعد تسجيل الدخول |

## قائمة تحقق لتحسين Cart Fragments

| الفحص | معيار القبول |
|---|---|
| Enqueue | السكربت يحمل فقط عند الحاجة |
| Network | الطلبات مفهومة وغير مكررة بلا سبب |
| Fragments | المحددات تطابق عناصر الصفحة |
| Cart Hash | يتغير مع حالة السلة |
| Cache | لا يوجد تخزين مشترك لبيانات المستخدم |
| Mini Cart | الواجهة والعداد متزامنان |
| Compatibility | القالب والإضافات مختبرة |
| Performance | القياس قبل وبعد موثق |

تحسين Cart Fragments لا يعني تعطيل تحديث السلة؛ بل تحميله في الموضع الصحيح، وتقليل الطلبات غير الضرورية، وضمان أن الواجهة تعرض بيانات جلسة المستخدم الحالية. ابدأ من Network، ثم راجع القالب والـ Mini Cart والـ Cache قبل تغيير سلوك السكربت.
