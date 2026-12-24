---
date: "2026-12-21T00:15:00+00:00"
title: "GitHub Actions OIDC: نشر آمن دون مفاتيح وصول طويلة الأجل"
description: "تعرف إلى OpenID Connect في GitHub Actions، وصلاحية id-token، وشروط الثقة، وكيف تقلل أسرار النشر الثابتة."
aliases:
  - "/blog/articles/2026-12-21-github-actions-oidc-keyless-deployments.html"
url: "/web-development/2026-12-21-github-actions-oidc-keyless-deployments/"
authors: ["عماد لمراني"]
categories: ["الاستضافة والنطاقات والبنية التحتية"]
tags: ["GitHub Actions", "OIDC", "OpenID Connect", "CI/CD", "أمن النشر", "Workload Identity", "الاستضافة والنطاقات والبنية التحتية"]
type: blog
draft: false
image_alt: "مخطط تدفق مصادقة GitHub Actions عبر OpenID Connect"
---

تحتاج مهام CI/CD إلى إثبات هويتها أمام مزود الاستضافة أو السحابة حتى تتمكن من رفع الملفات أو نشر التطبيق. الطريقة الشائعة قديماً هي تخزين مفتاح وصول طويل الأجل داخل Secrets ثم تمريره إلى كل تشغيل. إذا تسرب المفتاح فقد يظل صالحاً إلى أن يُلغى أو تنتهي صلاحيته.

يسمح OpenID Connect (OIDC) لـ GitHub Actions بطلب رمز هوية قصير العمر من GitHub، ثم تبادل هذا الرمز لدى مزود يدعم الثقة الاتحادية. لا يلغي ذلك الحاجة إلى إدارة الصلاحيات، لكنه يقلل الاعتماد على مفاتيح ثابتة مخزنة في المستودع.

## كيف يعمل تدفق OIDC؟

يبدأ Workflow بطلب رمز هوية من GitHub بعد منحه صلاحية id-token المناسبة. يحتوي الرمز على claims تصف سياق التشغيل، مثل المستودع والفرع أو بيئة النشر. يتحقق مزود الخدمة من توقيع الرمز والجهة المصدرة والجمهور والـ claims التي حددتها سياسة الثقة، ثم يصدر بيانات اعتماد قصيرة العمر.

| المرحلة | ما يحدث | نقطة التحقق |
|---|---|---|
| Workflow | يبدأ التشغيل وفق حدث محدد | هل الحدث والفرع موثوقان؟ |
| GitHub OIDC | يصدر رمز هوية | هل الصلاحية مطلوبة ومحدودة؟ |
| Trust Policy | يطابق claims مع السياسة | هل المستودع والبيئة والجمهور مطابقون؟ |
| Token Exchange | يصدر اعتماداً مؤقتاً | هل النطاق والصلاحيات محدودان؟ |
| Deploy | ينفذ النشر | هل يقتصر على الهدف المطلوب؟ |

## اضبط صلاحيات Workflow بأقل نطاق

لا تمنح id-token: write على مستوى كل المستودع دون حاجة. الأفضل تعريف الصلاحيات في المهمة التي تنفذ النشر فقط، ومنح contents: read عند الحاجة إلى قراءة الملفات. الصلاحية write هنا تسمح بطلب رمز OIDC؛ ولا تعني وحدها أن المهمة تملك صلاحية تعديل حساب السحابة، فذلك تحدده سياسة الثقة لدى المزود.

مثال مبسط لتحديد الصلاحيات:

~~~yaml
permissions:
  contents: read

jobs:
  deploy:
    permissions:
      contents: read
      id-token: write
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Authenticate with cloud provider
        run: echo "Use the provider's official OIDC login action here"
~~~

هذا المثال يوضح موضع الصلاحية فقط؛ استبدل خطوة المصادقة بإجراء المزود الرسمي، وثبت إصدار الإجراء إلى SHA موثوق بعد مراجعة تحديثاته. لا تستخدم echo لطباعة الرمز الحقيقي ولا تمرره إلى مخرجات السجل.

## اكتب سياسة ثقة دقيقة

تختلف أسماء claims وطريقة إعدادها بين مزودي الخدمات. عموماً، لا تكتفِ بقبول أي رمز صادر عن GitHub. قيد الثقة بالمستودع المتوقع، والفرع أو بيئة النشر، والجمهور الذي يتوقعه المزود. إذا كانت بيئة الإنتاج محمية بموافقات، اربط السياسة ببيئة GitHub Actions بدلاً من السماح لكل فرع.

| إعداد الثقة | اختيار ضعيف | اختيار أفضل |
|---|---|---|
| المستودع | أي مستودع من المالك | مستودع محدد |
| الفرع | كل الفروع | فرع الإنتاج أو بيئة محمية |
| الجمهور | قيمة عامة غير مدروسة | القيمة التي يتطلبها المزود |
| الصلاحية | دور إداري كامل | دور نشر محدود |
| مدة الاعتماد | مفتاح دائم | اعتماد مؤقت قصير العمر |

## متى لا يكون OIDC خياراً متاحاً؟

يجب أن يدعم مزود الخدمة الثقة الاتحادية مع GitHub Actions، وأن تسمح خطة الخدمة وإعدادات الحساب بذلك. إذا لم يدعم المزود OIDC، استخدم بديلاً مدروساً مثل رمز محدود الصلاحيات وقصير العمر إن كان متاحاً، مع تدويره وإبطاله ومراقبة استخدامه. لا تفترض أن كل لوحة استضافة توفر هذا التكامل.

راجع [إدارة أسرار الموقع وتدوير مفاتيح API](/blog/articles/website-secrets-api-key-rotation.html) لتقليل أثر بيانات الاعتماد التي لا يمكن الاستغناء عنها، و[بوابة جودة Hugo في GitHub Actions](/blog/articles/2026-12-14-github-actions-hugo-quality-gates.html) لفصل التحقق عن النشر. إذا كنت تنشر موقعاً ثابتاً، راجع أيضاً [نشر المواقع الثابتة عبر GitHub Pages](/blog/articles/github-pages-static-site-deployment.html) لفهم مسار البناء والنشر.

## قائمة مراجعة قبل التحويل

1. تأكد من دعم OIDC لدى مزود النشر.
2. حدد claims المطلوبة واكتب سياسة ثقة لا تقبل مستودعات أو فروعاً غير لازمة.
3. امنح id-token: write للمهمة التي تحتاجه فقط.
4. قلل صلاحيات دور النشر إلى الملفات أو الموارد المطلوبة.
5. اختبر رفض رمز من فرع غير موثوق أو مستودع مختلف.
6. راجع السجلات وتأكد من عدم طباعة الرمز أو بيانات الاعتماد المؤقتة.

**الخلاصة:** OIDC يقلل الأسرار طويلة العمر، لكنه ليس تفويضاً مفتوحاً. الحماية الحقيقية تأتي من سياسة ثقة ضيقة وصلاحيات محدودة ومراجعة عملية النشر.

## مصادر موثوقة

- [GitHub Docs — OpenID Connect](https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/about-security-hardening-with-openid-connect) — شرح المصادقة الاتحادية وسياق الرموز.
- [GitHub Docs — Configuring OpenID Connect in cloud providers](https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/configuring-openid-connect-in-cloud-providers) — إعداد مزودي الخدمات وسياسات الثقة.
- [OpenID Foundation — OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html) — مواصفة طبقة الهوية فوق OAuth 2.0.

**المفاهيم الدلالية:** GitHub Actions OIDC، OpenID Connect، keyless deployment، id-token write، trust policy، workload identity، CI/CD security.
