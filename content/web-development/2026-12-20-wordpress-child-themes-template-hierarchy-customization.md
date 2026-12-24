---
date: "2026-12-20T00:00:00+00:00"
title: "إنشاء WordPress Child Theme وتخصيص Template Hierarchy بأمان"
description: "أنشئ Child Theme قابلاً للتحديث، واضبط style.css وfunctions.php وtheme.json، وافهم أولوية القوالب في Classic وBlock Themes."
aliases:
  - "/blog/articles/2026-12-20-wordpress-child-themes-template-hierarchy-customization.html"
url: "/web-development/2026-12-20-wordpress-child-themes-template-hierarchy-customization/"
authors: ["عماد لمراني"]
categories: ["إدارة المحتوى والمنصات"]
tags: ["WordPress", "Child Theme", "Template Hierarchy", "Block Themes", "theme.json", "Theme Development", "إدارة المحتوى والمنصات"]
type: blog
draft: false
---

قد تحتاج إلى تغيير Header أو قالب المقال أو تنسيق صفحة منتج، لكن تعديل ملفات القالب الأصلي مباشرة يجعل التحديثات خطرة؛ فقد تستبدل التعديلات عند تحديث القالب. يحل **Child Theme** هذه المشكلة عبر فصل تخصيصات الموقع عن ملفات القالب الأب، مع الاستفادة من تصميمه ووظائفه.

لكن Child Theme ليس مجرد مجلد يحتوي style.css. يجب فهم تحميل ملفات القوالب، وترتيب Template Hierarchy، وسلوك functions.php، واختلاف القوالب الكلاسيكية عن Block Themes. إذا كان هدفك إضافة نوع محتوى مستقل بدلاً من تعديل طريقة العرض، فراجع [Custom Post Types وTaxonomies في WordPress](/blog/articles/2026-12-20-wordpress-custom-post-types-taxonomies-development.html).

## متى تستخدم Child Theme؟

استخدم Child Theme عندما تريد تعديل قوالب أو أنماط أو وظائف القالب الأب مع الاحتفاظ بإمكانية تحديثه. إذا كانت التغييرات كبيرة جداً أو تغير بنية القالب بالكامل، فقد يكون تطوير Parent Theme مستقل أكثر قابلية للصيانة.

| الخيار | مناسب عندما |
|---|---|
| Child Theme | تعديلات مركزة على قالب موجود |
| Parent Theme مستقل | تصميم ووظائف مختلفة جذرياً |
| Plugin | وظيفة يجب أن تبقى عند تغيير القالب |
| Site Editor | تخصيصات Block Theme عبر واجهة WordPress |
| Custom CSS | تعديل محدود لا يحتاج ملفات قالب |

