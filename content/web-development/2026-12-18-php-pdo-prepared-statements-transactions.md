---
date: "2026-12-18T16:00:00+00:00"
title: "التعامل الآمن مع قواعد البيانات في PHP باستخدام PDO"
description: "استخدم PDO وPrepared Statements والمعاملات وإدارة الاتصالات لبناء طبقة بيانات آمنة وقابلة للصيانة في PHP."
aliases:
  - "/blog/articles/2026-12-18-php-pdo-prepared-statements-transactions.html"
url: "/web-development/2026-12-18-php-pdo-prepared-statements-transactions/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["PHP", "PDO", "Prepared Statements", "MySQL", "Transactions", "Database Security", "تطوير الويب والبرمجة"]
type: blog
draft: false
---

طبقة الوصول إلى قاعدة البيانات من أكثر أجزاء تطبيق PHP حساسية؛ فهي تتعامل مع مدخلات المستخدم والبيانات الخاصة وقواعد العمل. استخدام PDO وحده لا يجعل التطبيق آمناً تلقائياً، لكن إعداد اتصال واضح، واستعمال Prepared Statements، والتحكم في المعاملات، والتعامل المنضبط مع الأخطاء يقلل أخطاء شائعة ويجعل الكود أسهل في الاختبار والصيانة.

## أنشئ اتصال PDO بإعدادات واضحة

استخدم DSN يحدد نوع قاعدة البيانات والترميز، واضبط وضع الأخطاء والاسترجاع الافتراضي. اجعل بيانات الاتصال في متغيرات بيئة أو مخزن أسرار، ولا تضع كلمة المرور في المستودع أو داخل ملفات منشورة.

```php
<?php
declare(strict_types=1);

$dsn = sprintf(
    'mysql:host=%s;dbname=%s;charset=utf8mb4',
    getenv('DB_HOST') ?: '127.0.0.1',
    getenv('DB_NAME') ?: 'app'
);

$pdo = new PDO(
    $dsn,
    getenv('DB_USER') ?: '',
    getenv('DB_PASSWORD') ?: '',
    [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        PDO::ATTR_EMULATE_PREPARES => false,
    ]
);
```

في الإنتاج لا تستخدم قيماً افتراضية صامتة لبيانات الاعتماد؛ اجعل التطبيق يفشل برسالة تشغيل داخلية واضحة إذا كانت الإعدادات المطلوبة غائبة. المثال يوضح خيارات PDO ولا يغني عن إدارة إعدادات البيئة والتحقق منها.

## استخدم Prepared Statements لكل قيمة

لا تدمج مدخلات المستخدم داخل SQL باستخدام concatenation. مرر القيم كمعلمات مرتبطة:

```php
$stmt = $pdo->prepare(
    'SELECT id, email, display_name FROM users WHERE email = :email LIMIT 1'
);
$stmt->execute(['email' => $email]);
$user = $stmt->fetch();
```

تساعد الاستعلامات المحضرة على فصل بنية SQL عن قيم البيانات، ما يقلل خطر SQL Injection. لا يمكن عادةً تمرير اسم جدول أو عمود أو كلمة ORDER BY كمعلمة قيمة؛ إذا احتجت اختيار عمود ديناميكي، استخدم allowlist ثابتة ثم أدرج الاسم المختار بعد مطابقته مع القائمة.

لا تعتبر escaping اليدوي بديلاً عن Prepared Statements. ولا تمرر كائن الطلب كاملاً إلى طبقة البيانات؛ اختر الحقول المسموحة صراحة حتى لا يستطيع المستخدم تعديل حقول داخلية مثل الدور أو مالك السجل.

## افهم أنواع المعلمات وحدودها

اربط القيم بأنواع مناسبة عندما يكون ذلك مهماً، مثل PDO::PARAM_INT للمعرفات الصحيحة. تحقق من المدخلات قبل الوصول إلى SQL؛ Prepared Statements تمنع حقن بنية الاستعلام لكنها لا تضمن أن القيمة منطقية أو أن المستخدم يملك السجل. تحقق من الصلاحية ونطاق القيمة في طبقة الخدمة.

| الحالة | الأسلوب | ما يجب الانتباه إليه |
|---|---|---|
| قيمة نصية أو بريد | Placeholder وربط قيمة | تحقق من الطول والصيغة |
| معرف رقمي | تحقق من العدد ثم ربطه | لا تعتمد على التحويل الصامت |
| اسم عمود ديناميكي | Allowlist ثابتة | لا تمرره كـ placeholder |
| مجموعة IN | placeholder مستقل لكل عنصر | لا تدمج القائمة كنص SQL |
| تحديث مورد | Prepared Statement + تحقق صلاحية | افحص ملكية المورد أولاً |

