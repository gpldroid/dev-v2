---
title: "Asyncio في Python: البرمجة غير المتزامنة باستخدام async وawait"
description: "Asyncio في Python: البرمجة غير المتزامنة باستخدام async وawait. التزامن التعاوني لمهام I/O مع أمثلة عملية قابلة للتنفيذ وأخطاء شائعة ومراجع رسمية."
date: 2026-12-31
draft: false
url: "/python/17-python-asyncio/"
authors: ["عماد لمراني"]
author: "عماد لمراني"
categories: ["programming"]
tags: ["python-development"]
series: ["Python من الصفر إلى التطبيق"]
weight: 17
---

# Asyncio في Python: البرمجة غير المتزامنة باستخدام async وawait

## 1. الفكرة ولماذا نحتاج إليها

عندما ينتظر البرنامج الشبكة أو قاعدة البيانات، يسمح asyncio بتقدم مهام أخرى ضمن event loop. يناسب خدمات الشبكة وجلب موارد متعددة، لكنه لا يجعل الحسابات الثقيلة أسرع تلقائياً.

## 2. المفاهيم والآلية الأساسية

الدالة المعرفة بـasync def تنتج coroutine عند استدعائها. يجب await لها أو جدولتها ضمن event loop. في برنامج مستقل يمكن استخدام asyncio.run كنقطة دخول واضحة.

## 3. التصميم والاستخدام الصحيح

أنشئ Tasks للمهام التي تريد تقدمها معاً، وانتظرها باستخدام gather. ضع مهلاً زمنية، وتعامل مع الإلغاء ونفذ التنظيف في finally. استدعاء مكتبة متزامنة داخل coroutine قد يحجب event loop؛ استخدم مكتبة async أو انقل العمل إلى thread عند الحاجة.


| الجانب | الاستخدام | ما ينبغي الانتباه إليه |
|---|---|---|
| المفهوم الأساسي | تطبيق الفكرة في وحدة مستقلة | وضوح المسؤولية |
| حدود الاستخدام | اختيار الأداة وفق طبيعة المهمة | لا تفترض أنها الحل لكل حالة |
| التحقق | اختبار النجاح والفشل | راقب الأثر على بقية التطبيق |

## 4. تطبيق عملي خطوة بخطوة

ابدأ بالمثال التالي في ملف مستقل وشغله باستخدام إصدار Python مناسب. لاحظ أن المثال يركز على الفكرة الأساسية؛ في مشروع أكبر انقل الإعدادات والتعامل مع الأخطاء إلى وحدات منفصلة.

```python
import asyncio

async def fetch_label(label, delay):
    await asyncio.sleep(delay)
    return label

async def main():
    tasks = [asyncio.create_task(fetch_label("A", 1)),
             asyncio.create_task(fetch_label("B", 1))]
    print(await asyncio.gather(*tasks))

asyncio.run(main())
```

## 5. الأخطاء الشائعة والتحقق

لا تفترض أن المثال التعليمي يغطي كل حالات الإنتاج. اختبر المدخلات الفارغة وغير المتوقعة، وحالات الفشل، وحدود الموارد. افصل منطق العمل عن واجهة الإدخال، ولا تخفِ الاستثناءات لمجرد استمرار البرنامج. عند إضافة اعتماد خارجي، ثبت إصداره واختبره في بيئة افتراضية. التزامن التعاوني لمهام I/O يحتاج إلى قياس واختبار يناسب طبيعة التطبيق.

## 6. الخلاصة والمراجع

راجع [asyncio](https://docs.python.org/3/library/asyncio.html) و[Coroutines and Tasks](https://docs.python.org/3/library/asyncio-task.html). قارن مع [Threads](/python/18-python-multithreading/).



لربط هذا الموضوع ببقية المسار، راجع [الدوال والوحدات](/python/06-python-functions-modules/)، و[الملفات وJSON والاستثناءات](/python/07-python-files-json-errors/)، و[البرمجة كائنية التوجه](/python/08-python-oop/).

<!-- article-quality: no-educational-image-needed — الأمثلة البرمجية والشرح الإجرائي يقدمان القيمة التعليمية دون صورة زخرفية. -->
