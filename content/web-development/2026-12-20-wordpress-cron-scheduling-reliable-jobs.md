---
date: "2026-12-20T00:00:00+00:00"
title: "إدارة WP-Cron وجدولة المهام في WordPress باستخدام System Cron"
description: "أنشئ أحداثاً مجدولة دون تكرار، واستخدم wp_next_scheduled وWP-CLI، وانقل التنفيذ إلى System Cron للمهام الحساسة للوقت."
aliases:
  - "/blog/articles/2026-12-20-wordpress-cron-scheduling-reliable-jobs.html"
url: "/web-development/2026-12-20-wordpress-cron-scheduling-reliable-jobs/"
authors: ["عماد لمراني"]
categories: ["إدارة المحتوى والمنصات"]
tags: ["WordPress", "WP-Cron", "System Cron", "WP-CLI", "Scheduling", "Action Scheduler", "إدارة المحتوى والمنصات"]
type: blog
draft: false
---

تستخدم WordPress مهاماً مجدولة لنشر المقالات في وقت محدد، والتحقق من التحديثات، وتشغيل أعمال الإضافات. لكن **WP-Cron ليس خدمة تعمل باستمرار في الخلفية**؛ فهو يتحقق من المهام المستحقة عند وصول طلب إلى الموقع. لذلك قد تتأخر مهمة مجدولة إذا لم يستقبل الموقع زيارات، أو إذا كان الخادم مشغولاً، أو إذا تكررت جدولة الحدث دون فحص.

يساعد فهم WP-Cron على اختيار آلية مناسبة للمهام الدورية، خصوصاً عند إرسال تقارير أو تنظيف بيانات أو تنفيذ عمليات تكامل. يختلف هذا عن [إدارة إضافات WordPress](/blog/articles/wordpress-plugin-management.html) وعن [أدوار وصلاحيات المحررين](/blog/articles/2026-12-20-wordpress-roles-capabilities-editorial-access.html). وإذا كانت المهمة تتصل بخدمة خارجية، راجع [Application Passwords في WordPress REST API](/blog/articles/2026-12-20-wordpress-rest-api-application-passwords-integration.html) للمصادقة المستقلة. ولتنظيم أنواع المحتوى المخصصة، راجع [بناء Custom Post Types وTaxonomies](/blog/articles/2026-12-20-wordpress-custom-post-types-taxonomies-development.html)، كما يشرح [دليل WordPress Multisite](/blog/articles/2026-12-20-wordpress-multisite-network-architecture-setup.html) إدارة المواقع المتعددة ضمن شبكة واحدة.

## كيف يعمل WP-Cron؟

عند تحميل صفحة، يتحقق WordPress من الأحداث المجدولة التي حان موعدها، ثم يحاول تشغيلها. لا يعني موعد الحدث أنه سيبدأ في الثانية نفسها؛ يعتمد التنفيذ على وصول طلب للموقع وعلى قدرة عملية Cron على العمل.

| WP-Cron | System Cron |
|---|---|
| يعتمد على زيارات الموقع | يعمل وفق جدول نظام التشغيل |
| مناسب للمهام غير الحساسة للثانية | مناسب لمواعيد أكثر انتظاماً |
| لا يحتاج صلاحية إعداد Cron على الخادم | يحتاج إعداداً وصلاحية في الاستضافة |
| قد يتأخر عند انخفاض الزيارات | يمكن ضبط تكراره صراحة |
| يبقى ضمن WordPress API | يستطيع تشغيل WP-CLI أو wp-cron.php |

