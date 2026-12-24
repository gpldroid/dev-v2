---
title: "الوقاية من هجمات SSRF"
description: "تصميم طلبات الخادم الخارجية بأمان ومنع SSRF عبر قوائم السماح وفحص DNS وعناوين IP والتحكم في الشبكة والتحويلات."
date: 2026-12-19
draft: false
type: blog
authors: ["عماد الدين لمراني"]
categories: ["أمن المواقع والتطبيقات"]
tags: ["SSRF", "Server Side Request Forgery", "Network Security", "OWASP", "API Security", "أمن المواقع والتطبيقات"]
aliases:
  - "/blog/articles/2026-12-19-ssrf-prevention-server-side-requests/"
url: "/web-development/2026-12-19-ssrf-prevention-server-side-requests/"
---

تظهر ثغرة **SSRF** عندما يقبل الخادم عنواناً يتحكم به المستخدم ثم ينفذ طلباً نيابة عنه. قد يستغل المهاجم ذلك للوصول إلى خدمات داخلية أو بيانات اعتماد بيئة التشغيل أو واجهات إدارة غير مكشوفة للإنترنت.

تظهر المخاطر في ميزات استيراد الصور وجلب Webhook ومعاينة الروابط وتحويل المستندات. الهدف ليس منع كل طلب خارجي، بل تحديد الوجهات والتحقق منها قبل الاتصال.

## مسارات الهجوم الشائعة

قد يرسل المستخدم URL إلى خدمة تنزيل صورة أو معاينة صفحة. لا يكفي حظر النص localhost؛ يمكن الوصول إلى الوجهة عبر عنوان IP أو IPv6 أو اسم بديل أو نتيجة DNS تتغير بين الفحص والاتصال.

اعتبر URL مدخلاً غير موثوق حتى لو كان صحيح الصياغة، ولا تمرره مباشرة إلى مكتبة HTTP أو أداة سطر أوامر.

## سياسة الوجهات المسموح بها

الأفضل استخدام معرّف مورد أو نطاق ثابت بدلاً من URL حر. عند الحاجة إلى نطاقات متعددة، استخدم Allowlist دقيقة للمخطط والمضيف والمنفذ، وارفض المخططات غير اللازمة وبيانات الاعتماد داخل URL.

| الضابط | التطبيق | الهدف |
|---|---|---|
| Allowlist للمضيف | أسماء محددة بالكامل | منع الوجهات العشوائية |
| حظر الشبكات الخاصة | IPv4 وIPv6 وlink-local | منع الوصول الداخلي |
| فحص DNS | جميع العناوين قبل الاتصال | تقليل DNS rebinding |
| إعادة فحص Redirect | كل قفزة تخضع للسياسة | منع التحويل المحظور |
| Egress Firewall | تقييد الخروج شبكياً | دفاع مستقل |

## التحقق من URL وDNS

حلل URL بمكتبة موثوقة، وتحقق من البروتوكول والمضيف والمنفذ. احصل على جميع نتائج DNS وافحص loopback وprivate وlink-local وmulticast والعناوين المحجوزة في IPv4 وIPv6.

لا تفحص DNS ثم تترك عميل HTTP يحل الاسم مرة أخرى؛ فهذا يفتح فجوة زمنية. استخدم عميلاً يثبت نتيجة الحل أو وكيل خروج يطبق السياسة، مع الحفاظ على التحقق من TLS واسم المضيف.

## التحويلات والمهلات وحجم الاستجابة

عطّل اتباع Redirect تلقائياً أو أعد التحقق من كل Location قبل المتابعة. حدد عدد التحويلات والمهلة وحجم الاستجابة وأنواع المحتوى. لا ترسل Cookies أو Authorization الخاصة بتطبيقك إلى الوجهة البعيدة، ولا تعرض تفاصيل الشبكة الداخلية في رسائل الخطأ.

## اختبارات دفاعية

أنشئ اختبارات في بيئة تملكها للتحقق من رفض loopback والشبكات الخاصة والمخططات غير المسموحة والتحويل إلى وجهة محظورة. اختبر DNS متعدد النتائج وعناوين IPv6 والمهلات والاستجابات الكبيرة. لا تختبر metadata أو أنظمة إنتاج داخلية؛ استخدم خوادم اختبار محلية معزولة.

راجع [خط أساس أمن الموقع](/blog/articles/website-security-baseline.html) و[تأمين REST API](/blog/articles/2026-12-18-rest-api-security-auth-cors-rate-limiting.html) و[ترويسات الأمان عبر Cloudflare وGitHub Pages](/blog/articles/2026-12-14-cloudflare-worker-security-headers-github-pages.html).

## عزل الشبكة والمراقبة

شغّل خدمة جلب الروابط في شبكة معزولة، واسمح لها بالخروج إلى وجهات ومنافذ ضرورية فقط. امنع الوصول إلى قواعد البيانات ولوحات الإدارة وخدمات metadata على مستوى الشبكة حتى إذا أخفق منطق التطبيق.

راقب الوجهات المرفوضة ومعدلات DNS غير المعتادة والطلبات ذات الاستجابات الكبيرة وتكرار التحويلات، مع عدم تسجيل أسرار أو بيانات حساسة.

## مراجع ومفاهيم دلالية

الكلمة المفتاحية: الوقاية من SSRF. المفاهيم المرتبطة: URL Validation وDNS Rebinding وEgress Filtering وPrivate IP Ranges وRedirect Validation.

- [OWASP SSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
- [OWASP Top 10 — SSRF](https://owasp.org/Top10/A10_2021-Server-Side_Request_Forgery_%28SSRF%29/)
- [IANA IPv4 Special-Purpose Address Registry](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml)
