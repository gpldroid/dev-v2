---
title: "Authentication وAuthorization في Python: بناء نظام آمن لإدارة الهوية والصلاحيات"
description: "Authentication وAuthorization في Python: بناء نظام آمن لإدارة الهوية والصلاحيات مع شرح عملي وأمثلة Python قابلة للتنفيذ وأخطاء شائعة ومراجع رسمية."
date: 2026-12-31
draft: false
url: "/python/39-python-api-authentication-authorization/"
authors: ["عماد لمراني"]
author: "عماد لمراني"
categories: ["Python", "البرمجة", "دروس احترافية"]
tags: ["Python", "بايثون", "api authentication authorization", "برمجة احترافية"]
series: ["Python من الصفر إلى التطبيق"]
weight: 39
---

# Authentication وAuthorization في Python: بناء نظام آمن لإدارة الهوية والصلاحيات

## 1. مدخل إلى الموضوع

Authentication وAuthorization في Python: بناء نظام آمن لإدارة الهوية والصلاحيات. لا يكفي حفظ أسماء الأدوات؛ الأهم فهم المشكلة التي تحلها وحدودها والأثر الذي تتركه في تصميم البرنامج. يركز هذا الدرس على قرارات عملية قابلة للنقل إلى مشروع حقيقي.

## 2. المفاهيم والآلية الأساسية

Authentication تثبت الهوية، وAuthorization تقرر ما يسمح به المستخدم. Cookies تحتاج Secure وHttpOnly وSameSite وتقييم CSRF. Bearer token يحتاج حماية وتدوير وانتهاء.

| الجانب | الاعتبار |
|---|---|
| الهدف | معالجة مشكلة محددة بوضوح |
| التصميم | فصل المسؤوليات وتحديد العقد |
| الجودة | اختبار الحالات العادية والحدية |
| التشغيل | قياس السلوك ومراقبة الفشل |

## 3. مثال تطبيقي قابل للتنفيذ

جرّب المثال في ملف مستقل، ثم غيّر المدخلات عمداً ولاحظ طريقة استجابة البرنامج.

~~~python
class ForbiddenError(Exception): pass
def ensure_can_edit(user, document):
    if user.id != document.owner_id and not user.is_admin:
        raise ForbiddenError("forbidden")
def update_document(user, document, title):
    ensure_can_edit(user, document)
    document.title = title
~~~

## 4. التطبيق في مشروع حقيقي

تحقق من كلمة المرور بمكتبة موثوقة ولا تخزن النص الأصلي. افحص ملكية المورد في كل عملية، ولا تعتبر إخفاء عناصر الواجهة حماية.

للتوسع في السياق نفسه، اقرأ [Decorators](/python/11-python-decorators/)، و[المشروع السابق](/python/25-python-integrated-project/)، و[OOP](/python/08-python-oop/).

## 5. الأخطاء الشائعة واعتبارات الجودة

لا تعتمد على المثال المختصر بوصفه نظام إنتاج متكاملاً. تحقق من صحة المدخلات، وحدد حدود الموارد، واختبر حالات الفشل، ولا تخفِ الاستثناءات لمجرد استمرار البرنامج. راجع توافق الأمثلة مع إصدار Python والمكتبة المستخدمة.

## 6. الخلاصة والمراجع

حوّل المفهوم إلى ممارسة صغيرة، ثم اختبره قبل إدخاله إلى التطبيق. اكتب الكود بحيث يستطيع مطور آخر فهم سبب اختيارك، وحدد ما هو تعليمي وما يحتاج إلى إعداد إنتاجي. للمراجعة: [التوثيق الرسمي](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)، و[مرجع متخصص](https://fastapi.tiangolo.com/tutorial/security/).

<!-- article-quality: no-educational-image-needed — الجداول والأمثلة البرمجية والنص الإجرائي هي الوسيلة التعليمية الأنسب لهذا الموضوع. -->
