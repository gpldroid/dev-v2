---
title: "عارض PDF مباشر"
description: "افتح ملف PDF من رابط محدد مسبقاً مباشرة داخل المتصفح دون اختيار ملف أو رفعه من جهازك."
tool: "pdf-viewer"
category: "developer"
category_label: "Developer"
icon: "fa-file-pdf"
weight: 18
draft: false
build:
  list: always
---
افتح ملف PDF المحدد في إعدادات الأداة مباشرة داخل الصفحة. لا يوجد حقل رفع ملفات ولا تتم قراءة ملفات من جهازك.

<div class="tool-workspace" id="toolApp" data-tool="pdf-viewer"><div class="tool-loading">جارٍ تجهيز عارض PDF…</div></div>

**تغيير الملف:** افتح `assets/js/tools.js` وابحث عن الثابت `PDF_URL` داخل معالج `pdf-viewer`، ثم استبدل المسار برابط PDF مباشر. يجب أن يعيد الخادم ملف PDF نفسه مع نوع محتوى مناسب `application/pdf`. إذا كان الملف على نطاق خارجي، فتحقق من سياسات الوصول والتضمين لدى ذلك الخادم.
