Last updated: 2026-12-06

# مكتبة aioprometheus للغة APL

مكتبة aioprometheus للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aioprometheus`.

## التثبيت

```
عمار مكتبة تحميل aioprometheus
```

أو من داخل مشروعك:

```apl
استورد aioprometheus
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aioprometheus`، فلازم تكون متسطبة:

```
pip install aioprometheus
```

## الكلمات اللي بتضيفها

**90 عنصراً عربياً** (الدوال: 67، الثوابت: 23).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوبروميثيوس_اسجي_ستارليت_ميتريكس` | `aioprometheus.asgi.starlette.metrics` | دالة |
| `يوبروميثيوس_اسجي_كوارت_ميتريكس` | `aioprometheus.asgi.quart.metrics` | دالة |
| `يوبروميثيوس_اسجي_ميدليوار_ميتريكس_ميدليوار` | `aioprometheus.asgi.middleware.MetricsMiddleware` | دالة |
| `يوبروميثيوس_اسجي_ميدليوار_ميتريكس_ميدليوار_إنشاء_ميتريكس` | `aioprometheus.asgi.middleware.MetricsMiddleware.create_metrics` | دالة |
| `يوبروميثيوس_اسجي_ميدليوار_ميتريكس_ميدليوار_جلب_فول_ور_تيمبلات_مسار` | `aioprometheus.asgi.middleware.MetricsMiddleware.get_full_or_template_path` | دالة |
| `يوبروميثيوس_بوشير_بوشير` | `aioprometheus.pusher.Pusher` | دالة |
| `يوبروميثيوس_بوشير_بوشير_أضف` | `aioprometheus.pusher.Pusher.add` | دالة |
| `يوبروميثيوس_بوشير_بوشير_احذف` | `aioprometheus.pusher.Pusher.delete` | دالة |
| `يوبروميثيوس_بوشير_بوشير_ريبلاك` | `aioprometheus.pusher.Pusher.replace` | دالة |
| `يوبروميثيوس_ديكوراتورس_تيمير` | `aioprometheus.decorators.timer` | دالة |
| `يوبروميثيوس_ديكوراتورس_عدد_يكسيبتيونس` | `aioprometheus.decorators.count_exceptions` | دالة |
| `يوبروميثيوس_ديكوراتورس_ينبروجريس` | `aioprometheus.decorators.inprogress` | دالة |
| `يوبروميثيوس_رينديرير_ريندير` | `aioprometheus.renderer.render` | دالة |
| `يوبروميثيوس_سيرفيك_سيرفيك` | `aioprometheus.service.Service` | دالة |
| `يوبروميثيوس_سيرفيك_سيرفيك_إيقاف` | `aioprometheus.service.Service.stop` | دالة |
| `يوبروميثيوس_سيرفيك_سيرفيك_بدء` | `aioprometheus.service.Service.start` | دالة |
| `يوبروميثيوس_سيرفيك_سيرفيك_هاندل_روبوتس` | `aioprometheus.service.Service.handle_robots` | دالة |
| `يوبروميثيوس_سيرفيك_سيرفيك_هاندل_روت` | `aioprometheus.service.Service.handle_root` | دالة |
| `يوبروميثيوس_سيرفيك_سيرفيك_هاندل_ميتريكس` | `aioprometheus.service.Service.handle_metrics` | دالة |
| `يوبروميثيوس_فورماتس_أساس_I_فورماتير` | `aioprometheus.formats.base.IFormatter` | دالة |
| `يوبروميثيوس_فورماتس_أساس_I_فورماتير_جلب_هيديرس` | `aioprometheus.formats.base.IFormatter.get_headers` | دالة |
| `يوبروميثيوس_فورماتس_أساس_I_فورماتير_مارشال` | `aioprometheus.formats.base.IFormatter.marshall` | دالة |
| `يوبروميثيوس_فورماتس_نص_نص_فورماتير` | `aioprometheus.formats.text.TextFormatter` | دالة |
| `يوبروميثيوس_فورماتس_نص_نص_فورماتير_جلب_هيديرس` | `aioprometheus.formats.text.TextFormatter.get_headers` | دالة |
| `يوبروميثيوس_فورماتس_نص_نص_فورماتير_مارشال` | `aioprometheus.formats.text.TextFormatter.marshall` | دالة |
| `يوبروميثيوس_فورماتس_نص_نص_فورماتير_مارشال_أسطر` | `aioprometheus.formats.text.TextFormatter.marshall_lines` | دالة |
| `يوبروميثيوس_فورماتس_نص_نص_فورماتير_مارشال_كوليكتور` | `aioprometheus.formats.text.TextFormatter.marshall_collector` | دالة |
| `يوبروميثيوس_كوليكتورس_جاوج` | `aioprometheus.collectors.Gauge` | دالة |
| `يوبروميثيوس_كوليكتورس_جاوج_أضف` | `aioprometheus.collectors.Gauge.add` | دالة |
| `يوبروميثيوس_كوليكتورس_جاوج_جلب` | `aioprometheus.collectors.Gauge.get` | دالة |
| `يوبروميثيوس_كوليكتورس_جاوج_ديك` | `aioprometheus.collectors.Gauge.dec` | دالة |
| `يوبروميثيوس_كوليكتورس_جاوج_سوب` | `aioprometheus.collectors.Gauge.sub` | دالة |
| `يوبروميثيوس_كوليكتورس_جاوج_ضبط` | `aioprometheus.collectors.Gauge.set` | دالة |
| `يوبروميثيوس_كوليكتورس_جاوج_ينك` | `aioprometheus.collectors.Gauge.inc` | دالة |
| `يوبروميثيوس_كوليكتورس_جلب_ريجيستري` | `aioprometheus.collectors.get_registry` | دالة |
| `يوبروميثيوس_كوليكتورس_ريجيستري` | `aioprometheus.collectors.Registry` | دالة |
| `يوبروميثيوس_كوليكتورس_ريجيستري_امسح` | `aioprometheus.collectors.Registry.clear` | دالة |
| `يوبروميثيوس_كوليكتورس_ريجيستري_جلب` | `aioprometheus.collectors.Registry.get` | دالة |
| `يوبروميثيوس_كوليكتورس_ريجيستري_جلب_كل` | `aioprometheus.collectors.Registry.get_all` | دالة |
| `يوبروميثيوس_كوليكتورس_ريجيستري_ديريجيستير` | `aioprometheus.collectors.Registry.deregister` | دالة |
| `يوبروميثيوس_كوليكتورس_ريجيستري_ريجيستير` | `aioprometheus.collectors.Registry.register` | دالة |
| `يوبروميثيوس_كوليكتورس_سوماري` | `aioprometheus.collectors.Summary` | دالة |
| `يوبروميثيوس_كوليكتورس_سوماري_أضف` | `aioprometheus.collectors.Summary.add` | دالة |
| `يوبروميثيوس_كوليكتورس_سوماري_جلب` | `aioprometheus.collectors.Summary.get` | دالة |
| `يوبروميثيوس_كوليكتورس_سوماري_وبسيرف` | `aioprometheus.collectors.Summary.observe` | دالة |
| `يوبروميثيوس_كوليكتورس_كاونتير` | `aioprometheus.collectors.Counter` | دالة |
| `يوبروميثيوس_كوليكتورس_كاونتير_أضف` | `aioprometheus.collectors.Counter.add` | دالة |
| `يوبروميثيوس_كوليكتورس_كاونتير_جلب` | `aioprometheus.collectors.Counter.get` | دالة |
| `يوبروميثيوس_كوليكتورس_كاونتير_ضبط` | `aioprometheus.collectors.Counter.set` | دالة |
| `يوبروميثيوس_كوليكتورس_كاونتير_ينك` | `aioprometheus.collectors.Counter.inc` | دالة |
| `يوبروميثيوس_كوليكتورس_كوليكتور` | `aioprometheus.collectors.Collector` | دالة |
| `يوبروميثيوس_كوليكتورس_كوليكتور_جلب` | `aioprometheus.collectors.Collector.get` | دالة |
| `يوبروميثيوس_كوليكتورس_كوليكتور_جلب_قيمة` | `aioprometheus.collectors.Collector.get_value` | دالة |
| `يوبروميثيوس_كوليكتورس_كوليكتور_جلب_كل` | `aioprometheus.collectors.Collector.get_all` | دالة |
| `يوبروميثيوس_كوليكتورس_كوليكتور_ضبط_قيمة` | `aioprometheus.collectors.Collector.set_value` | دالة |
| `يوبروميثيوس_كوليكتورس_ميتريكس_أنواع` | `aioprometheus.collectors.MetricsTypes` | دالة |
| `يوبروميثيوس_كوليكتورس_هيستوجرام` | `aioprometheus.collectors.Histogram` | دالة |
| `يوبروميثيوس_كوليكتورس_هيستوجرام_أضف` | `aioprometheus.collectors.Histogram.add` | دالة |
| `يوبروميثيوس_كوليكتورس_هيستوجرام_جلب` | `aioprometheus.collectors.Histogram.get` | دالة |
| `يوبروميثيوس_كوليكتورس_هيستوجرام_وبسيرف` | `aioprometheus.collectors.Histogram.observe` | دالة |
| `يوبروميثيوس_ميتريكديكت_متري_قاموس` | `aioprometheus.metricdict.MetricDict` | دالة |
| `يوبروميثيوس_نيجوتياتور_بارس_اكسيبتس` | `aioprometheus.negotiator.parse_accepts` | دالة |
| `يوبروميثيوس_نيجوتياتور_نيجوتيات` | `aioprometheus.negotiator.negotiate` | دالة |
| `يوبروميثيوس_هيستوجرام_أسّي_بوكيتس` | `aioprometheus.histogram.exponentialBuckets` | دالة |
| `يوبروميثيوس_هيستوجرام_لينير_بوكيتس` | `aioprometheus.histogram.linearBuckets` | دالة |
| `يوبروميثيوس_هيستوجرام_هيستوجرام` | `aioprometheus.histogram.Histogram` | دالة |
| `يوبروميثيوس_هيستوجرام_هيستوجرام_وبسيرف` | `aioprometheus.histogram.Histogram.observe` | دالة |
| `يوبروميثيوس_بوشير_بوشير_بروميثيوس_PATH` | `aioprometheus.pusher.Pusher.PROMETHEUS_PATH` | ثابت |
| `يوبروميثيوس_سيرفيك_GET` | `aioprometheus.service.GET` | ثابت |
| `يوبروميثيوس_سيرفيك_افتراضي_ميتريكس_PATH` | `aioprometheus.service.DEFAULT_METRICS_PATH` | ثابت |
| `يوبروميثيوس_سيرفيك_اكسيبت` | `aioprometheus.service.ACCEPT` | ثابت |
| `يوبروميثيوس_فورماتس_نص_HELP_FMT` | `aioprometheus.formats.text.HELP_FMT` | ثابت |
| `يوبروميثيوس_فورماتس_نص_LABEL_سيباراتور_FMT` | `aioprometheus.formats.text.LABEL_SEPARATOR_FMT` | ثابت |
| `يوبروميثيوس_فورماتس_نص_LINE_سيباراتور_FMT` | `aioprometheus.formats.text.LINE_SEPARATOR_FMT` | ثابت |
| `يوبروميثيوس_فورماتس_نص_NEG_INF` | `aioprometheus.formats.text.NEG_INF` | ثابت |
| `يوبروميثيوس_فورماتس_نص_POS_INF` | `aioprometheus.formats.text.POS_INF` | ثابت |
| `يوبروميثيوس_فورماتس_نص_TEXT_كونتينت_TYPE` | `aioprometheus.formats.text.TEXT_CONTENT_TYPE` | ثابت |
| `يوبروميثيوس_فورماتس_نص_TYPE_FMT` | `aioprometheus.formats.text.TYPE_FMT` | ثابت |
| `يوبروميثيوس_فورماتس_نص_كومينت_FMT` | `aioprometheus.formats.text.COMMENT_FMT` | ثابت |
| `يوبروميثيوس_كوليكتورس_NEG_INF` | `aioprometheus.collectors.NEG_INF` | ثابت |
| `يوبروميثيوس_كوليكتورس_POS_INF` | `aioprometheus.collectors.POS_INF` | ثابت |
| `يوبروميثيوس_كوليكتورس_سوماري_COUNT_KEY` | `aioprometheus.collectors.Summary.COUNT_KEY` | ثابت |
| `يوبروميثيوس_كوليكتورس_سوماري_REPR_STR` | `aioprometheus.collectors.Summary.REPR_STR` | ثابت |
| `يوبروميثيوس_كوليكتورس_سوماري_SUM_KEY` | `aioprometheus.collectors.Summary.SUM_KEY` | ثابت |
| `يوبروميثيوس_كوليكتورس_هيستوجرام_COUNT_KEY` | `aioprometheus.collectors.Histogram.COUNT_KEY` | ثابت |
| `يوبروميثيوس_كوليكتورس_هيستوجرام_REPR_STR` | `aioprometheus.collectors.Histogram.REPR_STR` | ثابت |
| `يوبروميثيوس_كوليكتورس_هيستوجرام_SUM_KEY` | `aioprometheus.collectors.Histogram.SUM_KEY` | ثابت |
| `يوبروميثيوس_ميتريكديكت_متري_قاموس_EMPTY_KEY` | `aioprometheus.metricdict.MetricDict.EMPTY_KEY` | ثابت |
| `يوبروميثيوس_هيستوجرام_NEG_INF` | `aioprometheus.histogram.NEG_INF` | ثابت |
| `يوبروميثيوس_هيستوجرام_POS_INF` | `aioprometheus.histogram.POS_INF` | ثابت |
