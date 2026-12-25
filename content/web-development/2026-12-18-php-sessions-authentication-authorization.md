---
date: "2026-12-18T11:00:00+00:00"
title: "إدارة جلسات PHP والمصادقة والصلاحيات بطريقة آمنة"
description: "تعلم إعداد جلسات PHP وتسجيل الدخول والخروج وحماية الصفحات ومراجعة الصلاحيات مع أمثلة عملية."
aliases:
  - "/blog/articles/2026-12-18-php-sessions-authentication-authorization.html"
url: "/web-development/2026-12-18-php-sessions-authentication-authorization/"
authors: ["عماد لمراني"]
categories: ["أمن المواقع والتطبيقات"]
tags: ["PHP", "Sessions", "Authentication", "Authorization", "Password Hashing", "أمن المواقع والتطبيقات"]
type: blog
draft: false
---

تسجيل الدخول ليس مجرد مقارنة اسم مستخدم بكلمة مرور ثم إظهار لوحة التحكم. التطبيق يحتاج إلى إثبات هوية المستخدم، وحفظ هذه الهوية بطريقة آمنة بين الطلبات، ثم التحقق من صلاحية كل عملية يريد تنفيذها.

يفصل هذا الدليل بين ثلاثة مفاهيم: المصادقة Authentication لمعرفة من المستخدم، والجلسة Session للاحتفاظ بحالة تسجيل الدخول، والتفويض Authorization لتحديد ما يسمح لهذا المستخدم بفعله. الأمثلة موجهة إلى PHP حديثة، وتحتاج إلى دمجها مع قاعدة بيانات وإعدادات الخادم الفعلية قبل نشرها.

## 1. خزّن كلمات المرور كقيم مجزأة

لا تحفظ كلمة المرور الأصلية في قاعدة البيانات، ولا تستخدم تشفيراً قابلاً للعكس لهذا الغرض. استخدم واجهات PHP المخصصة لتجزئة كلمات المرور والتحقق منها:

```php
$hash = password_hash($password, PASSWORD_DEFAULT);

if (password_verify($submittedPassword, $user['password_hash'])) {
    // كلمة المرور صحيحة
}
```

اجعل عمود كلمة المرور قادراً على استيعاب طول التجزئة الذي تنتجه PHP؛ استخدام `VARCHAR(255)` خيار شائع. لا تقارن التجزئات يدوياً، لأن الخوارزمية تتضمن آلية التحقق المناسبة. عند نجاح تسجيل الدخول، يمكن فحص `password_needs_rehash` لتحديث التجزئة عند تغير الإعدادات أو الخوارزمية الافتراضية.

## 2. اضبط خصائص Cookie قبل بدء الجلسة

يجب ضبط خصائص Cookie قبل استدعاء `session_start`:

```php
<?php
declare(strict_types=1);

session_set_cookie_params([
    'lifetime' => 0,
    'path' => '/',
    'domain' => '',
    'secure' => true,
    'httponly' => true,
    'samesite' => 'Lax',
]);

session_start();
```

هذا الإعداد يفترض أن التطبيق يعمل عبر HTTPS. في بيئة تطوير محلية عبر HTTP قد تحتاج إلى إعداد منفصل، لكن لا تجعل Cookie غير آمنة في بيئة الإنتاج.

- `secure`: يمنع إرسال Cookie عبر اتصال HTTP غير مشفر.
- `httponly`: يمنع JavaScript من قراءة Cookie مباشرة.
- `samesite`: يقلل بعض سيناريوهات إرسال Cookie عبر المواقع، لكنه لا يغني عن حماية CSRF.
- `lifetime`: القيمة صفر تجعل Cookie مرتبطة بجلسة المتصفح، ولا تعني أن جلسة الخادم لا تحتاج إلى انتهاء صلاحية.

ضع تهيئة الجلسة في ملف مركزي يتم تحميله قبل أي إخراج HTML أو مسافات قد ترسل Headers.

## 3. أعد توليد معرّف الجلسة بعد تسجيل الدخول

تغيير معرّف الجلسة بعد نجاح المصادقة يساعد على منع Session Fixation. مثال مبسط بعد التحقق من كلمة المرور:

```php
if (password_verify($submittedPassword, $user['password_hash'])) {
    session_regenerate_id(true);

    $_SESSION['user_id'] = (int) $user['id'];
    $_SESSION['role'] = (string) $user['role'];
    $_SESSION['authenticated_at'] = time();

    header('Location: /dashboard.php', true, 303);
    exit;
}
```

