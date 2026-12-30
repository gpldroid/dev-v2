---
title: "مشروع Python تطبيقي: جلب بيانات من API وتحليلها"
description: "طبّق مهارات Python في مشروع يتصل بواجهة API، ويتحقق من الاستجابة والبيانات، ويحسب ملخصاً ويحفظ تقرير JSON مع معالجة الأخطاء."
date: 2026-12-30
draft: false
url: "/python/10-python-project-api-data/"
authors: ["عماد لمراني"]
author: "عماد لمراني"
categories: ["Python", "البرمجة", "مشاريع تطبيقية"]
tags: ["Python", "بايثون", "API", "Requests", "JSON", "مشروع عملي"]
series: ["Python من الصفر إلى التطبيق"]
weight: 10
---

# مشروع Python تطبيقي: جلب بيانات من API وتحليلها

في هذا المشروع سنجمع مهارات السلسلة في برنامج صغير يتصل بواجهة API عامة، ويتحقق من استجابة HTTP، ويقرأ JSON، ويستخرج حقولاً ويحسب ملخصاً ثم يحفظ التقرير. ستطبق المتغيرات والشروط والحلقات وهياكل البيانات والدوال والملفات والاختبارات. قبل البدء راجع [البيئات الافتراضية وإدارة الحزم](/python/09-python-packages-venv-testing/) لتجهيز بيئة مستقلة.

## فهم API وHTTP قبل كتابة الكود

واجهة API هي عقد يتيح لبرنامج طلب بيانات أو تنفيذ عملية من برنامج آخر. في HTTP يحدد عنوان URL المورد المطلوب، وتوضح حالة الاستجابة ما حدث: الحالة 200 تعني نجاح الطلب عادة، و404 تعني أن المورد غير موجود، و500 تشير إلى خطأ في الخادم. لا يكفي وصول استجابة حتى نعتبر البيانات صالحة؛ يجب فحص الحالة وبنية JSON والحقول التي يحتاج إليها البرنامج.

