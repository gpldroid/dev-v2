---
title: "التعامل مع الملفات وJSON والاستثناءات في Python"
description: "اقرأ الملفات واكتبها بأمان باستخدام pathlib وwith، وحوّل بيانات JSON، وتعامل مع الأخطاء والاستثناءات بطريقة موثوقة."
date: 2026-12-30
draft: false
url: "/python/07-python-files-json-errors/"
authors: ["عماد لمراني"]
author: "عماد لمراني"
categories: ["Python", "البرمجة", "تعلم البرمجة"]
tags: ["Python", "بايثون", "الملفات", "JSON", "الاستثناءات"]
series: ["Python من الصفر إلى التطبيق"]
weight: 7
---

# التعامل مع الملفات وJSON والاستثناءات في Python

لا تقتصر البرامج العملية على البيانات الموجودة في الذاكرة؛ غالباً تحتاج إلى قراءة إعدادات أو حفظ نتائج أو تبادل بيانات مع خدمة أخرى. توفر Python أدوات الملفات، ومكتبة `json` لصيغة JSON، ونظام الاستثناءات لمعالجة الحالات غير المتوقعة. سنستخدم الدوال والوحدات التي تعلمتها في [الدرس السادس](/python/06-python-functions-modules/) وهياكل البيانات من [الدرس الخامس](/python/05-python-collections/).

## التعامل مع المسارات وفتح الملفات

تسهل `pathlib.Path` بناء المسارات والتعامل معها دون تركيب نصوص يدوياً:

```python
from pathlib import Path

data_dir = Path("data")
data_dir.mkdir(exist_ok=True)
file_path = data_dir / "notes.txt"
print(file_path)
```

يُنشئ `mkdir()` المجلد إذا لم يكن موجوداً، و`/ ` يركّب المسار بطريقة مناسبة لنظام التشغيل. افتح الملف باستخدام `open()` أو `Path.open()` وحدد الوضع والترميز. الوضع `"r"` للقراءة، و`"w"` للكتابة مع استبدال المحتوى، و`"a"` للإضافة إلى النهاية. احذر من `"w"` لأنه يمحو المحتوى السابق.

## القراءة والكتابة وإدارة الموارد

استخدم `with` حتى يُغلق الملف تلقائياً عند الخروج من الكتلة، حتى إذا وقع استثناء:

```python
from pathlib import Path

path = Path("notes.txt")
path.write_text("السطر الأول\nالسطر الثاني\n", encoding="utf-8")

content = path.read_text(encoding="utf-8")
print(content)
```

الناتج سطران بالنص العربي. عند التعامل مع ملفات كبيرة، لا تقرأها كاملة بالضرورة؛ افتح الملف ومرّ على أسطره:

```python
with open("notes.txt", encoding="utf-8") as file:
    for line in file:
        print(line.rstrip())
```

حدد `encoding="utf-8"` صراحة لتجنب اختلاف الترميز بين الأجهزة، واستخدم `newline` أو أوضاع الكتابة المناسبة عند الحاجة. لا تفتح ملفاً من مسار غير موثوق قبل التحقق من الوجهة والصلاحيات.

| العملية | الطريقة | ملاحظة |
|---|---|---|
| قراءة نص كامل | `read_text(encoding="utf-8")` | مناسبة للملفات الصغيرة |
| كتابة/استبدال | `write_text(...)` | تستبدل المحتوى السابق |
| إضافة إلى ملف | `open(path, "a")` | تضيف في النهاية |
| المرور على الأسطر | `for line in file` | أفضل للملفات الكبيرة |

## قراءة JSON وكتابته

JSON صيغة نصية لتبادل البيانات. تحوّل `json.loads()` نص JSON إلى أنواع Python، بينما تحوّل `json.dumps()` قيمة Python إلى نص JSON. مع الملفات استخدم `load()` و`dump()`:

```python
import json
from pathlib import Path

settings = {"theme": "dark", "font_size": 16, "notifications": True}
path = Path("settings.json")
path.write_text(
    json.dumps(settings, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

loaded = json.loads(path.read_text(encoding="utf-8"))
print(loaded["theme"])
```

