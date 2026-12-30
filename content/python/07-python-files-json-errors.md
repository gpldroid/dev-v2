---
title: "التعامل مع الملفات وJSON والاستثناءات"
description: "اقرأ الملفات واكتبها بأمان، وتعامل مع JSON والأخطاء المتوقعة باستخدام pathlib وwith وtry/except."
date: 2026-12-30
draft: false
url: "/python/07-python-files-json-errors/"
authors: ["عماد لمراني"]
author: "عماد لمراني"
categories: ["Python", "البرمجة", "تعلم البرمجة"]
tags: ["Python", "بايثون", "تعلم Python"]
series: ["Python من الصفر إلى التطبيق"]
weight: 7
---
# التعامل مع الملفات وJSON والاستثناءات

اقرأ الملفات واكتبها بأمان، وتعامل مع JSON والأخطاء المتوقعة باستخدام pathlib وwith وtry/except.

للتعامل مع الملفات استخدم `pathlib.Path` لبناء المسارات بطريقة محمولة. افتح الملف عبر `with` حتى يُغلق تلقائياً عند انتهاء الكتلة.

```python
from pathlib import Path
import json

path = Path("settings.json")
settings = {"language": "ar", "theme": "dark"}
path.write_text(json.dumps(settings, ensure_ascii=False, indent=2), encoding="utf-8")
loaded = json.loads(path.read_text(encoding="utf-8"))
print(loaded["language"])
```

استخدم UTF-8 للنصوص متعددة اللغات. ملفات JSON تدعم الكائنات والمصفوفات والنصوص والأرقام والقيم المنطقية وnull، لكنها لا تخزن كائنات Python المخصصة مباشرة دون تحويل.

تعامل مع الأخطاء المحددة: `FileNotFoundError` للملف المفقود، و`JSONDecodeError` لملف JSON غير صالح، و`PermissionError` عند نقص الصلاحيات. لا تستخدم `except Exception` لإخفاء كل الأخطاء؛ سجّل السبب أو أعد رفع الاستثناء عندما لا تستطيع معالجته.

**تطبيق:** أنشئ برنامج ملاحظات يحفظ قائمة في JSON ويعيد تحميلها عند التشغيل. جرّب حذف الملف أو إفساد محتواه، وصمم رسالة مفهومة للمستخدم.

## خلاصة الدرس

أصبحت قادراً على قراءة الملفات وكتابتها والتعامل مع JSON والاستثناءات الشائعة. استخدم UTF-8، وأغلق الملفات تلقائياً عبر with، وعالج الأخطاء المتوقعة دون إخفائها.

## مقارنة سريعة

| الأداة | الوظيفة |
|---|---|
| `pathlib.Path` | إنشاء المسارات والتعامل معها |
| `with` | إدارة فتح الملف وإغلاقه |
| `json` | تحويل البيانات بين Python وJSON |
| `try/except` | معالجة الاستثناءات المتوقعة |

## دروس مرتبطة

تابع الموضوعات التالية لتعزيز المهارات التي تناولها هذا الدرس:

- [الدوال والوحدات](/python/06-python-functions-modules/)
- [البرمجة كائنية التوجه](/python/08-python-oop/)
- [مشروع Python مع API](/python/10-python-project-api-data/)

[العودة إلى خريطة سلسلة تعلم Python](/python/)

## مراجع رسمية

للتوسع والتحقق من تفاصيل الصياغة والسلوك، راجع [إدخال وإخراج الملفات](https://docs.python.org/3/tutorial/inputoutput.html) و[معالجة الاستثناءات](https://docs.python.org/3/tutorial/errors.html).

<!-- article-quality: no-educational-image-needed — هذا درس نصي يعتمد على أمثلة كود قابلة للنسخ والتشغيل، وإضافة صورة زخرفية لن تضيف شرحاً تعليمياً مستقلاً. -->
