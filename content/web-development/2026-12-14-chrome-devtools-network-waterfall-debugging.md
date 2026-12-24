---
date: "2026-11-09T09:00:00+00:00"
title: "تحليل Network Waterfall في Chrome DevTools لتشخيص بطء الموقع"
description: "استخدم لوحة Network لتحديد الطلبات البطيئة والموارد المتكررة وأخطاء التحميل قبل تعديل الكود أو إعدادات التخزين المؤقت."
aliases:
  - "/blog/articles/2026-12-14-chrome-devtools-network-waterfall-debugging.html"
url: "/web-development/2026-12-14-chrome-devtools-network-waterfall-debugging/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["Chrome DevTools", "Network Waterfall", "تشخيص الأداء", "HTTP", "Frontend", "أدوات المطورين"]
type: blog
draft: false
image_alt: "مقال: تحليل Network Waterfall في Chrome DevTools لتشخيص بطء الموقع"
---
 
## ابدأ بقياس قابل للتكرار
افتح نافذة خاصة أو ملف متصفح نظيفاً، ثم افتح DevTools واختر Network. فعّل Disable cache أثناء فتح DevTools إذا كنت تريد قياس تحميل بارد، وسجل ما إذا كان الاختبار على شبكة محاكاة أو اتصال فعلي. لا تقارن نتيجتين بإعدادين مختلفين دون توثيق ذلك.

## اقرأ الأعمدة الأساسية
يعرض Name المورد، وStatus نتيجة الطلب، وType نوعه، وInitiator ما الذي بدأ الطلب، وSize حجم البيانات، وTime المدة الإجمالية. مخطط Waterfall يوضح تداخل الطلبات ومراحلها. مرر المؤشر فوق الشريط لقراءة التفاصيل بدلاً من افتراض أن طول الشريط يمثل وقت التنزيل فقط.

## ميز بين مراحل الطلب
افحص Queueing وStalled وDNS وInitial connection وSSL وWaiting (TTFB) وContent Download. ارتفاع TTFB قد يشير إلى زمن استجابة الخادم أو طبقة وسيطة، بينما بطء التنزيل قد يرتبط بحجم المورد أو الشبكة. كثرة الطلبات المتسلسلة قد تؤخر العرض حتى لو كان كل طلب سريعاً منفرداً.

## ابحث عن الأسباب الشائعة
- صور كبيرة أو غير مضغوطة.
- ملفات JavaScript تمنع العرض أو تحمل شيفرات غير مستخدمة.
- خطوط خارجية كثيرة أو أوزان غير لازمة.
- طلبات تعيد التوجيه قبل الوصول إلى المورد.
- موارد 404 أو أخطاء CORS.
- غياب Cache-Control مناسب للملفات الثابتة.

افحص Initiator لتعرف من أطلق الطلب، ثم افتح Headers وPreview وTiming. لا تحذف مورداً قبل التأكد من أنه غير مطلوب لوظيفة الصفحة.

## اختبر التخزين المؤقت
قارن الطلب الأول بالطلب التالي، وراجع Cache-Control وAge ورؤوس CDN عند وجودها. إذا كان الموقع يستخدم Cloudflare، راجع [ضبط قواعد Cache](/blog/articles/cloudflare-cache-rules-practical.html) ولا تطبق تخزيناً عاماً على صفحات الحساب أو السلة أو البيانات الشخصية.

## حول الملاحظة إلى إصلاح قابل للقياس
اختر أكبر سبب مثبت، غيّر عاملاً واحداً، ثم أعد القياس بالإعدادات نفسها. احتفظ بلقطة أو تقرير قبل وبعد، واختبر الهاتف أيضاً. استخدم [قائمة أداء الموقع](/blog/articles/2026-12-14-website-performance-checklist.html) وراجع [مؤشرات Core Web Vitals](https://web.dev/articles/vitals) لفصل تجربة التحميل عن أرقام لوحة Network.

## توثيق رسمي
مرجع [Chrome DevTools Network](https://developer.chrome.com/docs/devtools/network/) يشرح الأعمدة والتصفية والتوقيتات. لا تستنتج أداء كل الزوار من جلسة محلية واحدة؛ اجمع القياس المخبري مع بيانات الاستخدام الميداني عندما تكون متاحة.
