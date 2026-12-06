"""مولّد تلقائياً — مكتبة aioprometheus لـ APL.

مكتبة aioprometheus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aioprometheus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOPROMETHEUS_FUNCS = {
    "يوبروميثيوس_اسجي_ستارليت_ميتريكس": "aioprometheus.asgi.starlette.metrics",
    "يوبروميثيوس_اسجي_كوارت_ميتريكس": "aioprometheus.asgi.quart.metrics",
    "يوبروميثيوس_اسجي_ميدليوار_ميتريكس_ميدليوار": "aioprometheus.asgi.middleware.MetricsMiddleware",
    "يوبروميثيوس_اسجي_ميدليوار_ميتريكس_ميدليوار_إنشاء_ميتريكس": "aioprometheus.asgi.middleware.MetricsMiddleware.create_metrics",
    "يوبروميثيوس_اسجي_ميدليوار_ميتريكس_ميدليوار_جلب_فول_ور_تيمبلات_مسار": "aioprometheus.asgi.middleware.MetricsMiddleware.get_full_or_template_path",
    "يوبروميثيوس_بوشير_بوشير": "aioprometheus.pusher.Pusher",
    "يوبروميثيوس_بوشير_بوشير_أضف": "aioprometheus.pusher.Pusher.add",
    "يوبروميثيوس_بوشير_بوشير_احذف": "aioprometheus.pusher.Pusher.delete",
    "يوبروميثيوس_بوشير_بوشير_ريبلاك": "aioprometheus.pusher.Pusher.replace",
    "يوبروميثيوس_ديكوراتورس_تيمير": "aioprometheus.decorators.timer",
    "يوبروميثيوس_ديكوراتورس_عدد_يكسيبتيونس": "aioprometheus.decorators.count_exceptions",
    "يوبروميثيوس_ديكوراتورس_ينبروجريس": "aioprometheus.decorators.inprogress",
    "يوبروميثيوس_رينديرير_ريندير": "aioprometheus.renderer.render",
    "يوبروميثيوس_سيرفيك_سيرفيك": "aioprometheus.service.Service",
    "يوبروميثيوس_سيرفيك_سيرفيك_إيقاف": "aioprometheus.service.Service.stop",
    "يوبروميثيوس_سيرفيك_سيرفيك_بدء": "aioprometheus.service.Service.start",
    "يوبروميثيوس_سيرفيك_سيرفيك_هاندل_روبوتس": "aioprometheus.service.Service.handle_robots",
    "يوبروميثيوس_سيرفيك_سيرفيك_هاندل_روت": "aioprometheus.service.Service.handle_root",
    "يوبروميثيوس_سيرفيك_سيرفيك_هاندل_ميتريكس": "aioprometheus.service.Service.handle_metrics",
    "يوبروميثيوس_فورماتس_أساس_I_فورماتير": "aioprometheus.formats.base.IFormatter",
    "يوبروميثيوس_فورماتس_أساس_I_فورماتير_جلب_هيديرس": "aioprometheus.formats.base.IFormatter.get_headers",
    "يوبروميثيوس_فورماتس_أساس_I_فورماتير_مارشال": "aioprometheus.formats.base.IFormatter.marshall",
    "يوبروميثيوس_فورماتس_نص_نص_فورماتير": "aioprometheus.formats.text.TextFormatter",
    "يوبروميثيوس_فورماتس_نص_نص_فورماتير_جلب_هيديرس": "aioprometheus.formats.text.TextFormatter.get_headers",
    "يوبروميثيوس_فورماتس_نص_نص_فورماتير_مارشال": "aioprometheus.formats.text.TextFormatter.marshall",
    "يوبروميثيوس_فورماتس_نص_نص_فورماتير_مارشال_أسطر": "aioprometheus.formats.text.TextFormatter.marshall_lines",
    "يوبروميثيوس_فورماتس_نص_نص_فورماتير_مارشال_كوليكتور": "aioprometheus.formats.text.TextFormatter.marshall_collector",
    "يوبروميثيوس_كوليكتورس_جاوج": "aioprometheus.collectors.Gauge",
    "يوبروميثيوس_كوليكتورس_جاوج_أضف": "aioprometheus.collectors.Gauge.add",
    "يوبروميثيوس_كوليكتورس_جاوج_جلب": "aioprometheus.collectors.Gauge.get",
    "يوبروميثيوس_كوليكتورس_جاوج_ديك": "aioprometheus.collectors.Gauge.dec",
    "يوبروميثيوس_كوليكتورس_جاوج_سوب": "aioprometheus.collectors.Gauge.sub",
    "يوبروميثيوس_كوليكتورس_جاوج_ضبط": "aioprometheus.collectors.Gauge.set",
    "يوبروميثيوس_كوليكتورس_جاوج_ينك": "aioprometheus.collectors.Gauge.inc",
    "يوبروميثيوس_كوليكتورس_جلب_ريجيستري": "aioprometheus.collectors.get_registry",
    "يوبروميثيوس_كوليكتورس_ريجيستري": "aioprometheus.collectors.Registry",
    "يوبروميثيوس_كوليكتورس_ريجيستري_امسح": "aioprometheus.collectors.Registry.clear",
    "يوبروميثيوس_كوليكتورس_ريجيستري_جلب": "aioprometheus.collectors.Registry.get",
    "يوبروميثيوس_كوليكتورس_ريجيستري_جلب_كل": "aioprometheus.collectors.Registry.get_all",
    "يوبروميثيوس_كوليكتورس_ريجيستري_ديريجيستير": "aioprometheus.collectors.Registry.deregister",
    "يوبروميثيوس_كوليكتورس_ريجيستري_ريجيستير": "aioprometheus.collectors.Registry.register",
    "يوبروميثيوس_كوليكتورس_سوماري": "aioprometheus.collectors.Summary",
    "يوبروميثيوس_كوليكتورس_سوماري_أضف": "aioprometheus.collectors.Summary.add",
    "يوبروميثيوس_كوليكتورس_سوماري_جلب": "aioprometheus.collectors.Summary.get",
    "يوبروميثيوس_كوليكتورس_سوماري_وبسيرف": "aioprometheus.collectors.Summary.observe",
    "يوبروميثيوس_كوليكتورس_كاونتير": "aioprometheus.collectors.Counter",
    "يوبروميثيوس_كوليكتورس_كاونتير_أضف": "aioprometheus.collectors.Counter.add",
    "يوبروميثيوس_كوليكتورس_كاونتير_جلب": "aioprometheus.collectors.Counter.get",
    "يوبروميثيوس_كوليكتورس_كاونتير_ضبط": "aioprometheus.collectors.Counter.set",
    "يوبروميثيوس_كوليكتورس_كاونتير_ينك": "aioprometheus.collectors.Counter.inc",
    "يوبروميثيوس_كوليكتورس_كوليكتور": "aioprometheus.collectors.Collector",
    "يوبروميثيوس_كوليكتورس_كوليكتور_جلب": "aioprometheus.collectors.Collector.get",
    "يوبروميثيوس_كوليكتورس_كوليكتور_جلب_قيمة": "aioprometheus.collectors.Collector.get_value",
    "يوبروميثيوس_كوليكتورس_كوليكتور_جلب_كل": "aioprometheus.collectors.Collector.get_all",
    "يوبروميثيوس_كوليكتورس_كوليكتور_ضبط_قيمة": "aioprometheus.collectors.Collector.set_value",
    "يوبروميثيوس_كوليكتورس_ميتريكس_أنواع": "aioprometheus.collectors.MetricsTypes",
    "يوبروميثيوس_كوليكتورس_هيستوجرام": "aioprometheus.collectors.Histogram",
    "يوبروميثيوس_كوليكتورس_هيستوجرام_أضف": "aioprometheus.collectors.Histogram.add",
    "يوبروميثيوس_كوليكتورس_هيستوجرام_جلب": "aioprometheus.collectors.Histogram.get",
    "يوبروميثيوس_كوليكتورس_هيستوجرام_وبسيرف": "aioprometheus.collectors.Histogram.observe",
    "يوبروميثيوس_ميتريكديكت_متري_قاموس": "aioprometheus.metricdict.MetricDict",
    "يوبروميثيوس_نيجوتياتور_بارس_اكسيبتس": "aioprometheus.negotiator.parse_accepts",
    "يوبروميثيوس_نيجوتياتور_نيجوتيات": "aioprometheus.negotiator.negotiate",
    "يوبروميثيوس_هيستوجرام_أسّي_بوكيتس": "aioprometheus.histogram.exponentialBuckets",
    "يوبروميثيوس_هيستوجرام_لينير_بوكيتس": "aioprometheus.histogram.linearBuckets",
    "يوبروميثيوس_هيستوجرام_هيستوجرام": "aioprometheus.histogram.Histogram",
    "يوبروميثيوس_هيستوجرام_هيستوجرام_وبسيرف": "aioprometheus.histogram.Histogram.observe",
}

AIOPROMETHEUS_CONSTS = {
    "يوبروميثيوس_بوشير_بوشير_بروميثيوس_PATH": "aioprometheus.pusher.Pusher.PROMETHEUS_PATH",
    "يوبروميثيوس_سيرفيك_GET": "aioprometheus.service.GET",
    "يوبروميثيوس_سيرفيك_افتراضي_ميتريكس_PATH": "aioprometheus.service.DEFAULT_METRICS_PATH",
    "يوبروميثيوس_سيرفيك_اكسيبت": "aioprometheus.service.ACCEPT",
    "يوبروميثيوس_فورماتس_نص_HELP_FMT": "aioprometheus.formats.text.HELP_FMT",
    "يوبروميثيوس_فورماتس_نص_LABEL_سيباراتور_FMT": "aioprometheus.formats.text.LABEL_SEPARATOR_FMT",
    "يوبروميثيوس_فورماتس_نص_LINE_سيباراتور_FMT": "aioprometheus.formats.text.LINE_SEPARATOR_FMT",
    "يوبروميثيوس_فورماتس_نص_NEG_INF": "aioprometheus.formats.text.NEG_INF",
    "يوبروميثيوس_فورماتس_نص_POS_INF": "aioprometheus.formats.text.POS_INF",
    "يوبروميثيوس_فورماتس_نص_TEXT_كونتينت_TYPE": "aioprometheus.formats.text.TEXT_CONTENT_TYPE",
    "يوبروميثيوس_فورماتس_نص_TYPE_FMT": "aioprometheus.formats.text.TYPE_FMT",
    "يوبروميثيوس_فورماتس_نص_كومينت_FMT": "aioprometheus.formats.text.COMMENT_FMT",
    "يوبروميثيوس_كوليكتورس_NEG_INF": "aioprometheus.collectors.NEG_INF",
    "يوبروميثيوس_كوليكتورس_POS_INF": "aioprometheus.collectors.POS_INF",
    "يوبروميثيوس_كوليكتورس_سوماري_COUNT_KEY": "aioprometheus.collectors.Summary.COUNT_KEY",
    "يوبروميثيوس_كوليكتورس_سوماري_REPR_STR": "aioprometheus.collectors.Summary.REPR_STR",
    "يوبروميثيوس_كوليكتورس_سوماري_SUM_KEY": "aioprometheus.collectors.Summary.SUM_KEY",
    "يوبروميثيوس_كوليكتورس_هيستوجرام_COUNT_KEY": "aioprometheus.collectors.Histogram.COUNT_KEY",
    "يوبروميثيوس_كوليكتورس_هيستوجرام_REPR_STR": "aioprometheus.collectors.Histogram.REPR_STR",
    "يوبروميثيوس_كوليكتورس_هيستوجرام_SUM_KEY": "aioprometheus.collectors.Histogram.SUM_KEY",
    "يوبروميثيوس_ميتريكديكت_متري_قاموس_EMPTY_KEY": "aioprometheus.metricdict.MetricDict.EMPTY_KEY",
    "يوبروميثيوس_هيستوجرام_NEG_INF": "aioprometheus.histogram.NEG_INF",
    "يوبروميثيوس_هيستوجرام_POS_INF": "aioprometheus.histogram.POS_INF",
}

IMPORT_MODULES = ['aioprometheus', 'aioprometheus.asgi.middleware', 'aioprometheus.asgi.quart', 'aioprometheus.asgi.starlette', 'aioprometheus.collectors', 'aioprometheus.decorators', 'aioprometheus.formats.base', 'aioprometheus.formats.text', 'aioprometheus.histogram', 'aioprometheus.metricdict', 'aioprometheus.negotiator', 'aioprometheus.pusher', 'aioprometheus.renderer', 'aioprometheus.service']
IMPORT_CHECK = r"(?<![\w.])(?:aioprometheus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOPROMETHEUS_HELP = [
    "# aioprometheus - مكتبة aioprometheus للغة APL",
]

_AIOPROMETHEUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aioprometheus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOPROMETHEUS_CONSTS:
        return AIOPROMETHEUS_CONSTS[word]
    if word in AIOPROMETHEUS_FUNCS:
        return AIOPROMETHEUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOPROMETHEUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOPROMETHEUS_TOKEN.sub(_aioprometheus_replace, text)
