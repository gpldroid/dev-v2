---
title: "Python Packaging: بناء الحزم باستخدام pyproject.toml وتجهيزها للنشر على PyPI"
description: "Python Packaging: بناء الحزم باستخدام pyproject.toml وتجهيزها للنشر على PyPI. توزيع الحزم مع أمثلة عملية قابلة للتنفيذ وأخطاء شائعة ومراجع رسمية."
date: 2026-12-31
draft: false
url: "/python/23-python-packaging-pypi/"
authors: ["عماد لمراني"]
author: "عماد لمراني"
categories: ["Python", "البرمجة", "دروس متقدمة"]
tags: ["Python", "بايثون", "برمجة متقدمة", "توزيع الحزم"]
series: ["Python من الصفر إلى التطبيق"]
weight: 23
---

# Python Packaging: بناء الحزم باستخدام pyproject.toml وتجهيزها للنشر على PyPI

## 1. الفكرة ولماذا نحتاج إليها

التغليف يحدد اسم التوزيعة وإصدارها واعتمادياتها والملفات التي تدخل في wheel وsource distribution. قد يختلف اسم التوزيعة الذي يثبته المستخدم عن اسم الوحدة التي يستوردها في الكود.

## 2. المفاهيم والآلية الأساسية

نظم الشيفرة في src layout، واكتب بيانات البناء في pyproject.toml. حدد backend ومتطلبات Python والاعتماديات والبيانات الوصفية. لا تعلن إصداراً أدنى من الواقع ولا تنس README والترخيص.

## 3. التصميم والاستخدام الصحيح

أنشئ ملفات التوزيع بأداة build، ثم اختبر wheel في بيئة افتراضية نظيفة ومن خارج مجلد المشروع. ابدأ بـTestPyPI قبل PyPI العام، وخزن رموز الوصول في مدير أسرار ولا تضعها في Git.


| الجانب | الاستخدام | ما ينبغي الانتباه إليه |
|---|---|---|
| المفهوم الأساسي | تطبيق الفكرة في وحدة مستقلة | وضوح المسؤولية |
| حدود الاستخدام | اختيار الأداة وفق طبيعة المهمة | لا تفترض أنها الحل لكل حالة |
| التحقق | اختبار النجاح والفشل | راقب الأثر على بقية التطبيق |

## 4. تطبيق عملي خطوة بخطوة

ابدأ بالمثال التالي في ملف مستقل وشغله باستخدام إصدار Python مناسب. لاحظ أن المثال يركز على الفكرة الأساسية؛ في مشروع أكبر انقل الإعدادات والتعامل مع الأخطاء إلى وحدات منفصلة.



مثال Python صغير لإنشاء مجلد الحزمة وملف نقطة الدخول قبل عملية البناء:

```python
from pathlib import Path

package = Path("src/my_tool")
package.mkdir(parents=True, exist_ok=True)
(package / "__init__.py").write_text(
    '__version__ = "0.1.0"\n', encoding="utf-8"
)
print(f"تم تجهيز {package}")
```
```toml
# pyproject.toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "my-tool"
version = "0.1.0"
requires-python = ">=3.10"
dependencies = []

[tool.setuptools.packages.find]
where = ["src"]

# python -m pip install build
# python -m build
```

## 5. الأخطاء الشائعة والتحقق

لا تفترض أن المثال التعليمي يغطي كل حالات الإنتاج. اختبر المدخلات الفارغة وغير المتوقعة، وحالات الفشل، وحدود الموارد. افصل منطق العمل عن واجهة الإدخال، ولا تخفِ الاستثناءات لمجرد استمرار البرنامج. عند إضافة اعتماد خارجي، ثبت إصداره واختبره في بيئة افتراضية. توزيع الحزم يحتاج إلى قياس واختبار يناسب طبيعة التطبيق.

## 6. الخلاصة والمراجع

راجع [Python Packaging User Guide](https://packaging.python.org/) و[pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) و[Trusted Publishers](https://docs.pypi.org/trusted-publishers/). راجع [البيئات الافتراضية](/python/09-python-packages-venv-testing/).



لربط هذا الموضوع ببقية المسار، راجع [الدوال والوحدات](/python/06-python-functions-modules/)، و[الملفات وJSON والاستثناءات](/python/07-python-files-json-errors/)، و[البرمجة كائنية التوجه](/python/08-python-oop/).

<!-- article-quality: no-educational-image-needed — الأمثلة البرمجية والشرح الإجرائي يقدمان القيمة التعليمية دون صورة زخرفية. -->
