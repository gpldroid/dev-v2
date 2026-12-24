---
title: "مصغّر JavaScript"
date: "2026-12-11T22:44:55Z"
description: "صغّر JavaScript باستخدام Terser أو حوّله إلى تنسيق مقروء باستخدام Prettier، ثم اختبر الناتج قبل نشره."
tool: "javascript-minifier"
category: "developer"
category_label: "أدوات المطور"
icon: "fa-code"
weight: 9
draft: false
build:
  list: always
images: ["/images/tools/javascript-minifier.svg"]
image_alt: "غلاف مصغّر JavaScript من Larache Web Dev"
image_width: 1200
image_height: 630
---
يوفر هذا المحوّل عمليتين مختلفتين: تصغير JavaScript لتقليل حجم النص، أو تنسيقه لسهولة القراءة. اختر العملية المناسبة ولا تستبدل ملف المصدر قبل اختبار السلوك.

<div class="tool-workspace" id="toolApp" data-tool="javascript-minifier"><div class="tool-loading">جارٍ تجهيز الأداة...</div></div>

يعتمد التصغير على Terser، بينما يعتمد التنسيق على Prettier. التصغير ليس بديلاً عن ضغط Brotli أو Gzip، ولا يحمي الشيفرة من القراءة أو استخراج الأسرار.