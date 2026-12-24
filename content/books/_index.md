---
title: "مكتبة الكتب الرقمية"
description: "مكتبة عربية تضم كتباً عملية في الذكاء الاصطناعي وSEO وتطوير الويب، مع فهارس وفصول وأمثلة ومصادر."
seoTitle: "مكتبة الكتب الرقمية | الذكاء الاصطناعي وSEO وتطوير الويب"
seoDescription: "تصفح كتباً عربية عملية في الذكاء الاصطناعي وهندسة الأوامر PROMPTS وتحسين محركات البحث وتطوير الويب."
url: "/books/"
draft: false
---

<section class="books-hero" aria-labelledby="books-intro-title">
  <span class="kicker">Larache Web Dev · Digital Library</span>
  <h2 id="books-intro-title">معرفة عملية تساعدك على التعلم والإنجاز</h2>
  <p>تجمع المكتبة أدلة عربية في الذكاء الاصطناعي وتطوير الويب وتحسين البحث. صُممت الكتب لتشرح الفكرة بلغة واضحة، ثم تنقلها إلى أمثلة وتمارين وقوالب قابلة للتطبيق.</p>
  <p>تضم المكتبة كتباً مرجعية عامة، وتُضاف إليها موسوعات PROMPTS التخصصية بصيغة PDF. تبدأ الدفعة الأولى بالسينما والتصوير الفوتوغرافي والتصميم والعمارة.</p>
  <div class="books-hero-points" aria-label="مميزات المكتبة">
    <span>محتوى عربي واضح</span>
    <span>أمثلة وتمارين عملية</span>
    <span>مراجع ومصادر قابلة للتحقق</span>
  </div>
</section>

<section class="books-catalog-section" aria-labelledby="books-catalog-title">
  <div class="books-section-heading">
    <div>
      <span class="kicker">تصفح الإصدارات</span>
      <h2 id="books-catalog-title">الكتب المتاحة وقيد الإعداد</h2>
      <p>افتح صفحة أي كتاب لمراجعة وصفه وفهرسه وفصوله وبيانات الإصدار. لا تُفعّل روابط PDF للكتب التخصصية إلا بعد نجاح التوليد والتحقق.</p>
    </div>
    <span class="books-catalog-count">{{ len (where .RegularPages "Draft" false) }} إصدار منشور</span>
  </div>
</section>
