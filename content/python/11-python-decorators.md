---
title: "Decorators في Python: بناء الدوال القابلة للتوسعة دون تعديل الكود الأصلي"
description: "Decorators في Python: بناء الدوال القابلة للتوسعة دون تعديل الكود الأصلي. الدوال القابلة للتوسعة مع أمثلة عملية قابلة للتنفيذ وأخطاء شائعة ومراجع رسمية."
date: 2026-12-31
draft: false
url: "/python/11-python-decorators/"
authors: ["عماد لمراني"]
author: "عماد لمراني"
categories: ["Python", "البرمجة", "دروس متقدمة"]
tags: ["Python", "بايثون", "برمجة متقدمة", "الدوال القابلة للتوسعة"]
series: ["Python من الصفر إلى التطبيق"]
weight: 11
---

# Decorators في Python: بناء الدوال القابلة للتوسعة دون تعديل الكود الأصلي

## 1. الفكرة ولماذا نحتاج إليها

Decorator دالة تستقبل دالة أخرى وتعيد بديلاً عنها يضيف سلوكاً مثل التسجيل أو قياس الزمن أو التحقق. يتيح ذلك فصل السلوك الجانبي المتكرر عن منطق العمل، بدلاً من نسخه داخل كل دالة.

## 2. المفاهيم والآلية الأساسية

الزخرفة `@decorate` مكافئة لكتابة `func = decorate(func)`. غالباً يستخدم الغلاف closure للاحتفاظ بالدالة الأصلية. يجب أن يمرر `*args` و`**kwargs` ويعيد نتيجة الدالة، وإلا فقد يغير واجهتها وسلوكها دون قصد.

## 3. التصميم والاستخدام الصحيح

استخدم `functools.wraps` للحفاظ على اسم الدالة ووصفها وبياناتها الوصفية. وعندما يحتاج Decorator إلى إعداد مثل عدد مرات التكرار، أضف دالة خارجية تعيد Decorator داخلياً.

## 4. تطبيق عملي خطوة بخطوة

ابدأ بالمثال التالي في ملف مستقل وشغله باستخدام إصدار Python مناسب. لاحظ أن المثال يركز على الفكرة الأساسية؛ في مشروع أكبر انقل الإعدادات والتعامل مع الأخطاء إلى وحدات منفصلة.

```python
undefined
```

## 5. الأخطاء الشائعة والتحقق

لا تفترض أن المثال التعليمي يغطي كل حالات الإنتاج. اختبر المدخلات الفارغة وغير المتوقعة، وحالات الفشل، وحدود الموارد. افصل منطق العمل عن واجهة الإدخال، ولا تخفِ الاستثناءات لمجرد استمرار البرنامج. عند إضافة اعتماد خارجي، ثبت إصداره واختبره في بيئة افتراضية. الدوال القابلة للتوسعة يحتاج إلى قياس واختبار يناسب طبيعة التطبيق.

## 6. الخلاصة والمراجع

راجع [تعريف الدوال](https://docs.python.org/3/tutorial/controlflow.html#defining-functions) و[functools.wraps](https://docs.python.org/3/library/functools.html#functools.wraps). انظر أيضاً [الدوال والوحدات](/python/06-python-functions-modules/). from functools import wraps
from time import perf_counter

def timed(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            print(f"{func.__name__}: {perf_counter() - start:.4f}s")
    return wrapper

@timed
def total(n):
    return sum(range(n))

print(total(100_000))

<!-- article-quality: no-educational-image-needed — الأمثلة البرمجية والشرح الإجرائي يقدمان القيمة التعليمية دون صورة زخرفية. -->
