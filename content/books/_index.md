---
title: "مكتبة الكتب الرقمية"
description: "مكتبة عربية تضم كتباً عملية وموسوعات تخصصية في الذكاء الاصطناعي وPROMPTS والتصميم والتصوير والسينما وSEO وتطوير الويب."
seoTitle: "مكتبة الكتب الرقمية | الذكاء الاصطناعي وSEO وتطوير الويب"
seoDescription: "تصفح كتباً عربية عملية وموسوعات PROMPTS تخصصية في السينما والتصوير والتصميم والعمارة والذكاء الاصطناعي وSEO."
url: "/books/"
image: "/books/covers/book-cinema-prompts.svg"
image_alt: "غلاف موسوعة أوامر السينما وصناعة الأفلام — مكتبة Larache Web Dev"
image_width: 900
image_height: 1200
draft: false
---

<section class="books-hero" aria-labelledby="books-intro-title">
  <span class="kicker">Larache Web Dev · Digital Library</span>
  <h2 id="books-intro-title">معرفة عملية تساعدك على التعلم والإنجاز</h2>
  <p>تجمع المكتبة أدلة عربية في الذكاء الاصطناعي وتطوير الويب وتحسين البحث. صُممت الكتب لتشرح الفكرة بلغة واضحة، ثم تنقلها إلى أمثلة وتمارين وقوالب قابلة للتطبيق.</p>
  <p>تضم المكتبة ثلاث موسوعات PROMPTS تخصصية بصيغة PDF: السينما وصناعة الأفلام (24 صفحة)، والتصوير الفوتوغرافي (24 صفحة)، والتصميم والعمارة (23 صفحة)، بإجمالي 71 صفحة. يتكون كل كتاب من سبعة فصول تضم قوالب أوامر ذات معرفات ثابتة، وأمثلة وسيناريوهات تطبيقية، ومعاجم ومراجع مهنية.</p>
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
      <h2 id="books-catalog-title">الكتب المنشورة والإصدارات القادمة</h2>
      <p>افتح صفحة أي كتاب لمراجعة وصفه وفهرسه وفصوله وبيانات الإصدار، ثم اقرأ نسخة PDF أو نزّلها من صفحة الكتاب.</p>
    </div>
    <span class="books-catalog-count">{{ len (where .RegularPages "Draft" false) }} إصدار منشور</span>
  </div>
</section>
