---
title: "البرمجة كائنية التوجه في Python: الأصناف والكائنات"
description: "افهم الأصناف والكائنات والخصائص والطرق ووراثة الأصناف والتركيب، وتعلم متى تكون البرمجة كائنية التوجه مناسبة."
date: 2026-12-30
draft: false
url: "/python/08-python-oop/"
authors: ["عماد لمراني"]
author: "عماد لمراني"
categories: ["Python", "البرمجة", "تعلم البرمجة"]
tags: ["Python", "بايثون", "OOP", "البرمجة كائنية التوجه", "class"]
series: ["Python من الصفر إلى التطبيق"]
weight: 8
---

# البرمجة كائنية التوجه في Python: الأصناف والكائنات

البرمجة كائنية التوجه (OOP) أسلوب لتنظيم البرنامج حول كائنات تجمع البيانات والسلوك المرتبط بها. لا تحتاج إلى الأصناف في كل سكربت؛ لكنها تصبح مفيدة عندما يمثل البرنامج مفاهيم لها حالة وعمليات متكررة، مثل حساب بنكي أو طلب شراء أو مستخدم. ستستفيد من فهم [القواميس والقوائم](/python/05-python-collections/) قبل بناء كائنات تمثل بيانات أكثر تنظيماً، ومن [الدوال والوحدات](/python/06-python-functions-modules/) لفهم الطرق وتقسيم الملفات.

## الصنف والكائن وتهيئة الحالة

الصنف (class) قالب يحدد الخصائص والطرق، والكائن (instance) نسخة منشأة من ذلك الصنف. تستخدم `__init__` لتهيئة حالة الكائن، ويشير `self` إلى النسخة الحالية:

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

book = Product("تعلم Python", 80)
print(book.name)
print(book.price)
```

تُخزن `name` و`price` كخصائص على الكائن. اسم `self` اصطلاح متبع ويجب أن يكون أول معامل في الطرق العادية داخل الصنف. لا تكتب `self` عند استدعاء الطريقة من الكائن؛ Python تمرره تلقائياً.

## الخصائص والطرق وتمثيل الكائن

الطريقة دالة معرفة داخل الصنف وتعمل عادة على حالة الكائن. يمكن إضافة طريقة تحسب قيمة مشتقة:

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def price_after_discount(self, rate):
        return self.price * (1 - rate)

item = Product("لوحة مفاتيح", 200)
print(item.price_after_discount(0.10))  # 180.0
```

يمكن تعريف `__str__` لتمثيل مفهوم للكائن عند طباعته، و`__repr__` لتمثيل مفيد أثناء التصحيح. اجعل أسماء الطرق تصف الأفعال، وحافظ على واجهة صغيرة بدلاً من كشف تفاصيل داخلية لا يحتاج إليها المستخدم.

## الوراثة وإعادة استخدام السلوك

تسمح الوراثة بإنشاء صنف فرعي يرث خصائص وطرق صنف أساسي، ويمكنه تخصيص السلوك. استخدم `super()` لاستدعاء تهيئة الصنف الأب:

```python
class User:
    def __init__(self, name):
        self.name = name

    def describe(self):
        return f"المستخدم: {self.name}"

class Admin(User):
    def describe(self):
        return f"المدير: {self.name}"

admin = Admin("هند")
print(admin.describe())
```

الناتج: `المدير: هند`. لا تلجأ إلى الوراثة لمجرد مشاركة بضعة أسطر؛ الوراثة تعبّر عن علاقة «هو نوع من». إذا كان الكائن يحتوي كائناً آخر فغالباً يكون التركيب (composition) أوضح.

| الأسلوب | العلاقة | متى يناسب؟ |
|---|---|---|
| الوراثة | «هو نوع من» | تخصص حقيقي لسلوك مشترك |
| التركيب | «يملك/يستخدم» | تجميع مكونات مستقلة |
| دوال مستقلة | لا تتطلب حالة | عمليات بسيطة على مدخلات |

## التغليف والخصائص واختيار التصميم

تسمح Python بالوصول إلى سمات الكائن، لكن الاسم الذي يبدأ بشرطتين سفليتين مثل `__balance` يخضع لتحويل الاسم (name mangling) لتقليل التصادم، وليس آلية خصوصية صارمة. الشرطة السفلية الواحدة `_balance` إشارة اصطلاحية إلى أن السمة داخلية.

يمكن استخدام `@property` لتقديم واجهة قراءة أو تحقق مع الاحتفاظ بصياغة الوصول كخاصية:

```python
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("درجة الحرارة أقل من الصفر المطلق")
        self._celsius = value
```

لا تضف أصنافاً لمجرد أن OOP تبدو متقدمة؛ إذا كانت البيانات بسيطة والعمليات قليلة فقد يكون القاموس والدوال كافيين. اجعل كل صنف يمثل مسؤولية واضحة، وتجنب الأصناف الضخمة ذات المهام المتعددة.

## تطبيق عملي: حساب بنكي صغير

المثال التالي يضم حالة ورصيداً وعمليات إيداع وسحب مع التحقق من القيم:

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("الرصيد الابتدائي غير صالح")
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("يجب أن يكون الإيداع موجباً")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0 or amount > self._balance:
            raise ValueError("قيمة السحب غير صالحة")
        self._balance -= amount

account = BankAccount("ليلى", 100)
account.deposit(50)
account.withdraw(30)
print(account.balance)  # 120
```

جرّب سحب مبلغ أكبر من الرصيد، ثم أضف طريقة لتحويل مبلغ بين حسابين. قسّم الصنف إلى وحدة مستقلة عندما يكبر المشروع، وأضف اختبارات للحالات الطبيعية والحدية كما في [درس البيئات الافتراضية والاختبارات](/python/09-python-packages-venv-testing/). إذا احتجت إلى حفظ الحسابات، استخدم نمط الملفات وJSON من [الدرس السابع](/python/07-python-files-json-errors/).

## الخلاصة ومراجع البرمجة الكائنية

الصنف يصف بنية وسلوكاً، والكائن نسخة لها حالة مستقلة. استخدم الوراثة عندما توجد علاقة تخصص منطقية، والتركيب عندما تجمع مكونات، و`property` عندما تحتاج إلى التحقق عند قراءة أو تعديل سمة. البساطة أهم من إدخال OOP في كل موضع.

راجع [الفصول الرسمية حول الأصناف](https://docs.python.org/3/tutorial/classes.html) و[نموذج البيانات في Python](https://docs.python.org/3/reference/datamodel.html) لفهم الطرق الخاصة وسلوك الكائنات.

<!-- article-quality: no-educational-image-needed — العلاقة بين الصنف والكائن والوراثة موضحة بأمثلة برمجية مباشرة، بينما مخطط UML مبسط قد يخفي تفاصيل التنفيذ المهمة للمبتدئ. -->
