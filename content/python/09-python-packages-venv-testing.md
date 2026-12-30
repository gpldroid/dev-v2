---
title: "البيئات الافتراضية والحزم والاختبارات"
description: "أنشئ بيئة افتراضية، وثبّت الاعتماديات، ونظم المشروع واكتب اختبارات تلقائية باستخدام unittest أو pytest."
date: 2026-12-30
draft: false
url: "/python/09-python-packages-venv-testing/"
authors: ["عماد لمراني"]
author: "عماد لمراني"
categories: ["Python", "البرمجة", "تعلم البرمجة"]
tags: ["Python", "بايثون", "تعلم Python"]
series: ["Python من الصفر إلى التطبيق"]
weight: 9
---
# البيئات الافتراضية والحزم والاختبارات

أنشئ بيئة افتراضية، وثبّت الاعتماديات، ونظم المشروع واكتب اختبارات تلقائية باستخدام unittest أو pytest.

تساعد البيئة الافتراضية على عزل حزم كل مشروع عن بقية مشاريع الجهاز. أنشئها بالأمر `python -m venv .venv`، ثم فعّلها على Windows عبر `.venv\Scripts\activate` أو على macOS/Linux عبر `source .venv/bin/activate`.

ثبّت الحزم باستخدام `python -m pip install package-name`، وسجّل الاعتماديات في ملف متطلبات مناسب. لا ترفع مجلد البيئة الافتراضية إلى Git؛ أضفه إلى `.gitignore`.

الاختبارات تحمي السلوك المتوقع عند تعديل البرنامج. مثال باستخدام unittest:

```python
import unittest
from pricing import calculate_total

class PricingTests(unittest.TestCase):
    def test_total(self):
        self.assertEqual(calculate_total(10, 2), 20)

if __name__ == "__main__":
    unittest.main()
```

اختبر النتائج الصحيحة والأخطاء والمدخلات الحدية. اجعل الاختبارات مستقلة وقابلة للتكرار، ولا تعتمد على خدمات خارجية حقيقية في الاختبار الوحدوي.

**تطبيق:** أضف اختبارات لدالة الخصم التي كتبتها سابقاً، ثم نفّذها قبل كل تعديل. تعرّف إلى Git لتتبع التغييرات والعودة إلى نسخة سليمة.

## خلاصة الدرس

تعلمت إنشاء بيئة افتراضية وتثبيت الحزم وتشغيل الاختبارات. اعزل اعتماديات كل مشروع، ولا ترفع مجلد البيئة الافتراضية إلى مستودع Git.

## مقارنة سريعة

| الأداة | الاستخدام |
|---|---|
| `venv` | إنشاء بيئة افتراضية معزولة |
| `pip` | تثبيت الحزم وإدارتها |
| `unittest` | كتابة اختبارات ضمن مكتبة Python القياسية |
| `pytest` | إطار اختبارات خارجي اختياري |

## دروس مرتبطة

تابع الموضوعات التالية لتعزيز المهارات التي تناولها هذا الدرس:

- [الدوال والوحدات](/python/06-python-functions-modules/)
- [البرمجة كائنية التوجه](/python/08-python-oop/)
- [مشروع Python مع API](/python/10-python-project-api-data/)

[العودة إلى خريطة سلسلة تعلم Python](/python/)

## مراجع رسمية

للتوسع والتحقق من تفاصيل الصياغة والسلوك، راجع [venv](https://docs.python.org/3/library/venv.html) و[unittest](https://docs.python.org/3/library/unittest.html).

<!-- article-quality: no-educational-image-needed — هذا درس نصي يعتمد على أمثلة كود قابلة للنسخ والتشغيل، وإضافة صورة زخرفية لن تضيف شرحاً تعليمياً مستقلاً. -->