توضح [وثائق WordPress عن Cron](https://developer.wordpress.org/plugins/cron/) آلية تشغيل الأحداث عند تحميل الصفحة، كما تشرح [ربط WP-Cron بجدولة النظام](https://developer.wordpress.org/plugins/cron/hooking-wp-cron-into-the-system-task-scheduler/) متى يكون ذلك مناسباً.

## أنشئ Hook وجدول الحدث مرة واحدة

يحتاج الحدث إلى Hook مسجل عبر `add_action()` ودالة تنفذ المهمة. استخدم `wp_next_scheduled()` قبل `wp_schedule_event()` لتجنب إنشاء نسخة جديدة عند كل تفعيل أو تحميل.

مثال إضافة صغيرة:

```php
<?php
/**
 * Plugin Name: Acme Scheduled Maintenance
 * Description: Schedules a daily maintenance event.
 */

defined('ABSPATH') || exit;

const ACME_MAINTENANCE_HOOK = 'acme_daily_maintenance';

add_action(ACME_MAINTENANCE_HOOK, 'acme_run_daily_maintenance');

function acme_activate_maintenance_plugin(): void
{
    if (!wp_next_scheduled(ACME_MAINTENANCE_HOOK)) {
        wp_schedule_event(
            time() + MINUTE_IN_SECONDS,
            'daily',
            ACME_MAINTENANCE_HOOK
        );
    }
}

register_activation_hook(__FILE__, 'acme_activate_maintenance_plugin');

function acme_deactivate_maintenance_plugin(): void
{
    wp_clear_scheduled_hook(ACME_MAINTENANCE_HOOK);
}

register_deactivation_hook(__FILE__, 'acme_deactivate_maintenance_plugin');

function acme_run_daily_maintenance(): void
{
    update_option('acme_last_maintenance_at', time(), false);
}
```

في الإضافة الحقيقية، اربط `acme_perform_maintenance` بدالة واضحة تنفذ عملاً محدداً وتتعامل مع الأخطاء. لا تضع عمليات طويلة أو اتصالاً خارجياً غير محدود داخل Callback واحد.

تشرح [وثائق wp_schedule_event()](https://developer.wordpress.org/reference/functions/wp_schedule_event/) كيفية إنشاء حدث متكرر، وتوصي باستخدام `wp_next_scheduled()` لمنع الجدولة المكررة.

## اجعل المهمة Idempotent وقابلة للاستئناف

قد تعمل المهمة أكثر من مرة بسبب إعادة المحاولة أو تداخل التنفيذ أو فشل جزء من العملية. صممها بحيث لا يؤدي تكرارها إلى إرسال بريد مرتين أو إنشاء فاتورة مكررة أو حذف بيانات سليمة. استخدم معرف عملية أو حالة معالجة محفوظة، وقسم الأعمال الكبيرة إلى دفعات.

| الممارسة | الفائدة |
|---|---|
| Idempotency key | منع تكرار الأثر التجاري |
| Batch processing | تقليل زمن التنفيذ والذاكرة |
| Lock with expiry | تقليل تداخل نسخ المهمة |
| Checkpoint | استئناف العمل بعد الفشل |
| Error logging | تشخيص الفشل بدلاً من تجاهله |
| Retry policy | إعادة المحاولة ضمن حدود واضحة |

لا تعتمد على قفل دائم بلا مدة انتهاء؛ إذا توقف PHP قبل تحرير القفل فقد تتعطل المهمة إلى أجل غير محدد. استخدم قفلاً له TTL وآلية استرداد، أو اعتمد على Action Scheduler في الأعمال الطويلة عندما تكون الإضافة أو WooCommerce توفره.

## راقب الأحداث باستخدام WP-CLI

يمكنك فحص نظام Cron دون الاعتماد على لوحة التحكم. نفذ:

```bash
wp cron test
wp cron event list
wp cron schedule
```

لتشغيل الأحداث المستحقة يدوياً في بيئة اختبار:

```bash
wp cron event run --due-now
```

استخدم `wp cron event list` لمعرفة Hook وموعد التنفيذ التالي، وراجع رسائل الأخطاء في سجل PHP أو سجلات الاستضافة. توثق [أوامر WP-CLI Cron](https://developer.wordpress.org/cli/commands/cron/) أوامر الاختبار والقائمة والتشغيل والحذف.

## انقل التنفيذ إلى System Cron عند الحاجة

إذا كانت المهام يجب أن تعمل حتى مع عدم وجود زيارات، أو تحتاج إلى توقيت أكثر انتظاماً، يمكن إعداد Cron في نظام التشغيل لتشغيل أحداث WordPress المستحقة. في هذه الحالة أضف في `wp-config.php`:

```php
define('DISABLE_WP_CRON', true);
```

ثم أضف مهمة مجدولة على الخادم، بعد التأكد من أن WP-CLI يعمل من مسار الموقع:

```cron
*/5 * * * * cd /var/www/example && wp cron event run --due-now --quiet
```

هذا المثال يشغّل الأحداث المستحقة كل خمس دقائق. عدّل المسار والمستخدم والجدول وفق الاستضافة، ولا تشغل نفس المهمة عبر WP-Cron وزيادة على System Cron في الوقت نفسه دون فهم أثر التكرار.

توصي وثائق WordPress بإيقاف التشغيل التلقائي عند الاعتماد على المجدول الخارجي حتى لا يستمر WP-Cron في إطلاق الفحص عند كل زيارة. احتفظ بطريقة تشغيل واحدة واضحة، واختبرها بعد تفعيل `DISABLE_WP_CRON`.

## انتبه للمهام الطويلة وAction Scheduler

WP-Cron مناسب للمهام المجدولة المعتادة، لكنه ليس دائماً أفضل محرك لمعالجة طوابير كبيرة أو عمليات متجر متعددة الخطوات. تستخدم WooCommerce وإضافات أخرى Action Scheduler لإدارة المهام المؤجلة والدفعات. راقب قائمة Scheduled Actions، وافحص المهام الفاشلة والمتراكمة، ولا تنشئ نظام طوابير موازياً إذا كانت المنصة توفر آلية مناسبة.

| نوع المهمة | التصميم المناسب |
|---|---|
| نشر مقال مجدول | WP-Cron الافتراضي |
| تنظيف يومي محدود | WP-Cron أو System Cron |
| مزامنة API طويلة | دفعات وRetries |
| معالجة طلبات متجر | Action Scheduler أو تكامل موثوق |
| تقرير دوري حساس للوقت | System Cron مع مراقبة |
| إعادة محاولة مهمة فاشلة | سياسة Retry وحدود زمنية |

## اختبر التوقيت والفشل قبل الإنتاج

اختبر الحدث في Staging، وتحقق من موعده التالي، وسجل وقت البدء والانتهاء وعدد السجلات المعالجة. جرّب تعطيل اتصال خارجي أو إعادة تشغيل المهمة، وتأكد من عدم تكرار الأثر التجاري. عند استخدام System Cron، تحقق من أن المستخدم الذي يشغله يملك صلاحيات الملفات والاتصال بقاعدة البيانات المناسبة، وأن سجلات Cron لا تحتوي أسراراً.

| الاختبار | معيار القبول |
|---|---|
| Activation | حدث واحد مجدول |
| Reactivation | لا توجد نسخة مكررة |
| Deactivation | إزالة الحدث المطلوب |
| Due event | يعمل عند حلول موعده |
| Low traffic | System Cron يشغل المهام إذا لزم |
| Failure | تسجيل الخطأ وإمكانية إعادة المحاولة |
| Duplicate run | لا تتكرر الآثار |
| Monitoring | وقت التنفيذ والنتيجة قابلان للتتبع |

## قائمة تحقق قبل اعتماد Cron

| الفحص | معيار القبول |
|---|---|
| Hook | اسم فريد ودالة مسجلة |
| Scheduling | فحص wp_next_scheduled قبل الإضافة |
| Cleanup | إزالة الحدث عند تعطيل الإضافة |
| Idempotency | لا تتكرر العمليات الحساسة |
| Runtime | المهمة قصيرة أو مقسمة |
| System Cron | مستخدم ومسار وجدول صحيح |
| DISABLE_WP_CRON | متوافق مع طريقة التشغيل المختارة |
| Monitoring | سجل أخطاء ومتابعة الأحداث المتأخرة |

WP-Cron حل عملي للمهام غير الحساسة للثانية، لكنه يعتمد على حركة الموقع. عندما تحتاج إلى تنفيذ أكثر انتظاماً، استخدم System Cron مع WP-CLI، وصمم المهام لتكون قابلة للتكرار والاستئناف والمراقبة.
