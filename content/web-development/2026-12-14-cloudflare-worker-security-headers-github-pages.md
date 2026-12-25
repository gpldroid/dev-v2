---
date: "2026-11-09T18:00:00+00:00"
title: "إضافة ترويسات الأمان إلى GitHub Pages عبر Cloudflare Worker"
description: "طبّق ترويسات HTTP على موقع ثابت مستضاف في GitHub Pages عبر Worker، مع اختبار CSP وحدود النشر وخطة تراجع."
aliases:
  - "/blog/articles/2026-12-14-cloudflare-worker-security-headers-github-pages.html"
url: "/web-development/2026-12-14-cloudflare-worker-security-headers-github-pages/"
authors: ["عماد لمراني"]
categories: ["أمن المواقع والتطبيقات"]
tags: ["Cloudflare Workers", "GitHub Pages", "Security Headers", "CSP", "أمان المواقع", "أمن المواقع والتطبيقات"]
type: blog
draft: false
image_alt: "مقال: إضافة ترويسات الأمان إلى GitHub Pages عبر Cloudflare Worker"
---
 
## متى تحتاج إلى Worker؟
GitHub Pages لا يتيح التحكم الكامل في ترويسات استجابة الخادم مثل بيئة خادم مخصص. إذا كان النطاق يمر عبر Cloudflare، يمكن استخدام Worker على المسارات المناسبة لإضافة أو تعديل ترويسات الاستجابة. هذا حل وسيط؛ لا يعني أن كل خصائص الخادم أصبحت متاحة، ويجب اختباره مع CDN والموارد الخارجية.

## حدد الترويسات المطلوبة
ابدأ بتقييم الحاجة إلى:
- Strict-Transport-Security بعد التأكد من عمل HTTPS على كل النطاقات الفرعية المشمولة.
- X-Content-Type-Options: nosniff.
- Referrer-Policy بسياسة تناسب الروابط الخارجية.
- Permissions-Policy لتقليل صلاحيات المتصفح غير المستخدمة.
- Content-Security-Policy وفق مصادر السكريبتات والأنماط والصور والاتصالات الفعلية.

لا تنسخ CSP جاهزة؛ سياسة صارمة قد تمنع ملفات الموقع أو أدوات التحليل، وسياسة واسعة جداً لا تقدم حماية فعالة.

## ابنِ CSP تدريجياً
ابدأ بتسجيل الانتهاكات عبر Content-Security-Policy-Report-Only إن كان مسار الرصد متاحاً، ثم راجع الموارد التي يحتاجها الموقع فعلاً. تجنب unsafe-inline وunsafe-eval إلا عند وجود حاجة موثقة وخطة لإزالتها. استخدم nonce أو hashes عندما يناسب نمط التطبيق، ولا تضف نطاقات wildcard لمجرد تجاوز خطأ.

## نفذ Worker مع الحفاظ على الاستجابة
يجب أن يمرر Worker الطلب إلى الأصل، ثم يعدل Headers على نسخة من الاستجابة مع الحفاظ على status وbody والخصائص اللازمة. انتبه إلى الاستجابات غير HTML، والملفات المحملة، والتحويلات، والأخطاء. لا تضف CSP واحدة بصورة عمياء إلى ملفات JSON أو الصور أو كل النطاقات الفرعية.

## اختبر المسارات المهمة
اختبر الصفحة الرئيسية والمقالات وملفات CSS وJavaScript والصور ونماذج التواصل. افحص الترويسات عبر DevTools أو curl، وراجع Console لأي انتهاكات CSP. اختبر أيضاً الروابط الخارجية وأدوات التحليل والودجات قبل فرض السياسة. يمكن استخدام [اختبار الموقع قبل الإطلاق](/blog/articles/2026-12-14-website-launch-testing.html) و[أساسيات أمان المواقع](/blog/articles/2026-12-14-website-security-basics.html) كقائمة مراجعة مكملة.

## خطة تراجع واضحة
احتفظ بنسخة من Worker المنشور وإعدادات Route. ابدأ بوضع Report-Only أو بنطاق تجريبي إن أمكن، ثم انشر السياسة تدريجياً. إذا تعطلت وظائف مهمة، ارجع إلى الإصدار السابق أو أوقف Route مؤقتاً، وسجل سبب التراجع قبل إعادة المحاولة.

## مصادر وحدود الحل
راجع [Cloudflare Workers](https://developers.cloudflare.com/workers/) و[مثال ترويسات الأمان](https://developers.cloudflare.com/workers/examples/security-headers/) و[مرجع CSP من MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/CSP). الترويسات طبقة دفاع إضافية وليست بديلاً عن تحديث الاعتماديات والتحقق من المدخلات وتقليل صلاحيات التطبيق.
