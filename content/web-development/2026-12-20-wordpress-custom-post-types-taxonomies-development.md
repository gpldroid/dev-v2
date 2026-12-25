---
date: "2026-12-20T00:55:00+00:00"
title: "بناء Custom Post Types وTaxonomies مخصصة في WordPress"
description: "سجل أنواع المحتوى والتصنيفات باستخدام register_post_type وregister_taxonomy، واضبط REST API والقوالب والصلاحيات وروابط الأرشيف."
aliases:
  - "/blog/articles/2026-12-20-wordpress-custom-post-types-taxonomies-development.html"
url: "/web-development/2026-12-20-wordpress-custom-post-types-taxonomies-development/"
authors: ["عماد لمراني"]
categories: ["إدارة المحتوى والمنصات"]
tags: ["WordPress", "Custom Post Types", "Custom Taxonomies", "register_post_type", "register_taxonomy", "REST API", "إدارة المحتوى والمنصات"]
type: blog
draft: false
---

عندما يبدأ موقع WordPress بنشر أنواع محتوى مختلفة، مثل الدورات أو الفعاليات أو العقارات أو ملفات الأعمال، قد يصبح استخدام Posts وPages وحدهما غير مناسب. تسمح **Custom Post Types (CPTs)** بإنشاء نوع محتوى له شاشة تحرير وحقول وأرشيف خاص، بينما تنظم **Custom Taxonomies** المحتوى ضمن مجموعات أو وسوم مستقلة.

يجب تصميم هذه البنية قبل كتابة القوالب والروابط الدائمة، لأن نوع المحتوى والتصنيف يؤثران في REST API والأرشيف والصلاحيات وطريقة عرض المحتوى. يختلف هذا عن [هيكل موقع WordPress الأساسي](/blog/articles/wordpress-site-setup-structure.html)، ويتكامل مع [أدوار WordPress وCapabilities](/blog/articles/2026-12-20-wordpress-roles-capabilities-editorial-access.html) و[Application Passwords للـ REST API](/blog/articles/2026-12-20-wordpress-rest-api-application-passwords-integration.html).

## متى تحتاج إلى Custom Post Type؟

استخدم CPT عندما يكون المحتوى كياناً مستقلاً له حقول ودورة تحرير وعرض مختلفة عن المقالات والصفحات. مثال ذلك قائمة دورات لها تاريخ ومدرب ومستوى، أو عقارات لها سعر وموقع وغرف. لا تنشئ CPT لمجرد إضافة لون أو حقل صغير إلى مقال عادي؛ استخدم Custom Fields إذا بقي نوع المحتوى نفسه.

| المحتوى | البنية المناسبة |
|---|---|
| مقالات المدونة | Post |
| صفحات تعريفية ثابتة | Page |
| دورات تدريبية | CPT باسم course |
| فعاليات | CPT باسم event |
| عقارات | CPT باسم property |
| مستوى الدورة أو المدينة | Taxonomy أو Custom Field حسب طبيعة البيانات |

