---
date: "2026-12-20T01:41:00+00:00"
title: "تحليل Crawl Budget في Google باستخدام Server Logs وSearch Console"
description: "افهم Crawl Capacity وCrawl Demand، وحلل زيارات Googlebot في سجلات الخادم، وعالج URL Inventory والهدر دون حظر صفحات مهمة."
aliases:
  - "/blog/articles/2026-12-20-google-crawl-budget-server-log-analysis.html"
url: "/digital-marketing/2026-12-20-google-crawl-budget-server-log-analysis/"
authors: ["عماد لمراني"]
categories: ["التحليلات وقياس الأداء"]
tags: ["Technical SEO", "Googlebot", "Crawl Budget", "Server Logs", "Google Search Console", "Indexing", "SEO وظهور المواقع"]
type: blog
draft: false
---

قد يحتوي الموقع على آلاف الروابط، لكن Googlebot لا يزحف إلى كل عنوان في كل مرة. عندما يتوسع الموقع أو تتولد روابط كثيرة من الفلاتر والبحث الداخلي والمعلمات، يصبح من المهم معرفة الصفحات التي يزحف إليها Google فعلياً، وما إذا كان الخادم يجيب بسرعة، وأين يستهلك الزحف دون فائدة.

يسمى هذا المجال **Crawl Budget**، لكنه ليس مشكلة يجب أن يعالجها كل موقع. توضح Google أن الدليل المتقدم موجه أساساً للمواقع الكبيرة جداً أو المواقع التي تتغير صفحاتها بسرعة، أو التي لديها نسبة كبيرة من الروابط بحالة Discovered - currently not indexed. بالنسبة للمواقع الأصغر، غالباً ما يكفي إبقاء Sitemap محدثة ومراجعة Page Indexing بانتظام. راجع [دليل التحقق من XML Sitemap](/blog/articles/2026-12-20-google-xml-sitemap-validation-indexing-workflow.html) قبل البدء بتحليل متقدم.

## افهم Crawl Capacity وCrawl Demand

يتكون Crawl Budget من جانبين متكاملين. **Crawl Capacity Limit** هو مقدار الزحف الذي يستطيع الخادم تحمله دون التأثير في استقراره، بينما **Crawl Demand** هو مقدار الزحف الذي ترغب أن تخصصه Google لعناوين الموقع وفق أهميتها وتحديثها وشعبيتها وجودتها.

| العامل | ما الذي يؤثر فيه؟ | إشارة تستحق الفحص |
|---|---|---|
| Server latency | قدرة الخادم على استقبال الزحف | ارتفاع TTFB |
| HTTP 5xx | صحة الخادم | أخطاء متكررة |
| HTTP 429 | حدود الطلبات | Rate limiting |
| Duplicate URLs | الطلب على عناوين متشابهة | معلمات وفلاتر كثيرة |
| Popularity | الطلب على صفحات معروفة | روابط داخلية وخارجية |
| Content freshness | الحاجة إلى إعادة الزحف | تحديثات متكررة وذات قيمة |

لا يوجد رقم ثابت لعدد الطلبات الذي يجب أن يرسله Googlebot لكل موقع. تتغير السعة والطلب وفق صحة المضيف وما يعرفه Google عن الصفحات. لا تحاول زيادة Crawl Budget بإرسال Sitemap أكبر أو إنشاء صفحات إضافية منخفضة القيمة.