لا تخزن كلمة المرور أو تجزئتها داخل الجلسة. احتفظ بأقل قدر من البيانات اللازمة، واسترجع البيانات الحساسة أو المتغيرة من قاعدة البيانات عند الحاجة. ينبغي أن يكون الاستعلام عن المستخدم آمناً باستخدام Prepared Statements، ولا تدمج مدخلات المستخدم مباشرة في SQL.

## 4. احم الصفحات من الوصول غير المصرح

أنشئ دالة مركزية للتحقق من تسجيل الدخول:

```php
function requireLogin(): int
{
    $userId = $_SESSION['user_id'] ?? null;

    if (!is_int($userId) || $userId <= 0) {
        header('Location: /login.php', true, 303);
        exit;
    }

    return $userId;
}
```

ثم استدعها في بداية كل صفحة خاصة، قبل إخراج HTML:

```php
<?php
require __DIR__ . '/bootstrap.php';

$userId = requireLogin();
```

لا تعتمد على إخفاء رابط لوحة التحكم في الواجهة؛ يجب أن يتحقق الخادم من الصلاحية في كل طلب، بما في ذلك طلبات AJAX ونقاط API.

## 5. افصل الأدوار عن هوية المستخدم

وجود مستخدم مسجل لا يعني أنه مدير. اكتب دالة واضحة للتحقق من الدور:

```php
function requireRole(string ...$allowedRoles): void
{
    $role = $_SESSION['role'] ?? null;

    if (!is_string($role) || !in_array($role, $allowedRoles, true)) {
        http_response_code(403);
        exit('Forbidden');
    }
}
```

مثلاً، صفحة إدارة المستخدمين يمكن أن تستدعي:

```php
requireLogin();
requireRole('admin');
```

هذا مثال مبسط. في الأنظمة التي تتغير فيها الأدوار باستمرار، لا تجعل قيمة الدور في الجلسة مصدراً نهائياً للحقيقة؛ تحقق من الصلاحية الحالية في قاعدة البيانات أو من طبقة صلاحيات مركزية. ويفضل أن تكون الصلاحيات مرتبطة بالعملية والموارد، لا باسم الصفحة فقط.

## 6. أضف حماية CSRF للطلبات التي تغير البيانات

Cookie الجلسة قد تُرسل تلقائياً مع الطلبات، لذلك يجب حماية العمليات التي تنشئ أو تعدل أو تحذف بياناتاً. أنشئ رمزاً عشوائياً في الجلسة:

```php
function csrfToken(): string
{
    if (!isset($_SESSION['csrf_token'])) {
        $_SESSION['csrf_token'] = bin2hex(random_bytes(32));
    }

    return $_SESSION['csrf_token'];
}

function verifyCsrfToken(?string $submittedToken): void
{
    $storedToken = $_SESSION['csrf_token'] ?? '';

    if (
        !is_string($submittedToken) ||
        !is_string($storedToken) ||
        $storedToken === '' ||
        !hash_equals($storedToken, $submittedToken)
    ) {
        http_response_code(419);
        exit('Invalid CSRF token');
    }
}
```

أرسل الرمز في حقل مخفي داخل النموذج، ثم تحقّق منه على الخادم قبل تنفيذ العملية. لا تستخدم GET لتنفيذ تغييرات في البيانات.

## 7. نفذ تسجيل الخروج وإنهاء الجلسة

تسجيل الخروج يجب أن يمسح بيانات الجلسة ويزيل Cookie إن كانت الجلسات تستخدمها:

```php
function logout(): void
{
    $_SESSION = [];

    if (ini_get('session.use_cookies')) {
        $params = session_get_cookie_params();

        setcookie(session_name(), '', [
            'expires' => time() - 42000,
            'path' => $params['path'],
            'domain' => $params['domain'],
            'secure' => $params['secure'],
            'httponly' => $params['httponly'],
            'samesite' => $params['samesite'] ?? 'Lax',
        ]);
    }

    session_destroy();
}
```

اجعل عملية الخروج عبر POST مع التحقق من CSRF، ثم أعد توجيه المستخدم إلى صفحة عامة. لا تجعل فتح رابط GET كافياً لتسجيل الخروج.

فكر أيضاً في انتهاء صلاحية الخمول والمدة القصوى للجلسة، مع مراعاة تحديث وقت النشاط بطريقة لا تسمح بإبقاء الجلسة مفتوحة إلى الأبد.

## 8. قائمة مراجعة قبل النشر

