---
date: "2026-12-18T15:00:00+00:00"
title: "تصميم REST API باستخدام Node.js وExpress من المسار إلى الاستجابة"
description: "خطوات عملية لبناء REST API واضحة في Node.js: تنظيم المسارات، دلالات HTTP، التحقق من المدخلات، وتوحيد معالجة الأخطاء."
aliases:
  - "/blog/articles/2026-12-18-nodejs-rest-api-design-validation-errors.html"
url: "/web-development/2026-12-18-nodejs-rest-api-design-validation-errors/"
authors: ["عماد لمراني"]
categories: ["أدوات المطورين"]
tags: ["Node.js", "REST API", "Express", "HTTP", "Zod", "Backend", "تطوير الويب والبرمجة"]
type: blog
draft: false
---

بناء REST API قابلة للصيانة لا يبدأ بكتابة مسارات كثيرة، بل بتحديد الموارد التي يقدمها التطبيق، والعمليات المسموح بها عليها، وشكل الاستجابة الذي يمكن للعميل الاعتماد عليه. في هذا الدليل نركز على تصميم واجهة API باستخدام Node.js وExpress: تسمية الموارد، اختيار HTTP Status Codes، التحقق من المدخلات، وفصل معالجة الأخطاء عن منطق العمل.

## ابدأ بنموذج الموارد

في REST تمثل عناوين URL الموارد، بينما يحدد HTTP method العملية المطلوبة. استخدم أسماء موارد بصيغة الجمع، واجعل المسار يعبر عن الشيء لا عن الفعل:

- `GET /api/v1/products` لعرض قائمة المنتجات.
- `GET /api/v1/products/:id` لقراءة منتج محدد.
- `POST /api/v1/products` لإنشاء منتج.
- `PATCH /api/v1/products/:id` لتعديل جزء من مورد.
- `DELETE /api/v1/products/:id` لحذف مورد.

تجنب مسارات مثل `/getProducts` و`/createProduct`؛ الفعل موجود بالفعل في HTTP method. استخدم إصداراً في المسار عندما تحتاج إلى تغيير غير متوافق في العقد العام، ولا ترفع رقم الإصدار لمجرد تعديل داخلي لا يراه العميل.

## اختر حالة HTTP بحسب النتيجة

رمز الحالة جزء من عقد API وليس تفصيلاً تجميلياً. استخدم 200 لقراءة أو تحديث ناجح يعيد محتوى، و201 عند إنشاء مورد، و204 عند نجاح عملية لا تحتاج إلى جسم استجابة. استخدم 400 لطلب غير صالح، و401 عندما لا توجد مصادقة صحيحة، و403 عندما يكون المستخدم معروفاً لكنه لا يملك الإذن، و404 عندما لا يوجد المورد، و409 عند تعارض مع الحالة الحالية، و422 عندما تكون بنية الطلب مفهومة لكن قواعد التحقق ترفض القيم. استخدم 500 للأخطاء غير المتوقعة فقط.

| الحالة | الاستخدام المعتاد | مثال |
|---|---|---|
| 200 OK | قراءة أو تعديل ناجح مع محتوى | إرجاع تفاصيل منتج |
| 201 Created | إنشاء مورد | إنشاء طلب جديد |
| 204 No Content | نجاح دون جسم | حذف ناجح |
| 400 Bad Request | صيغة أو مدخل غير صالح | JSON تالف |
| 401 Unauthorized | غياب مصادقة صالحة | رمز دخول مفقود |
| 403 Forbidden | رفض صلاحية | مستخدم بلا إذن إدارة |
| 404 Not Found | المورد غير موجود | معرف منتج غير معروف |
| 409 Conflict | تعارض مع الحالة الحالية | بريد مسجل مسبقاً |
| 500 Internal Server Error | خلل غير متوقع | تعطل خدمة داخلية |

لا تستخدم 200 لكل الحالات ثم تضع `success: false` داخل JSON؛ ذلك يربك أدوات HTTP والتخزين المؤقت والمراقبة.

## افصل المسارات عن منطق العمل

في مشروع صغير يمكن أن يبدأ التنظيم بثلاث طبقات: Router لتعريف المسارات، Controller لتحويل طلب HTTP إلى استدعاء واضح، وService لقواعد العمل. أضف Repository أو طبقة بيانات عندما يصبح الوصول إلى قاعدة البيانات مسؤولية متكررة أو معقدة. لا تحول كل دالة إلى طبقة مستقلة دون حاجة.

مثال لمسار Express مع تحقق Zod:

