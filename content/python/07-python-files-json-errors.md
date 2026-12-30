---
title: "التعامل مع الملفات وJSON والاستثناءات"
description: "اقرأ الملفات واكتبها بأمان، وتعامل مع JSON والأخطاء المتوقعة باستخدام pathlib وwith وtry/except."
date: 2026-12-30
draft: false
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

نفّذ المثال بنفسك، ثم غيّر المدخلات ولاحظ كيف يتغير الناتج. الاحتفاظ بملف تمارين صغير لكل درس يساعدك على مراجعة المفاهيم وبناء مشروع تدريجياً.

## الدرس التالي

تابع الجزء التالي من سلسلة **Python من الصفر إلى التطبيق** من صفحة السلسلة، وطبّق التمرين قبل الانتقال.