المصدر الأساسي هو [Google Crawling Infrastructure: Optimize your crawl budget](https://developers.google.com/crawling/docs/crawl-budget)، الذي يوضح متى يكون تحسين Crawl Budget ضرورياً وكيف تتفاعل صحة الخادم مع طلب الزحف.

## اجمع سجلات الخادم بطريقة قابلة للتحليل

سجلات الوصول (Access Logs) تسجل الطلبات التي وصلت إلى الخادم، ويمكن أن توضح URL ووقت الطلب وStatus Code وUser-Agent ومدة الاستجابة بحسب إعداد الخادم. احتفظ بفترة تغطي دورة تحديث المحتوى المعتادة، وتأكد من ضبط التوقيت وتدوير السجلات وعدم تسجيل بيانات حساسة غير لازمة.

مثال Apache Combined Log Format:

```text
66.249.66.1 - - [20/Dec/2026:01:20:10 +0000] "GET /blog/example/ HTTP/1.1" 200 18240 "-" "Googlebot"
```

هذا المثال يوضح شكل سجل فقط، ولا يكفي User-Agent وحده لإثبات أن الطلب صادر من Googlebot؛ يمكن لأي عميل إرسال نص User-Agent مشابه. يجب التحقق من عنوان IP عبر آلية Google الموثقة، مثل Reverse DNS ثم Forward DNS أو قوائم IP المنشورة حيث تنطبق. اتبع [دليل التحقق من طلبات Google Crawlers](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests) بدلاً من الثقة في User-Agent وحده.

## حلل Googlebot requests باستخدام Python

بعد استخراج سجلات الوصول إلى ملف نصي، يمكنك البدء بتحليل مبدئي للطلبات التي تدعي أنها Googlebot. المثال التالي يجمع Status Codes ومسارات URL وأزمنة الاستجابة إذا كان تنسيق السجل يحتوي على حقل وقت استجابة بالثواني في نهاية كل سطر. عدّل التعبير النمطي ليتوافق مع Log Format لديك، ولا تستخدم النتائج كإثبات هوية قبل التحقق من IP.

```python
from collections import Counter
from pathlib import Path
import re

LOG_PATTERN = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ \[[^]]+\] '
    r'"(?P<method>\S+) (?P<path>\S+) [^"]+" '
    r'(?P<status>\d{3}) \S+ "[^"]*" "(?P<agent>[^"]*)" '
    r'(?P<duration>\d+(?:\.\d+)?)$'
)

log_path = Path("access.log")
statuses: Counter[str] = Counter()
paths: Counter[str] = Counter()
durations: list[float] = []
parsed = 0

with log_path.open("r", encoding="utf-8", errors="replace") as log_file:
    for line_number, line in enumerate(log_file, start=1):
        match = LOG_PATTERN.match(line.rstrip("\n"))
        if not match:
            continue

        data = match.groupdict()
        if "googlebot" not in data["agent"].lower():
            continue

        parsed += 1
        statuses[data["status"]] += 1
        paths[data["path"].split("?", 1)[0]] += 1
        durations.append(float(data["duration"]))

print(f"Parsed Googlebot-like requests: {parsed}")
print("Status codes:", statuses.most_common())
print("Most requested paths:", paths.most_common(20))

if durations:
    durations.sort()
    median = durations[len(durations) // 2]
    print(f"Median response time: {median:.3f}s")
```

هذا التحليل استكشافي: يجب توحيد المسارات، واستبعاد الطلبات غير الموثقة، ومراعاة اختلاف تنسيق سجلات Nginx وApache وCDN. وللمقارنة الدقيقة استخدم سجلات الخادم مع تقرير Crawl Stats في Search Console.

## صنف عناوين URL واكتشف الهدر

اجمع عناوين URL حسب نوع الصفحة بدلاً من قراءة آلاف الأسطر منفردة. قد تلاحظ أن معظم الطلبات تذهب إلى صفحات Pagination أو فلاتر لا تقدم محتوى مستقلاً، بينما صفحات المنتجات أو المقالات المهمة لا تحصل على زيارات كافية.

| نمط URL | القرار المحتمل |
|---|---|
| صفحات محتوى أساسية | إبقاؤها قابلة للزحف والربط الداخلي |
| معلمات تتبع UTM | توحيد Canonical ومنع توليد نسخ غير ضرورية |
| فلاتر غير محدودة | تقليل توليد الروابط القابلة للزحف |
| بحث داخلي | تجنب فهرسة نتائج بحث منخفضة القيمة |
| صفحات محذوفة | معالجة 404/410 والروابط الداخلية |
| Pagination | روابط قابلة للاكتشاف وCanonical مناسب |
| صفحات مكررة | دمج أو Canonical بحسب الحالة |

لا تحظر كل صفحات الفلاتر أو المعلمات بشكل عشوائي في robots.txt؛ قد تمنع Google من اكتشاف محتوى مهم أو قراءة إشارات الصفحة. راجع قواعد Canonical وPagination في [دليل SEO لصفحات الأرشيف والترقيم](/blog/articles/2026-12-20-google-seo-pagination-canonical-archive-pages.html)، واضبط التخزين المؤقت والتحقق من الموارد عبر [HTTP Cache-Control وETag](/blog/articles/2026-12-19-http-cache-control-etag-validation.html) لتحسين كفاءة الاستجابات.

## اربط السجلات بتقارير Search Console

افتح Search Console ثم Settings ثم Crawl stats إذا كانت الخاصية تعرض التقرير. راجع إجمالي طلبات الزحف، ومتوسط وقت الاستجابة، وتقسيم الطلبات حسب Response وFile Type وPurpose وGooglebot Type. قارن الفترات قبل وبعد تغييرات الاستضافة أو CDN أو بنية الروابط.

استخدم Page Indexing لمعرفة حالات الفهرسة، ولا تخلط بين Crawl وIndexing: قد يزحف Google إلى الصفحة ثم يقرر عدم فهرستها، كما قد يعرف عنوان URL من رابط دون أن يزحف إليه بعد. لا تعني زيادة Crawl Requests أن الصفحات أصبحت مفهرسة.

| مصدر البيانات | السؤال الذي يجيب عنه |
|---|---|
| Access Logs | ما الطلبات التي وصلت فعلياً؟ |
| Crawl Stats | كيف يزحف Google إلى المضيف؟ |
| Page Indexing | ما حالات الفهرسة وأسباب الاستبعاد؟ |
| URL Inspection | ما حالة URL محدد؟ |
| Sitemap report | هل اكتشف Google خريطة الموقع؟ |

## عالج الهدر دون إخفاء الصفحات المهمة

ابدأ بإزالة الروابط الداخلية إلى عناوين غير مفيدة، وتوحيد الروابط المتكررة، وإصلاح Redirect Chains، وتقليل أخطاء الخادم والبطء. حافظ على Sitemap نظيفة تحتوي على عناوين Canonical قابلة للفهرسة، وتأكد أن الصفحات المهمة يمكن الوصول إليها عبر روابط داخلية حقيقية.

لا تستخدم Noindex وrobots.txt كبديلين متطابقين: Noindex يتطلب أن يستطيع Google الوصول إلى الصفحة لقراءة التوجيه، بينما robots.txt يمنع الزحف وقد يحجب قراءة Noindex. اختر الإجراء وفق هدفك، واختبر التغيير قبل تعميمه.

## خطة مراقبة شهرية

| القياس | ما تراقبه |
|---|---|
| Verified Googlebot hits | الطلبات التي تم التحقق من هويتها |
| 5xx و429 | أخطاء الخادم وتحديد المعدل |
| Median/P95 latency | زمن الاستجابة |
| URL groups | توزيع الزحف حسب نوع الصفحة |
| Duplicate parameters | عدد نسخ URL غير الضرورية |
| Crawl Stats | الاتجاهات في Search Console |
| Page Indexing | الفرق بين الزحف والفهرسة |

## قائمة تحقق قبل تغيير Crawl Rules

| الفحص | معيار القبول |
|---|---|
| حجم الموقع | توجد مشكلة زحف فعلية تستحق المعالجة |
| Logs | تنسيق السجل موثق والفترة كافية |
| Bot verification | لا تعتمد على User-Agent وحده |
| URL inventory | الصفحات المهمة محددة |
| Robots | لا تحجب موارد أو صفحات لازمة |
| Canonical | النسخ المكررة لها سياسة واضحة |
| Server health | لا توجد 5xx/429 غير مبررة |
| Measurement | مقارنة قبل/بعد مع Search Console |

تحسين Crawl Budget يبدأ بفهم ما يطلبه Google وما يستطيع خادمك تقديمه. لا تطارد عدد الطلبات؛ قلل العناوين المكررة، حافظ على الخادم مستقراً، واجعل الصفحات المهمة سهلة الاكتشاف والزحف.
