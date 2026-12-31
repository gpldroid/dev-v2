---
title: "مشروع Python متكامل: بناء تطبيق لإدارة البيانات باستخدام SQLite وCLI وLogging"
description: "مشروع Python متكامل: بناء تطبيق لإدارة البيانات باستخدام SQLite وCLI وLogging. تطبيق إدارة مهام متكامل مع أمثلة عملية قابلة للتنفيذ وأخطاء شائعة ومراجع رسمية."
date: 2026-12-31
draft: false
url: "/python/25-python-integrated-project/"
authors: ["عماد لمراني"]
author: "عماد لمراني"
categories: ["Python", "البرمجة", "دروس متقدمة"]
tags: ["Python", "بايثون", "برمجة متقدمة", "تطبيق إدارة مهام متكامل"]
series: ["Python من الصفر إلى التطبيق"]
weight: 25
---

# مشروع Python متكامل: بناء تطبيق لإدارة البيانات باستخدام SQLite وCLI وLogging

## 1. الفكرة ولماذا نحتاج إليها

سننشئ أداة طرفية لإدارة المهام: إضافة مهمة وعرضها وتغيير حالتها. الهدف جمع مفاهيم الدفعة في تطبيق منظم، لا وضع كل شيء في ملف واحد. سنفصل نموذج البيانات والتخزين والخدمات وواجهة CLI حتى يصبح الاختبار والتطوير أسهل.

## 2. المفاهيم والآلية الأساسية

اقترح بنية فيها models.py للنموذج، وdatabase.py للاستعلامات، وservices.py لقواعد العمل، وcli.py للأوامر، ومجلد tests. عرّف Dataclass للمهمة مع معرف وعنوان وحالة، واجعل التحقق من العنوان في طبقة المجال.

## 3. التصميم والاستخدام الصحيح

أنشئ جدول SQLite بقيود تمنع العنوان الفارغ، واستخدم placeholders لكل قيمة. استخدم argparse لتعريف add وlist وdone، واجعل parser مسؤولاً عن قراءة الوسائط فقط ثم يستدعي الخدمات.


| الجانب | الاستخدام | ما ينبغي الانتباه إليه |
|---|---|---|
| المفهوم الأساسي | تطبيق الفكرة في وحدة مستقلة | وضوح المسؤولية |
| حدود الاستخدام | اختيار الأداة وفق طبيعة المهمة | لا تفترض أنها الحل لكل حالة |
| التحقق | اختبار النجاح والفشل | راقب الأثر على بقية التطبيق |

## 4. تطبيق عملي خطوة بخطوة

ابدأ بالمثال التالي في ملف مستقل وشغله باستخدام إصدار Python مناسب. لاحظ أن المثال يركز على الفكرة الأساسية؛ في مشروع أكبر انقل الإعدادات والتعامل مع الأخطاء إلى وحدات منفصلة.

```python
import sqlite3

def initialize(path="tasks.db"):
    with sqlite3.connect(path) as db:
        db.execute("""CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL CHECK(length(trim(title)) > 0),
            done INTEGER NOT NULL DEFAULT 0
        )""")

def add_task(db, title):
    cursor = db.execute("INSERT INTO tasks(title) VALUES (?)", (title,))
    return cursor.lastrowid
```

## 5. الأخطاء الشائعة والتحقق

لا تفترض أن المثال التعليمي يغطي كل حالات الإنتاج. اختبر المدخلات الفارغة وغير المتوقعة، وحالات الفشل، وحدود الموارد. افصل منطق العمل عن واجهة الإدخال، ولا تخفِ الاستثناءات لمجرد استمرار البرنامج. عند إضافة اعتماد خارجي، ثبت إصداره واختبره في بيئة افتراضية. تطبيق إدارة مهام متكامل يحتاج إلى قياس واختبار يناسب طبيعة التطبيق.

## 6. الخلاصة والمراجع

هيئ logging مرة واحدة عند نقطة الدخول، واختبر الخدمات باستخدام قاعدة بيانات مؤقتة. اختبر العنوان الفارغ والمعرف غير الموجود ومسارات النجاح والفشل. اختبر CLI بتمرير arguments مباشرة إلى parser. راجع [sqlite3](https://docs.python.org/3/library/sqlite3.html) و[argparse](https://docs.python.org/3/library/argparse.html) و[logging](https://docs.python.org/3/library/logging.html) و[unittest](https://docs.python.org/3/library/unittest.html). هذه الدفعة توسع [مشروع API الأول](/python/10-python-project-api-data/).



لربط هذا الموضوع ببقية المسار، راجع [الدوال والوحدات](/python/06-python-functions-modules/)، و[الملفات وJSON والاستثناءات](/python/07-python-files-json-errors/)، و[البرمجة كائنية التوجه](/python/08-python-oop/).

<!-- article-quality: no-educational-image-needed — الأمثلة البرمجية والشرح الإجرائي يقدمان القيمة التعليمية دون صورة زخرفية. -->
