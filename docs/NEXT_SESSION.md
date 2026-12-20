# متابعة العمل — Larache Web Dev

آخر تحديث: 2026-12-20
المستودع: https://github.com/gpldroid/dev-v2
الفرع الأساسي: main
آخر commit: 7395186065114f7b5ed94e9d3868310006f25d62
الموقع: https://larache.xyz/

## الحالة الحالية

- 123 مقالاً على main في ثمانية محاور.
- دفعة جديدة من ثلاثة مقالات قيد المراجعة في فرع `content/ga4-debugview-woocommerce-shipping-wordpress-roles-v2`؛ لا تُعد منشورة قبل الدمج والنشر.
- PR #196 دمج لإصلاح smoke-test shell syntax بعد نشر PR #194؛ Site Quality على main ناجح، وHugo deployment وsmoke tests وLighthouse على main نجحت بعد PR #196.
- PR #194 أضاف INP وLCP وCLS؛ Site Quality وHugo وLighthouse نجحت على PR.
- بعد الدمج: Site Quality نجح؛ GitHub Pages build/deploy قيد التحقق في run 50557302907.
- آخر Lighthouse حي بعد PR #196: الهاتف 86، الحاسوب 99، والوصول وSEO وأفضل الممارسات 100؛ الهاتف LCP 3.4s وTBT 190ms، الحاسوب LCP 1.0s وTBT 0ms.
- يجري تجهيز PR جديد من main الحالي لإضافة اختبارات النشر الحي لمقالات PR #192 إلى اختبارات ما بعد النشر.

## Google Search Console

- الخاصية: sc-domain:larache.xyz.
- آخر حالة معروفة: sitemap.php القديمة فقط؛ يلزم إرسال https://larache.xyz/sitemap.xml يدوياً.
- Google لم يتعرف على المقالات الستة من PR #190 وPR #192 عند آخر URL Inspection.
- لا تدّعِ الفهرسة قبل أن تؤكدها Search Console.

## أولويات المحتوى

الأعداد الحالية:
- أدوات المطورين: 12 من 20.
- SEO: 15 من 20.
- البنية التحتية: 17 من 20.
- التجارة الإلكترونية: 12 من 20.
- إدارة المحتوى: 14 من 20.
- التحليلات وقياس الأداء: 9 من 20.

دفعة جديدة في فرع المراجعة (تضيف مقالاً لكل من التحليلات والتجارة الإلكترونية وإدارة المحتوى): GA4 DebugView، WooCommerce Shipping Zones، WordPress Roles/Capabilities. بعد دمجها يصبح الإجمالي 126.

الدفعة التالية المقترحة تتناول نوايا بحث غير مغطاة في المحاور الأقل:
1. GA4 DebugView والتحقق من الأحداث قبل النشر.
2. WooCommerce Shipping Zones وأسعار الشحن والحد المجاني.
3. WordPress Roles وCapabilities وتوزيع صلاحيات المحررين.

افحص ملفات المقالات ومتنها قبل الكتابة لتجنب التكرار، وحدث الجرد بعد إضافة المقالات الثلاثة.

## قواعد التنفيذ

1. فرع مستقل لكل دفعة من 3–5 مقالات.
2. لا تعدّل روابط المقالات المنشورة.
3. لكل مقال Front Matter صحيح، مثال عملي، جدول مفيد، ثلاث روابط داخلية متى توفرت ومراجع رسمية.
4. حدّث CHANGELOG وWORKLOG وARTICLE_INVENTORY وARTICLE_CATEGORY_MAPPING وCONTENT_ROADMAP.
5. شغّل Site Quality وHugo build وtaxonomy/archive validator وSEO وJSON-LD وAccessibility وLighthouse.
6. لا تدمج قبل نجاح الفحوص.
7. بعد الدمج، تحقق من النشر الحي وSitemap ومسارات المقالات.
8. لا تخلط بين نجاح HTTP وفهرسة Google.

## مراجع

- [PR #194](https://github.com/gpldroid/dev-v2/pull/194)
- [Site Quality بعد الدمج](https://github.com/gpldroid/dev-v2/actions/runs/50557302854)
- [Hugo build والنشر بعد الدمج](https://github.com/gpldroid/dev-v2/actions/runs/50557302907)
- [Project Status](PROJECT_STATUS.md)
- [Content Roadmap](CONTENT_ROADMAP.md)