توضح [وثائق WordPress Child Themes](https://developer.wordpress.org/themes/advanced-topics/child-themes/) طريقة إنشاء القالب الابن وما يمكن تجاوزه من ملفات القالب الأب.

## أنشئ مجلد Child Theme وملف style.css

أنشئ مجلداً داخل `wp-content/themes/`، ويفضل استخدام اسم فريد. يجب أن يحتوي ملف `style.css` على Header يحدد اسم القالب الأب في حقل Template، ويجب أن يطابق اسم مجلد القالب الأب حرفياً.

مثال:

```css
/*
Theme Name: Acme Child
Template: twentytwentyfour
Version: 1.0.0
Text Domain: acme-child
*/
```

في هذا المثال، يجب أن يكون مجلد القالب الأب هو `twentytwentyfour`. إذا كان اسم المجلد مختلفاً، فلن يتعرف WordPress على علاقة Parent/Child بالشكل المتوقع.

| الحقل | الغرض |
|---|---|
| Theme Name | اسم القالب في لوحة الإدارة |
| Template | مجلد القالب الأب |
| Version | إصدار Child Theme |
| Text Domain | نطاق ترجمة فريد |

## افهم functions.php في القالب الابن

ملف `functions.php` في Child Theme لا يستبدل ملف القالب الأب؛ يتم تحميل الملفين، ويمكن للقالب الابن إضافة Hooks ووظائفه الخاصة. لذلك لا تنسخ ملف functions.php الخاص بالأب كاملاً إلى الابن، لأن ذلك قد يؤدي إلى تكرار تعريف الدوال أو تشغيل Hooks مرتين.

إذا احتجت إلى إضافة وظيفة، استخدم أسماء دوال فريدة وبادئة خاصة بالمشروع، وتحقق من وجود الوظائف أو الإضافات التي تعتمد عليها. لا تستخدم Child Theme لإضافة منطق تجاري كبير أو تكاملات يجب أن تستمر بعد تغيير القالب؛ ضع الوظائف المستقلة في Plugin.

## حمّل Parent Stylesheet دون تكرار

بعض القوالب تسجل Stylesheet الأب بنفسها أو تستخدم Handles خاصة بها. افحص كود القالب الأب أولاً حتى لا تحمّل CSS مرتين. إذا كان الأب لا يسجل Stylesheet، يمكن استخدام نمط بسيط:

```php
<?php
add_action('wp_enqueue_scripts', 'acme_child_enqueue_styles', 20);

function acme_child_enqueue_styles(): void
{
    $parent_style = 'acme-parent-style';

    wp_enqueue_style(
        $parent_style,
        get_template_directory_uri() . '/style.css',
        [],
        wp_get_theme(get_template())->get('Version')
    );

    wp_enqueue_style(
        'acme-child-style',
        get_stylesheet_uri(),
        [$parent_style],
        wp_get_theme()->get('Version')
    );
}
```

يعيد `get_template_directory_uri()` مسار القالب الأب، بينما يعيد `get_stylesheet_uri()` ملف style.css للقالب النشط، أي Child Theme. إذا كان القالب الأب يحمّل ملفاته مسبقاً، عدّل المثال لتجنب تكرار التحميل أو استخدم Handle الأب الحقيقي كاعتماد.

تشرح [وثائق wp_enqueue_style()](https://developer.wordpress.org/reference/functions/wp_enqueue_style/) طريقة تسجيل ملفات CSS واعتمادياتها وترتيب تحميلها.

## استخدم Template Hierarchy لتحديد الملف الصحيح

عند زيارة صفحة، يحدد WordPress نوع الاستعلام ثم يبحث عن القالب الأكثر تحديداً قبل الرجوع إلى قالب عام. في القوالب الكلاسيكية يستخدم ملفات PHP مثل `single.php` و`page.php` و`archive.php`، بينما تستخدم Block Themes ملفات HTML مثل `single.html` و`archive.html` داخل مجلد templates.

مثال على صفحة مقال مفرد في Classic Theme:

```text
single-postname.php
single.php
singular.php
index.php
```

ومثال صفحة عنصر Custom Post Type:

```text
single-acme_course.php
single.php
singular.php
index.php
```

هذه أمثلة مختصرة على ترتيب البحث؛ يختلف التسلسل التفصيلي وفق نوع الاستعلام واسم المحتوى والتصنيفات. راجع [مرجع Template Hierarchy الرسمي](https://developer.wordpress.org/themes/templates/template-hierarchy/) قبل إنشاء Override.

## خصص Block Themes باستخدام theme.json

في Block Themes يمكن أن يحتوي Child Theme على `theme.json` لتعريف الألوان والخطوط والمسافات والأنماط العامة. لكن إعدادات المستخدم التي يحفظها عبر Site Editor قد تتقدم على إعدادات القالب، لذلك لا تفترض أن تعديل theme.json سيستبدل كل تخصيص محفوظ.

ترتيب الإعدادات مهم: إعدادات WordPress الافتراضية، ثم Theme، ثم Child Theme، ثم تخصيصات المستخدم. راجع [وثائق Global Settings and Styles](https://developer.wordpress.org/themes/core-concepts/global-settings-and-styles/) لفهم أولوية القيم.

| نوع التخصيص | المكان الأنسب |
|---|---|
| ألوان وخطوط عامة | theme.json |
| قالب صفحة أو أرشيف | templates |
| جزء Header أو Footer | parts |
| نمط قابل لإعادة الاستخدام | patterns |
| تخصيص مستخدم | Site Editor |
| منطق مستقل عن القالب | Plugin |

## لا تضع منطق الموقع في Theme

يجب أن يحتوي القالب على العرض والتنسيق، بينما تبقى أنواع المحتوى والتكاملات والمهام المجدولة في إضافات مستقلة عند الحاجة. بهذه الطريقة لا تفقد المحتوى أو الوظائف عند تغيير التصميم. راجع [إدارة إضافات WordPress](/blog/articles/wordpress-plugin-management.html) و[WP-Cron وجدولة المهام](/blog/articles/2026-12-20-wordpress-cron-scheduling-reliable-jobs.html) عند فصل الوظائف عن القالب.

إذا كان الموقع يستخدم شبكة Multisite، اختبر Child Theme في موقع فرعي قبل تعميمه على الشبكة، وراجع [دليل WordPress Multisite](/blog/articles/2026-12-20-wordpress-multisite-network-architecture-setup.html).

## اختبر التحديثات والتوافق قبل الإنتاج

أنشئ نسخة Staging، ثم فعّل Child Theme واختبر القوالب الأساسية والصفحات والأرشيف وWooCommerce إن كان مستخدماً. حدث Parent Theme في Staging وتأكد من أن تخصيصات Child Theme ما زالت تعمل، وراجع أخطاء PHP وConsole بعد كل تحديث.

| الاختبار | معيار القبول |
|---|---|
| Parent reference | Template يطابق اسم المجلد |
| Stylesheets | لا يوجد CSS مكرر أو مفقود |
| functions.php | لا توجد دوال مكررة أو Fatal Errors |
| Single/Archive | القوالب المناسبة تحمل |
| Block templates | ترتيب الأولوية مفهوم |
| theme.json | إعدادات المستخدم لا تفقد |
| Plugin separation | المنطق المستقل خارج Theme |
| Parent update | التخصيصات تبقى سليمة |

## قائمة تحقق قبل تفعيل Child Theme

| الفحص | معيار القبول |
|---|---|
| Backup | نسخة قابلة للاستعادة |
| Template header | اسم مجلد الأب صحيح |
| CSS | ترتيب التحميل واعتمادياته صحيحة |
| PHP | Hooks ودوال فريدة |
| Hierarchy | Override للملف المناسب فقط |
| Block Theme | theme.json وSite Editor مختبران |
| Plugin logic | الوظائف المستقلة في Plugin |
| Regression | التحديثات والصفحات الأساسية تعمل |

يمنح Child Theme طريقة آمنة لتخصيص قالب WordPress دون تعديل ملفات الأب، بشرط فهم Template Hierarchy وسلوك functions.php. افصل العرض عن منطق الموقع، واختبر التحديثات على Staging قبل نشر التغييرات.
