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
  render: always
  list: always
---
اضغط زر «قراءة الكتاب» لفتح ملف PDF المحدد داخل قارئ PDF.js في الصفحة. لا يوجد حقل رفع ملفات ولا تتم قراءة ملفات من جهازك. يدعم القارئ التنقل بين الصفحات والتكبير والتصغير.

<div class="tool-workspace" id="toolApp" data-tool="pdf-viewer"><div class="tool-loading">جارٍ تجهيز عارض PDF…</div></div>

**تغيير الملف:** افتح `assets/js/tools.js` وابحث عن الثابت `PDF_URL` داخل معالج `pdf-viewer`، ثم استبدل المسار برابط PDF مباشر أو بمسار محلي يبدأ بـ `/`. يجب أن يعيد الخادم ملف PDF نفسه مع نوع محتوى مناسب `application/pdf`. يعتمد القارئ على PDF.js ويحتاج الملف الخارجي إلى السماح بطلبات CORS من نطاق الموقع. عند فشل التحميل تظهر رسالة توضح السبب المحتمل.