سنستخدم واجهة JSONPlaceholder التجريبية العامة وطلباً إلى `/posts`. هذه خدمة تعليمية لبيانات تجريبية، وليست قاعدة إنتاجية أو مصدراً لبيانات حساسة. وثّق الخدمة طلباتها واستجاباتها في [موقع JSONPlaceholder](https://jsonplaceholder.typicode.com/).

## إعداد البيئة وتثبيت Requests

أنشئ مجلد المشروع وبيئته الافتراضية ثم ثبّت مكتبة Requests:

```bash
mkdir api_report
cd api_report
python -m venv .venv
```

فعّل البيئة وفق نظامك، ثم:

```bash
python -m pip install requests
python -m pip freeze > requirements.txt
```

تجعل Requests التعامل مع HTTP أوضح من بناء الطلب يدوياً. لا تضع بيانات اعتماد في الكود؛ استخدم متغيرات البيئة عند الحاجة إلى مفاتيح أو رموز وصول. في هذا المثال لا نحتاج إلى مفتاح API.

## كتابة طلب HTTP والتحقق من الاستجابة

أنشئ ملف `app.py` واكتب دالة جلب البيانات:

```python
import requests

API_URL = "https://jsonplaceholder.typicode.com/posts"

def fetch_posts():
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    posts = response.json()

    if not isinstance(posts, list):
        raise ValueError("الاستجابة يجب أن تكون قائمة")
    return posts
```

حدد مهلة `timeout` حتى لا ينتظر البرنامج إلى ما لا نهاية، واستدعِ `raise_for_status()` لرفع استثناء عند حالة HTTP غير ناجحة. لا تفترض أن `response.json()` تنجح دائماً؛ قد تكون الاستجابة ليست JSON صالحاً. كما أن نجاح تحليل JSON لا يضمن أن كل عنصر يحوي الحقول المطلوبة.

| الخطوة | ما نتحقق منه | سبب التحقق |
|---|---|---|
| الاتصال | مهلة ونجاح HTTP | اكتشاف انقطاع الشبكة وأخطاء الخادم |
| التحويل | صلاحية JSON | رفض النص غير القابل للتحليل |
| البنية | أن الجذر قائمة | حماية من شكل استجابة غير متوقع |
| الحقول | وجود العنوان والمعرّف | تجنب أخطاء البيانات الناقصة |

## تحليل البيانات وحفظ تقرير JSON

أضف دالة تلخص عدد المنشورات وتختار عينة من العناوين، ثم تحفظ النتيجة:

```python
import json
from pathlib import Path

def build_report(posts):
    titles = []
    for post in posts:
        if not isinstance(post, dict):
            continue
        title = post.get("title")
        if isinstance(title, str) and title.strip():
            titles.append(title.strip())

    return {
        "total_posts": len(posts),
        "valid_titles": len(titles),
        "sample_titles": titles[:5],
    }

def save_report(report):
    Path("report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
```

تستخدم الدالة `get()` لتجنب خطأ المفتاح المفقود، وتتحقق من أن العنوان نص غير فارغ. وتعيد `build_report()` قاموساً يمكن تحويله إلى JSON كما تعلمت في [درس الملفات وJSON والاستثناءات](/python/07-python-files-json-errors/). إذا أردت ترتيب العناوين أو إزالة التكرار، استخدم [القوائم والمجموعات والقواميس](/python/05-python-collections/) بالطريقة المناسبة.

## تشغيل المشروع ومعالجة الأخطاء واختباره

أكمل الملف بنقطة دخول واضحة:

```python
def main():
    try:
        posts = fetch_posts()
        report = build_report(posts)
        save_report(report)
        print(f"تم حفظ تقرير يضم {report['total_posts']} منشوراً.")
    except requests.Timeout:
        print("انتهت مهلة الاتصال. حاول لاحقاً.")
    except requests.RequestException as error:
        print(f"تعذر جلب البيانات: {error}")
    except (ValueError, json.JSONDecodeError) as error:
        print(f"بيانات الاستجابة غير صالحة: {error}")
    except OSError as error:
        print(f"تعذر حفظ التقرير: {error}")

if __name__ == "__main__":
    main()
```

شغّل `python app.py`. عند نجاح الاتصال سيظهر تأكيد بحفظ التقرير، ويمكنك فتح `report.json` لمعاينة العدد والعناوين. اختبر أيضاً حالات الفشل: افصل الاتصال، أو غيّر العنوان مؤقتاً إلى مسار غير موجود، أو مرّر قائمة تحتوي عناصر لا تتضمن `title`. افصل منطق التحليل عن الاتصال حتى تستطيع اختباره دون الاعتماد على الإنترنت، واكتب اختبارات للدالة `build_report()` باستخدام `unittest` كما في [درس الاختبارات](/python/09-python-packages-venv-testing/). إذا احتجت إلى تنظيم دوال أكثر، ضعها في وحدات مستقلة كما شرح [درس الدوال والوحدات](/python/06-python-functions-modules/).

## الخلاصة ومراجع API الرسمية

أصبح لديك مسار عمل كامل: طلب HTTP بمهلة، فحص الحالة، تحليل JSON، التحقق من بنية البيانات، بناء تقرير، ثم حفظه ومعالجة أخطاء الشبكة والملفات. في مشروع حقيقي أضف سجلات، واختبارات آلية، وإعدادات قابلة للتغيير، واحترم شروط استخدام الخدمة وحدود الطلبات.

راجع [توثيق Requests](https://requests.readthedocs.io/en/latest/user/quickstart/) لفهم الطلبات والاستجابات والمهل والاستثناءات، و[توثيق json في Python](https://docs.python.org/3/library/json.html) لتفاصيل التحويل، و[مرجع HTTP في MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status) لفهم رموز الحالة.

<!-- article-quality: no-educational-image-needed — دورة الطلب والتحقق والتحليل والحفظ موضحة في أقسام متتابعة مع كود كامل؛ الصورة لن تضيف معلومات قابلة للتنفيذ. -->
