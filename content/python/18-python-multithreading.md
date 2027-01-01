---
title: "Multithreading في Python: تنفيذ المهام المتزامنة باستخدام Threads"
description: "Multithreading في Python: تنفيذ المهام المتزامنة باستخدام Threads. الخيوط ومشاركة الذاكرة مع أمثلة عملية قابلة للتنفيذ وأخطاء شائعة ومراجع رسمية."
date: 2026-12-31
draft: false
url: "/python/18-python-multithreading/"
authors: ["عماد لمراني"]
author: "عماد لمراني"
categories: ["programming"]
tags: ["python-development"]
series: ["Python من الصفر إلى التطبيق"]
weight: 18
---

# Multithreading في Python: تنفيذ المهام المتزامنة باستخدام Threads

## 1. الفكرة ولماذا نحتاج إليها

الخيوط داخل العملية الواحدة تتشارك الذاكرة. يفيد Multithreading عندما تنتظر المهام الشبكة أو الملفات أو خدمات خارجية. لكن مشاركة الذاكرة تجعل التنسيق ضرورياً، ولا ينبغي افتراض ترتيب تنفيذ الخيوط.

## 2. المفاهيم والآلية الأساسية

أنشئ Thread بتحديد target وargs، ثم start لبدء التنفيذ وjoin لانتظاره. استدعاء run مباشرة لا ينشئ خيطاً جديداً. استخدم ThreadPoolExecutor لإدارة مجموعة مهام متكررة دون إدارة كل خيط يدوياً.

## 3. التصميم والاستخدام الصحيح

عندما تعدل خيوط عدة بيانات مشتركة قد يحدث Race Condition. استخدم Lock لحماية الجزء الحرج واجعل نطاق القفل صغيراً. استخدم Event لإبلاغ الخيوط بالتوقف، وانتبه إلى Deadlock والخيوط التي لا تنتهي.


| الجانب | الاستخدام | ما ينبغي الانتباه إليه |
|---|---|---|
| المفهوم الأساسي | تطبيق الفكرة في وحدة مستقلة | وضوح المسؤولية |
| حدود الاستخدام | اختيار الأداة وفق طبيعة المهمة | لا تفترض أنها الحل لكل حالة |
| التحقق | اختبار النجاح والفشل | راقب الأثر على بقية التطبيق |

## 4. تطبيق عملي خطوة بخطوة

ابدأ بالمثال التالي في ملف مستقل وشغله باستخدام إصدار Python مناسب. لاحظ أن المثال يركز على الفكرة الأساسية؛ في مشروع أكبر انقل الإعدادات والتعامل مع الأخطاء إلى وحدات منفصلة.

```python
from concurrent.futures import ThreadPoolExecutor
from time import sleep

def work(name):
    sleep(0.2)
    return f"اكتملت {name}"

with ThreadPoolExecutor(max_workers=3) as pool:
    for result in pool.map(work, ["A", "B", "C"]):
        print(result)
```

## 5. الأخطاء الشائعة والتحقق

لا تفترض أن المثال التعليمي يغطي كل حالات الإنتاج. اختبر المدخلات الفارغة وغير المتوقعة، وحالات الفشل، وحدود الموارد. افصل منطق العمل عن واجهة الإدخال، ولا تخفِ الاستثناءات لمجرد استمرار البرنامج. عند إضافة اعتماد خارجي، ثبت إصداره واختبره في بيئة افتراضية. الخيوط ومشاركة الذاكرة يحتاج إلى قياس واختبار يناسب طبيعة التطبيق.

## 6. الخلاصة والمراجع

راجع [threading](https://docs.python.org/3/library/threading.html) و[concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html). قارن مع [asyncio](/python/17-python-asyncio/) و[Multiprocessing](/python/19-python-multiprocessing/).



لربط هذا الموضوع ببقية المسار، راجع [الدوال والوحدات](/python/06-python-functions-modules/)، و[الملفات وJSON والاستثناءات](/python/07-python-files-json-errors/)، و[البرمجة كائنية التوجه](/python/08-python-oop/).

<!-- article-quality: no-educational-image-needed — الأمثلة البرمجية والشرح الإجرائي يقدمان القيمة التعليمية دون صورة زخرفية. -->
