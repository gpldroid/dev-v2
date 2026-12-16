---
title: "مكتبة الكتب الرقمية"
description: "إصدارات تعليمية عربية عملية في تطوير الويب والتقنيات الرقمية وتحسين الظهور في البحث."
seoTitle: "مكتبة الكتب الرقمية | Larache Web Dev"
seoDescription: "تصفح الكتب الرقمية والأدلة العملية من Larache Web Dev، وابحث حسب الموضوع، وراجع تفاصيل كل إصدار وحقوقه."
url: "/books/"
draft: false
---

<section class="books-hero" aria-labelledby="books-intro-title">
  <span class="kicker">Larache Web Dev · Digital Library</span>
  <h2 id="books-intro-title">معرفة تقنية منظمة، من الفكرة إلى التطبيق</h2>
  <p>مكتبة عربية متخصصة تجمع الكتب الأصلية والأدلة العملية في تطوير الويب، وتحسين محركات البحث، وتجارب البحث التوليدي. صُممت الإصدارات لتكون مرجعاً واضحاً قابلاً للتطبيق والتحديث.</p>
  <p>يتوفر حالياً الكتاب الأول من سلسلة SEO وGEO بصيغة قراءة على الويب ونسخة PDF قابلة للتنزيل.</p>
  <div class="books-hero-points" aria-label="مميزات المكتبة">
    <span>محتوى عربي متخصص</span>
    <span>تمارين وقوائم تحقق</span>
    <span>مراجع ومصادر موثقة</span>
  </div>
</section>

<section class="books-catalog-section" aria-labelledby="books-catalog-title">
  <div class="books-section-heading">
    <div>
      <span class="kicker">تصفح الإصدارات</span>
      <h2 id="books-catalog-title">الكتب المتاحة</h2>
      <p>ابحث في العناوين والموضوعات، وافتح صفحة أي كتاب لمراجعة الفهرس والفصول وبيانات الإصدار.</p>
    </div>
    <span class="books-catalog-count">{{ len (where .RegularPages "Draft" false) }} إصدار متاح</span>
  </div>
</section>