استخدم `ensure_ascii=False` للحفاظ على الأحرف العربية مقروءة في الملف، و`indent=2` لتنسيق قابل للقراءة. تدعم JSON القواميس ذات مفاتيح نصية والقوائم والنصوص والأعداد والقيم المنطقية و`None`، ولا تدعم كائنات Python اعتباطية مباشرة. تحقق من البيانات بعد قراءتها؛ نجاح تحليل JSON لا يعني أن الحقول المطلوبة موجودة أو أن أنواعها صحيحة.

## الاستثناءات ومعالجة الأخطاء المتوقعة

الاستثناء كائن يعبّر عن خطأ أثناء التنفيذ. استخدم `try` للجزء الذي قد يفشل، و`except` لمعالجة نوع محدد، و`else` لما يحدث عند النجاح، و`finally` للتنظيف الذي يجب أن يتم في كل الحالات:

```python
import json
from pathlib import Path

try:
    settings = json.loads(Path("settings.json").read_text(encoding="utf-8"))
except FileNotFoundError:
    print("ملف الإعدادات غير موجود.")
except json.JSONDecodeError as error:
    print(f"ملف JSON غير صالح: {error}")
else:
    print("تم تحميل الإعدادات:", settings)
```

لا تستخدم `except:` أو `except Exception:` لإخفاء كل الأخطاء دون سبب؛ فقد تخفي عيوباً برمجية لا تتوقعها. لا تترك `except` فارغاً، وسجّل تفاصيل مفيدة أو أعد رفع الاستثناء إذا لم تكن الطبقة الحالية قادرة على معالجته. من الأنواع الشائعة `FileNotFoundError` و`PermissionError` و`JSONDecodeError` و`ValueError`.

## تطبيق عملي: حفظ قائمة مهام واستعادتها

أنشئ برنامجاً يحفظ المهام في ملف JSON:

```python
import json
from pathlib import Path

path = Path("tasks.json")
tasks = ["قراءة توثيق Python", "حل تمرين", "مراجعة الكود"]

try:
    path.write_text(json.dumps(tasks, ensure_ascii=False, indent=2), encoding="utf-8")
    restored = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(restored, list):
        raise ValueError("يجب أن يحتوي الملف على قائمة")
    print("المهام المحفوظة:")
    for index, task in enumerate(restored, start=1):
        print(f"{index}. {task}")
except (OSError, json.JSONDecodeError, ValueError) as error:
    print(f"تعذر حفظ المهام أو قراءتها: {error}")
```

الناتج يعرض ثلاث مهام مرقمة. أضف إدخالاً من المستخدم، وتحقق من أنه نص غير فارغ، ثم احفظه. جرّب حذف الملف أو تعديل محتواه يدوياً إلى JSON غير صالح لمشاهدة مسارات الخطأ. في المشروع الختامي ستجمع قراءة JSON مع طلب HTTP ومعالجة البيانات؛ راجع [مشروع API وتحليل البيانات](/python/10-python-project-api-data/).

## الخلاصة والمراجع الرسمية

استخدم `pathlib` لبناء المسارات، و`with` لإدارة عمر الملف، وحدد UTF-8 عند تبادل النصوص، واستعمل وحدة `json` للتحويل بين JSON وأنواع Python. عالج الاستثناءات المحددة التي تتوقعها، ولا تخلط بين فساد الصياغة وصحة بنية البيانات.

تشرح [توثيق pathlib](https://docs.python.org/3/library/pathlib.html) إدارة المسارات، و[وحدة json](https://docs.python.org/3/library/json.html) التحويل والتنسيق، كما يوضح [دليل معالجة الأخطاء والاستثناءات](https://docs.python.org/3/tutorial/errors.html) بنية `try/except`.

<!-- article-quality: no-educational-image-needed — أمثلة الملفات وJSON تعتمد على نصوص وملفات قابلة للتنفيذ والاختبار؛ مخطط عام لا يوضح تفاصيل أكثر من الكود. -->
