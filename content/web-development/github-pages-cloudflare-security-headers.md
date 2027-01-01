---
date: "2026-11-26T18:00:00+00:00"
title: "إضافة ترويسات الأمان إلى موقع GitHub Pages عبر Cloudflare Worker"
description: "تعرف على دور Cloudflare Worker في إضافة ترويسات HTTP الأمنية إلى موقع GitHub Pages والتحقق منها."
aliases:
  - "/blog/articles/github-pages-cloudflare-security-headers.html"
url: "/web-development/github-pages-cloudflare-security-headers/"
authors: ["عماد لمراني"]
categories: ["web-security"]
images: ["/images/posts/github-pages-cloudflare-security-headers.webp"]
type: blog
draft: false
image_alt: "غلاف مقال: إضافة ترويسات الأمان إلى موقع GitHub Pages عبر Cloudflare Worker"
tags: ["application-api-security"]
---
<p>يمكنك إبقاء ملفات الموقع الثابتة على GitHub Pages، مع استخدام Cloudflare Worker أمام النطاق لإضافة ترويسات HTTP الأمنية إلى الاستجابات. هذا الفصل يجعل الاستضافة مسؤولة عن تقديم الملفات، بينما يتولى Worker طبقة المعالجة الأمنية.</p>
<h2>كيف يعمل المسار؟</h2>
<p>يمر الطلب من المتصفح إلى سجلات DNS المفعّلة عبر Cloudflare، ثم إلى Worker المرتبط بمسار النطاق، وبعدها يجلب Worker الاستجابة من أصل GitHub Pages ويضيف الترويسات قبل إعادتها إلى الزائر. لا يعني ذلك نقل الموقع إلى Cloudflare Pages.</p>
<h2>الترويسات الأساسية</h2>
<ul>
<li><strong>Content-Security-Policy:</strong> تحدد مصادر السكربتات والموارد المسموح بها. عند استخدام nonce يجب توليد قيمة لكل استجابة ومطابقتها مع وسوم السكربت.</li>
<li><strong>Strict-Transport-Security:</strong> يطلب استخدام HTTPS لفترة محددة. لا تضف <code>includeSubDomains</code> أو <code>preload</code> قبل التأكد من جاهزية جميع النطاقات الفرعية.</li>
<li><strong>X-Content-Type-Options: nosniff:</strong> يمنع المتصفح من تخمين نوع المحتوى.</li>
<li><strong>X-Frame-Options: DENY:</strong> يمنع تضمين الصفحة داخل إطار، ما لم تكن هناك حاجة موثقة لذلك.</li>
<li><strong>Referrer-Policy:</strong> تقلل المعلومات المرسلة في ترويسة Referer عند الانتقال بين المواقع.</li>
<li><strong>Permissions-Policy:</strong> تعطل واجهات المتصفح غير المطلوبة مثل الكاميرا والميكروفون والموقع الجغرافي.</li>
</ul>
<h2>خطوات التنفيذ الآمن</h2>
<ol>
<li>اجرد مصادر السكربتات والخطوط والصور والخدمات الخارجية التي تستخدمها الصفحات فعلياً.</li>
<li>ابدأ بسياسة CSP في وضع المراقبة إن كان ذلك متاحاً، ثم عالج الانتهاكات قبل فرض السياسة.</li>
<li>اختبر الصفحات التي تستخدم نماذج أو تحليلات أو إعلانات؛ فقد تتطلب هذه الخدمات مصادر محددة.</li>
<li>أضف الترويسات الثابتة في Worker أو في قاعدة Cloudflare مناسبة، وتجنب تعريف قيم متعارضة في أكثر من طبقة.</li>
<li>تحقق من الاستجابات الناجحة و404 وملفات CSS وJavaScript، وكذلك إعادة توجيه www إلى النطاق الأساسي.</li>
</ol>
<h2>أخطاء شائعة</h2>
<p>لا تنسخ سياسة CSP عامة من موقع آخر، ولا تسمح بكل مصادر HTTPS لمجرد تجاوز خطأ في Console. لا تفعّل HSTS الموسع قبل جرد النطاقات الفرعية، ولا تخلط بين Worker لترويسات الاستجابة وبين إعداد نشر Cloudflare Pages.</p>
<h2>قائمة تحقق بعد النشر</h2>
<ul>
<li>تظهر الترويسات المطلوبة على HTML وملفات الأصول وصفحات الخطأ.</li>
<li>تعمل السكربتات الخارجية الضرورية دون توسيع السياسة أكثر من اللازم.</li>
<li>لا تتأثر النماذج والتنقل والإعلانات والقياس.</li>
<li>تظل سجلات البريد وDNS غير المرتبطة بالويب خارج مسار Worker.</li>
<li>توجد طريقة واضحة للتراجع عن التغيير عند ظهور مشكلة.</li>
</ul>
<h2>الخلاصة</h2>
<p>ترويسات الأمان طبقة دفاع إضافية وليست بديلاً عن تحديث البرمجيات ومراجعة الصلاحيات وحماية الحسابات. نفّذها تدريجياً، اختبر أثرها على الموقع الحقيقي، ووثّق السياسة ومصادرها حتى يسهل صيانتها.</p>
<p><a href="/platform-cloudflare.html">تعرف على Cloudflare</a> · <a href="/blog/">مكتبة المقالات</a></p>