## استخدم المعاملات للعمليات المترابطة

عندما تتطلب العملية أكثر من تغيير يجب أن ينجح معاً، استخدم Transaction. مثال: إنشاء طلب ثم إضافة عناصره وتحديث مخزون المنتج. إذا فشل جزء، تراجع عن التغييرات بدلاً من ترك بيانات جزئية.

```php
try {
    $pdo->beginTransaction();

    $order = $pdo->prepare(
        'INSERT INTO orders (customer_id, status) VALUES (:customer_id, :status)'
    );
    $order->execute([
        'customer_id' => $customerId,
        'status' => 'pending',
    ]);

    $orderId = (int) $pdo->lastInsertId();

    $item = $pdo->prepare(
        'INSERT INTO order_items (order_id, product_id, quantity) VALUES (:order_id, :product_id, :quantity)'
    );
    $item->execute([
        'order_id' => $orderId,
        'product_id' => $productId,
        'quantity' => $quantity,
    ]);

    $pdo->commit();
} catch (Throwable $error) {
    if ($pdo->inTransaction()) {
        $pdo->rollBack();
    }
    throw $error;
}
```

المعاملات تعتمد على محرك التخزين وجدول يدعمها، مثل InnoDB في MySQL. لا تبق المعاملة مفتوحة أثناء اتصال HTTP خارجي أو انتظار المستخدم؛ فهذا قد يحجز أقفالاً وموارد مدة طويلة. فكر في ترتيب الأقفال وإعادة المحاولة المدروسة عند deadlock.

## تعامل مع الأخطاء دون كشف التفاصيل

فعّل Exception Mode حتى لا تضطر إلى فحص قيمة false بعد كل استعلام. التقط الاستثناء عند الحد المناسب للتطبيق، وسجل رمز الخطأ والسياق الضروري دون كلمات مرور أو بيانات حساسة أو نصوص SQL التي قد تتضمن قيماً خاصة. أرسل للمستخدم رسالة عامة ومعرف تتبع، ولا تعرض DSN أو stack trace في الإنتاج.

لا تلتقط كل Exception ثم تتجاهله؛ إخفاء الفشل قد يجعل التطبيق يعرض نجاحاً زائفاً. قرر هل الخطأ قابل للمعالجة مثل تعارض قيمة فريدة، أم يجب أن ينتقل إلى معالج الأخطاء العام.

## أدر الاتصالات والاختبارات بعناية

أنشئ اتصالاً وفق دورة حياة الطلب أو نمط حقن اعتماديات واضح. لا تفتح اتصالاً جديداً لكل استعلام. في تطبيقات PHP التقليدية قد ينتهي الطلب بإغلاق الموارد تلقائياً؛ أما البيئات طويلة التشغيل فتحتاج إدارة أوضح لدورة الاتصال وإعادة الاتصال. لا تخلط اتصال التطوير باتصال الإنتاج.

اختبر طبقة البيانات على قاعدة اختبار مستقلة، مع بيانات seed قابلة لإعادة الإنشاء. غط حالات السجل الموجود وغير الموجود، وتعارض UNIQUE، وفشل عملية داخل transaction، وrollback، ومدخلات غير صالحة. راجع أيضاً مخطط الجداول والفهارس؛ فالكود الآمن قد يبقى بطيئاً إذا كان الاستعلام لا يستفيد من فهرس مناسب.

لربط هذا الدليل بسياق التطبيق، راجع [تخطيط تطبيق PHP قبل تصميم قاعدة البيانات](/blog/articles/php-application-architecture-planning.html)، و[حماية نماذج PHP من SQL Injection وCSRF](/blog/articles/secure-php-forms-input-validation.html)، و[تصميم جداول MySQL وعلاقات تحافظ على سلامة البيانات](/blog/articles/mysql-schema-relational-data-design.html).

## المصادر الرسمية

- [PHP Manual: PDO](https://www.php.net/manual/en/book.pdo.php) — واجهة الوصول إلى قواعد البيانات في PHP.
- [PHP Manual: Prepared Statements](https://www.php.net/manual/en/pdo.prepared-statements.php) — إعداد الاستعلامات وربط المعلمات.
- [PHP Manual: Transactions](https://www.php.net/manual/en/pdo.transactions.php) — بدء المعاملة واعتمادها والتراجع عنها.

**الكلمات المفتاحية والمفاهيم الدلالية:** PHP PDO، PDO MySQL، Prepared Statements، SQL Injection، Parameter Binding، Database Transactions، Commit، Rollback، Deadlock، Connection Management، Exception Handling، Repository Layer.
