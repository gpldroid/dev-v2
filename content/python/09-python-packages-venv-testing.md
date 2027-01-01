---
title: "البيئات الافتراضية والحزم والاختبارات في Python"
description: "أنشئ بيئة افتراضية باستخدام venv، وثبّت الحزم وأدر الاعتماديات، ونظم مشروع Python واكتب اختبارات تلقائية باستخدام unittest."
date: 2026-12-30
draft: false
url: "/python/09-python-packages-venv-testing/"
authors: ["عماد لمراني"]
author: "عماد لمراني"
categories: ["programming"]
tags: ["python-development"]
series: ["Python من الصفر إلى التطبيق"]
weight: 9
---

# البيئات الافتراضية والحزم والاختبارات في Python

يحتاج كل مشروع Python إلى مكتبات، لكن تثبيت كل شيء في بيئة النظام يؤدي إلى تعارض الإصدارات بين المشاريع. تحل البيئة الافتراضية هذه المشكلة بعزل الاعتماديات، وتسمح الحزم بإعادة استخدام كود كتبه آخرون، بينما تساعد الاختبارات على اكتشاف الانحدارات عند تعديل البرنامج. يفترض هذا الدرس أنك تعرف [الوحدات والاستيراد](/python/06-python-functions-modules/) وكتابة الدوال التي يسهل اختبارها.

## لماذا نستخدم بيئة افتراضية؟

البيئة الافتراضية مجلد يحتوي مفسّراً أو روابط إليه وأدوات تثبيت مستقلة عن بيئة النظام. يمكن أن يعتمد مشروع على إصدار معين من مكتبة، بينما يعتمد مشروع آخر على إصدار مختلف. لا تحتاج إلى صلاحيات مدير النظام لتثبيت حزم المشروع داخل بيئته.

أنشئ مجلد المشروع ثم البيئة:

```bash
mkdir my_project
cd my_project
python -m venv .venv
```

على Windows استخدم `.venv\Scripts\activate` في PowerShell أو Command Prompt حسب الطرفية. على macOS وLinux استخدم `source .venv/bin/activate`. بعد التفعيل ستظهر عادة علامة `.venv` في بداية سطر الطرفية. للخروج استخدم `deactivate`.

## تثبيت الحزم وإدارة pip

بعد تفعيل البيئة، حدّث أداة pip عند الحاجة وثبّت الحزمة المطلوبة:

```bash
python -m pip install requests
python -m pip show requests
```

استخدام `python -m pip` يربط pip بالمفسّر النشط، ويقلل احتمال تثبيت الحزمة في بيئة مختلفة. أزل حزمة باستخدام `python -m pip uninstall requests`. تجنب تثبيت الحزم عشوائياً من مصادر غير موثوقة، وراجع اسم المشروع ومصدره وإصداراته قبل إضافته.

| الأمر | الغرض |
|---|---|
| `python -m venv .venv` | إنشاء بيئة |
| `python -m pip install package` | تثبيت حزمة |
| `python -m pip list` | عرض الحزم المثبتة |
| `python -m pip freeze` | عرض الإصدارات الحالية |
| `deactivate` | الخروج من البيئة |

## تسجيل الاعتماديات وتنظيم المشروع

يمكن تسجيل الحزم وإصداراتها في ملف `requirements.txt`:

```bash
python -m pip freeze > requirements.txt
python -m pip install -r requirements.txt
```

هذا يسجل بيئة التثبيت الحالية، لذلك لا تثبت أدوات غير لازمة داخل البيئة قبل تجميد الاعتماديات. في المشاريع الأكبر قد تستخدم ملف `pyproject.toml` لإدارة بيانات المشروع وأدوات البناء والاعتماديات وفق نظام الحزم المعتمد.

هيكل بسيط:

```text
my_project/
├── .venv/
├── src/
│   └── app.py
├── tests/
│   └── test_app.py
└── requirements.txt
```

لا ترفع مجلد `.venv` إلى Git؛ أضفه إلى `.gitignore`. كذلك لا تضع مفاتيح API أو كلمات المرور في ملفات الاعتماديات أو المستودع.

## كتابة الاختبارات باستخدام unittest

تتيح مكتبة `unittest` المضمنة كتابة اختبارات دون تثبيت إطار إضافي. لنفترض أن `app.py` يحتوي:

```python
def add_tax(price, rate):
    if price < 0 or rate < 0:
        raise ValueError("القيم يجب ألا تكون سالبة")
    return price * (1 + rate)
```

اكتب `tests/test_app.py`:

```python
import unittest
from app import add_tax

class TaxTests(unittest.TestCase):
    def test_add_tax(self):
        self.assertEqual(add_tax(100, 0.2), 120)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            add_tax(-1, 0.2)

if __name__ == "__main__":
    unittest.main()
```

شغّل الاختبارات من جذر المشروع: `python -m unittest discover -s tests -v`. اختبر النتيجة المتوقعة والحالات الحدية ومسارات الخطأ، ولا تجعل الاختبار يعتمد على ترتيب تشغيل اختبار آخر أو على بيانات خارجية متغيرة.

## تطبيق عملي: تجهيز مشروع قابل لإعادة الإنتاج

أنشئ البيئة، وثبّت اعتماديات المشروع، ثم اكتب دالة صغيرة واختبرها. بعد نجاح الاختبارات احفظ قائمة الاعتماديات، وتأكد أن زميلاً يستطيع إنشاء بيئة جديدة وتشغيل `pip install -r requirements.txt` ثم تنفيذ الاختبارات دون خطوات مخفية.

إذا فشلت الاختبارات، اقرأ اسم الاختبار والتوقع والنتيجة الفعلية. لا تعدّل الاختبار لمجرد أن التنفيذ فشل؛ تحقق أولاً من أن التوقع يمثل متطلبات البرنامج. ومن الأخطاء الشائعة نسيان تفعيل البيئة، أو تشغيل pip من مفسر آخر، أو تسمية ملفك `unittest.py` أو `requests.py` فيحجب المكتبة الأصلية.

بعد إعداد المشروع، يمكنك تطبيق ذلك على مشروع متكامل يستهلك خدمة ويب ويحلل البيانات؛ راجع [المشروع التطبيقي لواجهة API](/python/10-python-project-api-data/). وإذا كان مشروعك يحفظ نتائج الاختبارات أو بياناته، راجع [التعامل مع الملفات وJSON](/python/07-python-files-json-errors/).

## الخلاصة ومراجع الأدوات الرسمية

اعزل الاعتماديات في `.venv`، واستخدم `python -m pip` لضمان التثبيت في المفسّر الصحيح، وسجل المتطلبات اللازمة لإعادة إنشاء البيئة، واكتب اختبارات للحالات الناجحة والفاشلة. لا ترفع البيئة نفسها أو الأسرار إلى المستودع.

راجع [توثيق venv](https://docs.python.org/3/library/venv.html) و[دليل تثبيت الحزم](https://packaging.python.org/en/latest/tutorials/installing-packages/) و[توثيق unittest](https://docs.python.org/3/library/unittest.html) لمعرفة الخيارات والتفاصيل الرسمية.

<!-- article-quality: no-educational-image-needed — أوامر الطرفية وهيكل المجلدات أمثلة نصية قابلة للنسخ، ولا تحتاج إلى صورة شاشة ثابتة مرتبطة بنظام تشغيل بعينه. -->