- كلمات المرور مجزأة عبر `password_hash` ويفحصها `password_verify`.
- Cookie تحمل Secure وHttpOnly وSameSite المناسب.
- يتم تجديد Session ID بعد تسجيل الدخول وتغيير مستوى الصلاحية.
- كل صفحة خاصة تتحقق من هوية المستخدم على الخادم.
- كل عملية إدارية تتحقق من الصلاحية المطلوبة.
- النماذج التي تغير البيانات محمية برمز CSRF.
- تسجيل الخروج يمسح بيانات الجلسة وCookie.
- لا تظهر تفاصيل الأخطاء أو بيانات الجلسات في السجلات العامة.

إذا كنت تبني طبقة النماذج من البداية، راجع أيضاً [حماية نماذج PHP من SQL Injection وCSRF](/blog/articles/secure-php-forms-input-validation.html)؛ فسلامة الجلسات لا تعوض التحقق من المدخلات والاستعلامات الآمنة.

## مقارنة آليات حفظ حالة المستخدم والتحكم في الوصول

| الآلية | وظيفتها | المزايا | القيود والمخاطر |
|---|---|---|---|
| Session على الخادم | الاحتفاظ بحالة تسجيل الدخول بين الطلبات | يمكن إبطالها والتحكم ببياناتها من الخادم | تحتاج إلى إعداد Cookie وانتهاء صلاحية وتخزين جلسات مناسب |
| Cookie لدى المتصفح | نقل معرّف الجلسة أو تفضيلات غير حساسة | تُرسل تلقائياً وفق خصائصها | لا تخزن فيها أسرار أو صلاحيات موثوقة، ويجب ضبط Secure وHttpOnly وSameSite |
| قاعدة البيانات | حفظ الحسابات والأدوار والصلاحيات الدائمة | مصدر مركزي قابل للتدقيق والتحديث | تتطلب استعلامات آمنة وإدارة اتساق الجلسة مع تغيّر الصلاحيات |
| Authentication | التحقق من هوية المستخدم | يثبت من قام بتسجيل الدخول | لا يمنح تلقائياً حق تنفيذ كل العمليات |
| Authorization | التحقق من الإذن على مورد أو عملية | يطبق مبدأ أقل صلاحية | يجب تنفيذه على الخادم في كل طلب حساس |

**قاعدة عملية:** استخدم Session لحفظ معرّف المستخدم وحالة المصادقة بأقل قدر ممكن، واحتفظ بالحساب والصلاحيات في مصدر موثوق على الخادم. لا تعتبر قيمة الدور المخزنة في المتصفح أو إخفاء زر في الواجهة بديلاً عن فحص الإذن.

## روابط داخلية لمواضيع مرتبطة

- لتأمين النماذج والاستعلامات التي تستخدمها عملية تسجيل الدخول، راجع [حماية نماذج PHP والتحقق من المدخلات](/blog/articles/secure-php-forms-input-validation.html).
- لفهم إدارة أدوار المستخدمين في نظام إدارة محتوى شائع، اقرأ [تأمين WordPress والصلاحيات وحماية تسجيل الدخول](/blog/articles/2026-12-18-wordpress-login-roles-hardening.html).
- إذا كانت واجهة تسجيل الدخول تتعرض لطلبات آلية متكررة، راجع [إعداد Cloudflare WAF وRate Limiting](/blog/articles/2026-12-18-cloudflare-waf-rate-limiting-practical.html).

## مراجع رسمية موثوقة

- [PHP Manual: Session Security Management](https://www.php.net/manual/en/features.session.security.management.php) — إدارة معرّف الجلسة وانتهاء الصلاحية والحماية.
- [PHP Manual: session_regenerate_id](https://www.php.net/manual/en/function.session-regenerate-id.php) — تحديث معرّف الجلسة والاعتبارات المرتبطة به.
- [PHP Manual: password_hash](https://www.php.net/manual/en/function.password-hash.php) — تخزين كلمات المرور كتجزئات آمنة.

ترتبط مفاهيم **PHP Sessions** و**Session Fixation** و**Session Cookie** و**Authentication** و**Authorization** و**Role-Based Access Control (RBAC)** ببعضها، لكنها ليست مترادفات؛ التفريق بينها يحسن تصميم تسجيل الدخول والتحكم في الصلاحيات.


## الخلاصة

الأمان هنا سلسلة مترابطة: تخزين آمن لكلمات المرور، إعداد Cookie وجلسة مناسبة، تجديد معرّف الجلسة بعد المصادقة، ثم تحقق مستقل من الصلاحيات لكل عملية. لا تعتمد على الواجهة لإخفاء الوظائف، ولا تعتبر تسجيل الدخول إذناً مفتوحاً لكل شيء. اختبر الحالات المسموحة والمرفوضة على الخادم قبل إطلاق التطبيق.
