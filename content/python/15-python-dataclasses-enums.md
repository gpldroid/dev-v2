---
title: "Dataclasses وEnums في Python: تصميم نماذج بيانات واضحة وموثوقة"
description: "Dataclasses وEnums في Python: تصميم نماذج بيانات واضحة وموثوقة. نماذج بيانات واضحة مع أمثلة عملية قابلة للتنفيذ وأخطاء شائعة ومراجع رسمية."
date: 2026-12-31
draft: false
url: "/python/15-python-dataclasses-enums/"
authors: ["عماد لمراني"]
author: "عماد لمراني"
categories: ["Python", "البرمجة", "دروس متقدمة"]
tags: ["Python", "بايثون", "برمجة متقدمة", "نماذج بيانات واضحة"]
series: ["Python من الصفر إلى التطبيق"]
weight: 15
---

# Dataclasses وEnums في Python: تصميم نماذج بيانات واضحة وموثوقة

## 1. الفكرة ولماذا نحتاج إليها

Dataclass تجمع الحقول في نموذج معروف وتولد دوال البناء والتمثيل والمقارنة. استخدمها عندما تكون البيانات محور الكائن، لا لمجرد تحويل كل قاموس إلى صنف. تلميحات الأنواع لا تتحقق من القيم تلقائياً.

## 2. المفاهيم والآلية الأساسية

حدد الحقول باستخدام Type Hints. لا تستخدم قائمة أو قاموساً قابلاً للتغيير كقيمة افتراضية مشتركة؛ استخدم `field(default_factory=...)` كي يحصل كل كائن على قيمة مستقلة. ويمكن التحقق من قواعد المجال في `__post_init__`.

## 3. التصميم والاستخدام الصحيح

Enum يمثل مجموعة حالات محدودة بأسماء واضحة مثل OPEN وDONE. الخيار frozen يمنع إعادة إسناد الحقول، لكنه لا يجعل الكائن عميق الثبات إذا احتوى قائمة قابلة للتعديل. حدد سياسة التحويل إلى JSON عند حدود النظام.

## 4. تطبيق عملي خطوة بخطوة

ابدأ بالمثال التالي في ملف مستقل وشغله باستخدام إصدار Python مناسب. لاحظ أن المثال يركز على الفكرة الأساسية؛ في مشروع أكبر انقل الإعدادات والتعامل مع الأخطاء إلى وحدات منفصلة.

```python
undefined
```

## 5. الأخطاء الشائعة والتحقق

لا تفترض أن المثال التعليمي يغطي كل حالات الإنتاج. اختبر المدخلات الفارغة وغير المتوقعة، وحالات الفشل، وحدود الموارد. افصل منطق العمل عن واجهة الإدخال، ولا تخفِ الاستثناءات لمجرد استمرار البرنامج. عند إضافة اعتماد خارجي، ثبت إصداره واختبره في بيئة افتراضية. نماذج بيانات واضحة يحتاج إلى قياس واختبار يناسب طبيعة التطبيق.

## 6. الخلاصة والمراجع

راجع [dataclasses](https://docs.python.org/3/library/dataclasses.html) و[enum](https://docs.python.org/3/library/enum.html). راجع [OOP](/python/08-python-oop/) و[Type Hints](/python/14-python-type-hints/). from dataclasses import dataclass, field
from enum import Enum, auto

class Status(Enum):
    OPEN = auto()
    DONE = auto()

@dataclass
class Task:
    title: str
    tags: list[str] = field(default_factory=list)
    status: Status = Status.OPEN

task = Task("كتابة الاختبارات")
task.tags.append("Python")
print(task.status.name, task.tags)

<!-- article-quality: no-educational-image-needed — الأمثلة البرمجية والشرح الإجرائي يقدمان القيمة التعليمية دون صورة زخرفية. -->
