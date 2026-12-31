---
title: "Properties وDescriptors في Python: التحكم المتقدم في خصائص الكائنات"
description: "Properties وDescriptors في Python: التحكم المتقدم في خصائص الكائنات مع شرح عملي وأمثلة Python قابلة للتنفيذ وأخطاء شائعة ومراجع رسمية."
date: 2026-12-31
draft: false
url: "/python/29-python-properties-descriptors/"
authors: ["عماد لمراني"]
author: "عماد لمراني"
categories: ["Python", "البرمجة", "دروس احترافية"]
tags: ["Python", "بايثون", "properties descriptors", "برمجة احترافية"]
series: ["Python من الصفر إلى التطبيق"]
weight: 29
---

# Properties وDescriptors في Python: التحكم المتقدم في خصائص الكائنات

## 1. مدخل إلى الموضوع

Properties وDescriptors في Python: التحكم المتقدم في خصائص الكائنات. لا يكفي حفظ أسماء الأدوات؛ الأهم فهم المشكلة التي تحلها وحدودها والأثر الذي تتركه في تصميم البرنامج. يركز هذا الدرس على قرارات عملية قابلة للنقل إلى مشروع حقيقي.

## 2. المفاهيم والآلية الأساسية

property تربط getter وsetter وdeleter وتناسب التحقق المحلي. Descriptor مخصص يطبق __get__ أو __set__ أو __delete__ لإعادة استخدام سلوك إدارة السمات.

| الجانب | الاعتبار |
|---|---|
| الهدف | معالجة مشكلة محددة بوضوح |
| التصميم | فصل المسؤوليات وتحديد العقد |
| الجودة | اختبار الحالات العادية والحدية |
| التشغيل | قياس السلوك ومراقبة الفشل |

## 3. مثال تطبيقي قابل للتنفيذ

جرّب المثال في ملف مستقل، ثم غيّر المدخلات عمداً ولاحظ طريقة استجابة البرنامج.

~~~python
class Product:
    def __init__(self, price): self.price = price
    @property
    def price(self): return self._price
    @price.setter
    def price(self, value):
        if value < 0: raise ValueError("negative price")
        self._price = float(value)
p = Product(12); p.price = 15
print(p.price)
~~~

## 4. التطبيق في مشروع حقيقي

استخدم property لحماية invariant داخل صنف واحد. عندما يتكرر التحقق، أنشئ Descriptor يخزن القيمة في اسم داخلي مستقل، واختبر القراءة والكتابة.

للتوسع في السياق نفسه، اقرأ [Decorators](/python/11-python-decorators/)، و[المشروع السابق](/python/25-python-integrated-project/)، و[OOP](/python/08-python-oop/).

## 5. الأخطاء الشائعة واعتبارات الجودة

لا تعتمد على المثال المختصر بوصفه نظام إنتاج متكاملاً. تحقق من صحة المدخلات، وحدد حدود الموارد، واختبر حالات الفشل، ولا تخفِ الاستثناءات لمجرد استمرار البرنامج. راجع توافق الأمثلة مع إصدار Python والمكتبة المستخدمة.

## 6. الخلاصة والمراجع

حوّل المفهوم إلى ممارسة صغيرة، ثم اختبره قبل إدخاله إلى التطبيق. اكتب الكود بحيث يستطيع مطور آخر فهم سبب اختيارك، وحدد ما هو تعليمي وما يحتاج إلى إعداد إنتاجي. للمراجعة: [التوثيق الرسمي](https://docs.python.org/3/howto/descriptor.html)، و[مرجع متخصص](https://docs.python.org/3/reference/datamodel.html#implementing-descriptors).

<!-- article-quality: no-educational-image-needed — الجداول والأمثلة البرمجية والنص الإجرائي هي الوسيلة التعليمية الأنسب لهذا الموضوع. -->
