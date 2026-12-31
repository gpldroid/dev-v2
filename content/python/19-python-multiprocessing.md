---
title: "Multiprocessing في Python: الاستفادة من المعالجات المتعددة للمهام الثقيلة"
description: "Multiprocessing في Python: الاستفادة من المعالجات المتعددة للمهام الثقيلة. التوازي عبر العمليات مع أمثلة عملية قابلة للتنفيذ وأخطاء شائعة ومراجع رسمية."
date: 2026-12-31
draft: false
url: "/python/19-python-multiprocessing/"
authors: ["عماد لمراني"]
author: "عماد لمراني"
categories: ["Python", "البرمجة", "دروس متقدمة"]
tags: ["Python", "بايثون", "برمجة متقدمة", "التوازي عبر العمليات"]
series: ["Python من الصفر إلى التطبيق"]
weight: 19
---

# Multiprocessing في Python: الاستفادة من المعالجات المتعددة للمهام الثقيلة

## 1. الفكرة ولماذا نحتاج إليها

Multiprocessing ينشئ عمليات مستقلة يمكن للنظام تشغيلها على أنوية متعددة. يناسب المهام الحسابية المستقلة عندما تبرر تكلفة إنشاء العمليات ونقل البيانات. ليس كل عمل أسرع عند تقسيمه؛ المهام الصغيرة قد تصبح أبطأ.

## 2. المفاهيم والآلية الأساسية

استخدم ProcessPoolExecutor لتوزيع الدوال على مجموعة عمليات. احمِ نقطة الدخول باستخدام `if __name__ == '__main__'`، خصوصاً على Windows وأنظمة spawn. يجب أن تكون الدوال والوسائط قابلة للتسلسل وفق منصة التشغيل.

## 3. التصميم والاستخدام الصحيح

العمليات لا تتشارك المتغيرات العادية كما تفعل Threads. تبادل البيانات يتم غالباً عبر serialization ووسائل IPC. مرر بيانات محدودة، ولا تستخدم Shared Memory إلا بعد إثبات أن النقل هو عنق الزجاجة.

## 4. تطبيق عملي خطوة بخطوة

ابدأ بالمثال التالي في ملف مستقل وشغله باستخدام إصدار Python مناسب. لاحظ أن المثال يركز على الفكرة الأساسية؛ في مشروع أكبر انقل الإعدادات والتعامل مع الأخطاء إلى وحدات منفصلة.

```python
undefined
```

## 5. الأخطاء الشائعة والتحقق

لا تفترض أن المثال التعليمي يغطي كل حالات الإنتاج. اختبر المدخلات الفارغة وغير المتوقعة، وحالات الفشل، وحدود الموارد. افصل منطق العمل عن واجهة الإدخال، ولا تخفِ الاستثناءات لمجرد استمرار البرنامج. عند إضافة اعتماد خارجي، ثبت إصداره واختبره في بيئة افتراضية. التوازي عبر العمليات يحتاج إلى قياس واختبار يناسب طبيعة التطبيق.

## 6. الخلاصة والمراجع

راجع [multiprocessing](https://docs.python.org/3/library/multiprocessing.html) و[ProcessPoolExecutor](https://docs.python.org/3/library/concurrent.futures.html#processpoolexecutor). قارن مع [Threads](/python/18-python-multithreading/). from concurrent.futures import ProcessPoolExecutor

def square(value):
    return value * value

def main():
    with ProcessPoolExecutor() as pool:
        print(list(pool.map(square, range(6))))

if __name__ == "__main__":
    main()

<!-- article-quality: no-educational-image-needed — الأمثلة البرمجية والشرح الإجرائي يقدمان القيمة التعليمية دون صورة زخرفية. -->