توصي [وثائق WordPress بتسجيل Custom Post Types داخل Plugin](https://developer.wordpress.org/plugins/post-types/registering-custom-post-types/) حتى يبقى المحتوى متاحاً عند تغيير القالب.

## سجل Post Type عبر init

استخدم `register_post_type()` داخل Hook `init`. اختر مفتاحاً قصيراً بحروف صغيرة وأرقام وشرطة أو underscore، ولا يتجاوز 20 حرفاً، ويفضل إضافة Prefix خاص بالمشروع لتقليل تعارض الأسماء مع الإضافات الأخرى.

مثال Plugin بسيط:

```php
<?php
/**
 * Plugin Name: Acme Content Types
 * Description: Registers the Acme course content type.
 */

add_action('init', 'acme_register_course_post_type');

function acme_register_course_post_type(): void
{
    $labels = [
        'name' => __('Courses', 'acme'),
        'singular_name' => __('Course', 'acme'),
        'add_new_item' => __('Add New Course', 'acme'),
        'edit_item' => __('Edit Course', 'acme'),
    ];

    register_post_type('acme_course', [
        'labels' => $labels,
        'public' => true,
        'has_archive' => true,
        'rewrite' => ['slug' => 'courses'],
        'show_in_rest' => true,
        'taxonomies' => ['acme_course_level'],
        'supports' => ['title', 'editor', 'thumbnail', 'excerpt', 'revisions'],
    ]);
}
```

راجع [مرجع register_post_type()](https://developer.wordpress.org/reference/functions/register_post_type/) لمعرفة الخيارات المتاحة مثل public وhas_archive وsupports وcapability_type وshow_in_rest.

## اربط Taxonomy بنوع المحتوى

تستخدم Taxonomy لتجميع المحتوى وفق سمة مشتركة مثل مستوى الدورة أو نوع العقار أو المنطقة. يمكن أن تكون Hierarchical مثل Categories أو غير هرمية مثل Tags. سجلها باستخدام `register_taxonomy()` على Hook `init`، واربطها صراحة بنوع المحتوى من خلال وسيط object types أو إعداد taxonomies في CPT.

مثال:

```php
add_action('init', 'acme_register_course_taxonomies');

function acme_register_course_taxonomies(): void
{
    register_taxonomy('acme_course_level', ['acme_course'], [
        'label' => __('Course Levels', 'acme'),
        'public' => true,
        'hierarchical' => true,
        'show_in_rest' => true,
        'rewrite' => ['slug' => 'course-level'],
    ]);
}
```

| الخيار | أثره |
|---|---|
| hierarchical | يسمح بعلاقات Parent/Child |
| show_in_rest | يتيح الوصول عبر REST API |
| public | يحدد ظهور التصنيف في الواجهة |
| rewrite | يحدد مسار URL |
| object_type | أنواع المحتوى المرتبطة |

توضح [وثائق register_taxonomy()](https://developer.wordpress.org/reference/functions/register_taxonomy/) قواعد التسمية والربط والخيارات. يجب تسجيل Taxonomy بعد تعريف نوع المحتوى أو ربطهما بوضوح في إعدادات CPT.

## اضبط REST API والصلاحيات

إذا أردت تحرير المحتوى عبر Gutenberg أو الوصول إليه من تطبيق خارجي، فعّل `show_in_rest => true` لنوع المحتوى والتصنيفات المطلوبة. سيظهر المسار ضمن namespace `wp/v2` باستخدام REST base المناسب. لا يعني ظهور المسار أن كل مستخدم يستطيع تعديل كل محتوى؛ ما زالت صلاحيات المستخدم وCapabilities تتحكم في عمليات القراءة والإنشاء والتعديل والحذف.

إذا كان نوع المحتوى يحتاج صلاحيات مستقلة، اضبط `capability_type` و`capabilities` و`map_meta_cap` بعناية، ثم اربطها بالأدوار المناسبة. لا تمنح صلاحيات إدارة المحتوى الخاص أو حذف محتوى الآخرين لجميع المحررين.

تشرح [وثائق WordPress لإضافة REST API إلى أنواع المحتوى المخصصة](https://developer.wordpress.org/rest-api/extending-the-rest-api/adding-rest-api-support-for-custom-content-types/) متطلبات show_in_rest ومسارات API.

## جهز قوالب Single وArchive وروابط Permalinks

في القوالب الكلاسيكية يمكن استخدام `single-{post_type}.php` لصفحة عنصر مفرد، و`archive-{post_type}.php` لأرشيف النوع. إذا كان لديك CPT باسم `acme_course`، يمكن إنشاء `single-acme_course.php` و`archive-acme_course.php`. تأكد من أن archive enabled عبر `has_archive` وأن rewrite slug لا يتعارض مع مسار صفحة أو تصنيف آخر.

بعد تغيير إعدادات rewrite، حدّث Permalinks من لوحة WordPress أو نفذ `flush_rewrite_rules()` مرة واحدة عند تفعيل الإضافة أو تغيير القواعد، وليس في كل طلب صفحة. استدعاؤها في كل تحميل يسبب تكلفة غير ضرورية وقد يضعف الأداء.

| العنصر | ما يجب اختباره |
|---|---|
| Single template | صفحة المحتوى المفرد |
| Archive template | قائمة المحتوى |
| Rewrite slug | عدم تعارض المسارات |
| Pagination | صفحات الأرشيف التالية |
| REST route | ظهور CPT وTaxonomy |
| Canonical | عنوان URL الأساسي الصحيح |

## خطط للهجرة والتوافق قبل النشر

إذا كان الموقع يحتوي محتوى سابقاً في Posts وتريد نقله إلى CPT، خطط لمطابقة المعرفات والروابط الدائمة والحقول والتصنيفات قبل تنفيذ الهجرة. لا تغير slug أو taxonomy دون Redirects واختبارات للروابط الداخلية وSitemap. ضع كود التسجيل في Plugin بدلاً من Theme حتى لا تختفي أنواع المحتوى عند تبديل القالب.

اختبر في Staging: إنشاء عنصر وتحريره ونشره، عرض الأرشيف، التصفية عبر Taxonomy، REST API، صلاحيات الأدوار، ونسخ قاعدة البيانات احتياطياً قبل الترحيل.

## قائمة تحقق قبل إطلاق CPT

| الفحص | معيار القبول |
|---|---|
| الحاجة | نوع المحتوى مستقل فعلاً |
| Naming | مفتاح قصير ومسبوق ببادئة |
| Registration | داخل init وPlugin |
| Taxonomy | مرتبطة بنوع المحتوى الصحيح |
| REST API | show_in_rest مضبوط عند الحاجة |
| Capabilities | صلاحيات القراءة والتحرير والحذف مختبرة |
| Templates | Single وArchive تعملان |
| Permalinks | لا تعارض ولا 404 |
| Migration | روابط وبيانات قديمة محفوظة |

Custom Post Types وTaxonomies تمنح WordPress نموذج محتوى أكثر وضوحاً، لكنها تضيف مسؤولية في الروابط والصلاحيات وREST API. صمم نوع المحتوى أولاً، وسجلّه في Plugin، واختبر القوالب والهجرة قبل تفعيله على الإنتاج.