```js
import express from "express";
import { randomUUID } from "node:crypto";
import { z } from "zod";

const app = express();
const products = [];
const productService = {
  async create(input) {
    const product = { id: randomUUID(), ...input };
    products.push(product);
    return product;
  }
};
app.use(express.json({ limit: "100kb" }));

const createProductSchema = z.object({
  name: z.string().trim().min(2).max(120),
  price: z.number().finite().nonnegative(),
  currency: z.enum(["MAD", "EUR", "USD"]).default("MAD")
}).strict();

app.post("/api/v1/products", async (req, res, next) => {
  try {
    const input = createProductSchema.parse(req.body);
    const product = await productService.create(input);
    return res.status(201).json({ data: product });
  } catch (error) {
    return next(error);
  }
});
```

في تطبيق فعلي عرّف `productService` في وحدة مستقلة وحقنها أو استوردها بوضوح. لا تضع قواعد التسعير أو صلاحيات المستخدم داخل Router.

## تحقق من المدخلات عند حدود النظام

كل ما يأتي من العميل غير موثوق: body وquery وparams وheaders والملفات. تحقق من النوع والطول والنطاق والقيم المسموحة قبل تمريرها إلى منطق العمل. استخدم allowlist للحقول بدلاً من تمرير كائن الطلب كاملاً إلى ORM أو قاعدة البيانات؛ فهذا يقلل مخاطر Mass Assignment.

تحقق أيضاً من حدود الحجم وعدد العناصر وترقيم الصفحات. ضع قيمة قصوى لـ `limit`، وارفض الأرقام السالبة أو غير المنطقية. التحقق من الصيغة لا يثبت صلاحية العملية: وجود `productId` صحيح لا يعني أن المستخدم مخول لتعديل ذلك المنتج.

## وحّد شكل الاستجابات والأخطاء

اختر بنية ثابتة للنجاح مثل `{ "data": ... }`، وللقوائم أضف `meta` تتضمن معلومات pagination. اجعل الخطأ قابلاً للمعالجة آلياً، مثلاً `{ "error": { "code": "VALIDATION_ERROR", "message": "..." } }`. لا ترسل stack trace أو SQL أو أسرار البيئة إلى العميل.

في Express أضف middleware أخيراً لمعالجة الأخطاء، وسجل التفاصيل داخلياً مع request ID. صنف أخطاء التحقق والأخطاء المعروفة إلى حالات HTTP مناسبة، واترك الأخطاء غير المتوقعة على 500. لا تبتلع الرفض في Promise ولا تترك الطلب معلقاً دون استجابة.

## اختبر العقد لا المسار فقط

اكتب اختبارات لحالات النجاح والفشل: حقل مفقود، نوع خاطئ، مورد غير موجود، مستخدم غير مصرح، تعارض، وخطأ داخلي. تحقق من رمز الحالة وبنية JSON والرؤوس، لا من أن endpoint يعيد 200 فقط. أضف اختبارات تكامل على قاعدة بيانات اختبار معزولة، واستخدم بيانات قابلة لإعادة الإنشاء.

| الاختبار | ما يجب التأكد منه |
|---|---|
| إنشاء صحيح | 201 وشكل المورد المتوقع |
| مدخل غير صالح | 400 أو 422 ورمز خطأ ثابت |
| مورد غير موجود | 404 دون تسريب بيانات |
| تعارض فريد | 409 مع رسالة مفهومة |
| خطأ داخلي | 500 ورسالة عامة مع سجل داخلي |

## أخطاء تصميم شائعة

من الأخطاء المتكررة استخدام GET لتغيير البيانات، وإرجاع 200 لكل شيء، وخلط التحقق مع قواعد العمل، وإرجاع كائنات قاعدة البيانات دون تنقية، وإهمال pagination، وتغيير أسماء الحقول دون سياسة توافق. وثق أمثلة الطلب والاستجابة ومتطلبات المصادقة وحدود الاستخدام باستخدام OpenAPI أو مرجع مماثل.

للتوسع في أمن التطبيقات المرتبطة بهذا التصميم، راجع [حماية نماذج PHP من SQL Injection وCSRF](/blog/articles/secure-php-forms-input-validation.html)، و[تخطيط تطبيق PHP قبل تصميم قاعدة البيانات](/blog/articles/php-application-architecture-planning.html)، و[تشخيص أخطاء JavaScript باستخدام Chrome DevTools](/blog/articles/2026-12-18-javascript-debugging-chrome-devtools-console-breakpoints.html).

## المصادر الرسمية

- [Express: Routing](https://expressjs.com/en/guide/routing.html) — تعريف المسارات وطرق HTTP في Express.
- [Node.js: HTTP](https://nodejs.org/api/http.html) — دلالات الطلبات والاستجابات ورموز الحالة.
- [Zod Documentation](https://zod.dev/) — تعريف مخططات التحقق والتحقق وقت التشغيل.

**الكلمات المفتاحية والمفاهيم الدلالية:** REST API، Node.js، Express، HTTP methods، HTTP Status Codes، Request Validation، Zod، Controllers، Services، Error Handling، Pagination، OpenAPI.
