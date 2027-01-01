---
title: "Logging في Python: بناء نظام تسجيل وتتبع للأخطاء في التطبيقات"
description: "Logging في Python: بناء نظام تسجيل وتتبع للأخطاء في التطبيقات. تسجيل الأحداث والتشخيص مع أمثلة عملية قابلة للتنفيذ وأخطاء شائعة ومراجع رسمية."
date: 2026-12-31
draft: false
url: "/python/16-python-logging/"
authors: ["عماد لمراني"]
author: "عماد لمراني"
categories: ["programming"]
tags: ["python-development"]
series: ["Python من الصفر إلى التطبيق"]
weight: 16
---

# Logging في Python: بناء نظام تسجيل وتتبع للأخطاء في التطبيقات

## 1. الفكرة ولماذا نحتاج إليها

print مناسبة للتجربة السريعة، لكنها لا توفر مستويات أهمية أو توجيهاً للملفات أو سياقاً موحداً. وحدة logging تساعد على معرفة ما حدث ومتى وأين، وهل هو معلومة أم تحذير أم فشل.

## 2. المفاهيم والآلية الأساسية

المستويات المعتادة DEBUG وINFO وWARNING وERROR وCRITICAL. استخدم `getLogger(__name__)` داخل كل وحدة، واجعل إعداد المخرجات مركزياً عند نقطة دخول التطبيق حتى لا تتكرر التهيئة.

## 3. التصميم والاستخدام الصحيح

يمكن توجيه السجلات إلى ملف باستخدام RotatingFileHandler لمنع نمو ملف واحد بلا حدود. عند وقوع استثناء استخدم `logger.exception()` لتسجيل traceback، وأعد رفعه إذا كانت الطبقة الأعلى مسؤولة عن القرار.


| الجانب | الاستخدام | ما ينبغي الانتباه إليه |
|---|---|---|
| المفهوم الأساسي | تطبيق الفكرة في وحدة مستقلة | وضوح المسؤولية |
| حدود الاستخدام | اختيار الأداة وفق طبيعة المهمة | لا تفترض أنها الحل لكل حالة |
| التحقق | اختبار النجاح والفشل | راقب الأثر على بقية التطبيق |

## 4. تطبيق عملي خطوة بخطوة

ابدأ بالمثال التالي في ملف مستقل وشغله باستخدام إصدار Python مناسب. لاحظ أن المثال يركز على الفكرة الأساسية؛ في مشروع أكبر انقل الإعدادات والتعامل مع الأخطاء إلى وحدات منفصلة.

```python
import logging
from logging.handlers import RotatingFileHandler

logger = logging.getLogger("service")
logger.setLevel(logging.INFO)
handler = RotatingFileHandler("app.log", maxBytes=1_000_000,
                              backupCount=3, encoding="utf-8")
handler.setFormatter(logging.Formatter(
    "%(asctime)s %(levelname)s %(name)s %(message)s"))
logger.addHandler(handler)
logger.info("بدأت الخدمة")
```

## 5. الأخطاء الشائعة والتحقق

لا تفترض أن المثال التعليمي يغطي كل حالات الإنتاج. اختبر المدخلات الفارغة وغير المتوقعة، وحالات الفشل، وحدود الموارد. افصل منطق العمل عن واجهة الإدخال، ولا تخفِ الاستثناءات لمجرد استمرار البرنامج. عند إضافة اعتماد خارجي، ثبت إصداره واختبره في بيئة افتراضية. تسجيل الأحداث والتشخيص يحتاج إلى قياس واختبار يناسب طبيعة التطبيق.

## 6. الخلاصة والمراجع

راجع [logging](https://docs.python.org/3/library/logging.html) و[Logging Cookbook](https://docs.python.org/3/howto/logging-cookbook.html). طبّق ذلك على [مشروع API](/python/10-python-project-api-data/).



لربط هذا الموضوع ببقية المسار، راجع [الدوال والوحدات](/python/06-python-functions-modules/)، و[الملفات وJSON والاستثناءات](/python/07-python-files-json-errors/)، و[البرمجة كائنية التوجه](/python/08-python-oop/).

<!-- article-quality: no-educational-image-needed — الأمثلة البرمجية والشرح الإجرائي يقدمان القيمة التعليمية دون صورة زخرفية. -->
