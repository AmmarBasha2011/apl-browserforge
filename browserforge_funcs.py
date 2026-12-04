"""مولّد تلقائياً — مكتبة browserforge لـ APL.

مكتبة browserforge للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية browserforge، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BROWSERFORGE_FUNCS = {
    "بروسيرفورج_بيسيان_نيتورك_اري_اضمم": "browserforge.bayesian_network.array_zip",
    "بروسيرفورج_بيسيان_نيتورك_اري_تقاطع": "browserforge.bayesian_network.array_intersection",
    "بروسيرفورج_بيسيان_نيتورك_بيسيان_نود": "browserforge.bayesian_network.BayesianNode",
    "بروسيرفورج_بيسيان_نيتورك_بيسيان_نود_جلب_بروبابيليتيس_جيفين_كنون_قيم": "browserforge.bayesian_network.BayesianNode.get_probabilities_given_known_values",
    "بروسيرفورج_بيسيان_نيتورك_بيسيان_نود_عينة": "browserforge.bayesian_network.BayesianNode.sample",
    "بروسيرفورج_بيسيان_نيتورك_بيسيان_نود_عينة_اكوردينج_إلى_ريستريكتيونس": "browserforge.bayesian_network.BayesianNode.sample_according_to_restrictions",
    "بروسيرفورج_بيسيان_نيتورك_بيسيان_نود_عينة_عشوائي_قيمة_فروم_بوسيبيليتيس": "browserforge.bayesian_network.BayesianNode.sample_random_value_from_possibilities",
    "بروسيرفورج_بيسيان_نيتورك_بيسيان_نيتورك": "browserforge.bayesian_network.BayesianNetwork",
    "بروسيرفورج_بيسيان_نيتورك_بيسيان_نيتورك_جينيرات_عينة": "browserforge.bayesian_network.BayesianNetwork.generate_sample",
    "بروسيرفورج_بيسيان_نيتورك_بيسيان_نيتورك_جينيرات_كونسيستينت_عينة_وهين_بوسيبل": "browserforge.bayesian_network.BayesianNetwork.generate_consistent_sample_when_possible",
    "بروسيرفورج_بيسيان_نيتورك_بيسيان_نيتورك_ريكورسيفيلي_جينيرات_كونسيستينت_عينة_وهين_بوسيبل": "browserforge.bayesian_network.BayesianNetwork.recursively_generate_consistent_sample_when_possible",
    "بروسيرفورج_بيسيان_نيتورك_جلب_بوسيبل_قيم": "browserforge.bayesian_network.get_possible_values",
    "بروسيرفورج_بيسيان_نيتورك_صفّي_حسب_آخر_ليفيل_مفاتيح": "browserforge.bayesian_network.filter_by_last_level_keys",
    "بروسيرفورج_بيسيان_نيتورك_ونديبير": "browserforge.bayesian_network.undeeper",
    "بروسيرفورج_بيسيان_نيتورك_يكستراكت_جسون": "browserforge.bayesian_network.extract_json",
    "بروسيرفورج_دونلود_احذف": "browserforge.download.Remove",
    "بروسيرفورج_دونلود_دونلود": "browserforge.download.Download",
    "بروسيرفورج_دونلود_دونلود_يف_نوت_يكسيستس": "browserforge.download.DownloadIfNotExists",
    "بروسيرفورج_دونلود_هل_دونلوديد": "browserforge.download.IsDownloaded",
    "بروسيرفورج_فينجيربرينتس_جينيراتور_سكرين": "browserforge.fingerprints.generator.Screen",
    "بروسيرفورج_فينجيربرينتس_جينيراتور_سكرين_فينجيربرينت": "browserforge.fingerprints.generator.ScreenFingerprint",
    "بروسيرفورج_فينجيربرينتس_جينيراتور_سكرين_هل_ضبط": "browserforge.fingerprints.generator.Screen.is_set",
    "بروسيرفورج_فينجيربرينتس_جينيراتور_فيديو_كارد": "browserforge.fingerprints.generator.VideoCard",
    "بروسيرفورج_فينجيربرينتس_جينيراتور_فينجيربرينت": "browserforge.fingerprints.generator.Fingerprint",
    "بروسيرفورج_فينجيربرينتس_جينيراتور_فينجيربرينت_جينيراتور": "browserforge.fingerprints.generator.FingerprintGenerator",
    "بروسيرفورج_فينجيربرينتس_جينيراتور_فينجيربرينت_جينيراتور_بارتيال_كسب": "browserforge.fingerprints.generator.FingerprintGenerator.partial_csp",
    "بروسيرفورج_فينجيربرينتس_جينيراتور_فينجيربرينت_جينيراتور_جينيرات": "browserforge.fingerprints.generator.FingerprintGenerator.generate",
    "بروسيرفورج_فينجيربرينتس_جينيراتور_فينجيربرينت_دومبس": "browserforge.fingerprints.generator.Fingerprint.dumps",
    "بروسيرفورج_فينجيربرينتس_جينيراتور_نافيجاتور_فينجيربرينت": "browserforge.fingerprints.generator.NavigatorFingerprint",
    "بروسيرفورج_هيديرس_جينيراتور_بروسير": "browserforge.headers.generator.Browser",
    "بروسيرفورج_هيديرس_جينيراتور_هتب_بروسير_وبجيكت": "browserforge.headers.generator.HttpBrowserObject",
    "بروسيرفورج_هيديرس_جينيراتور_هيدير_جينيراتور": "browserforge.headers.generator.HeaderGenerator",
    "بروسيرفورج_هيديرس_جينيراتور_هيدير_جينيراتور_جينيرات": "browserforge.headers.generator.HeaderGenerator.generate",
    "بروسيرفورج_هيديرس_جينيراتور_هيدير_جينيراتور_صفّي_بروسير_هتب": "browserforge.headers.generator.HeaderGenerator.filter_browser_http",
    "بروسيرفورج_هيديرس_جينيراتور_هيدير_جينيراتور_صفّي_وثير_قيم": "browserforge.headers.generator.HeaderGenerator.filter_other_values",
    "بروسيرفورج_هيديرس_جينيراتور_هيدير_جينيراتور_وردير_هيديرس": "browserforge.headers.generator.HeaderGenerator.order_headers",
    "بروسيرفورج_هيديرس_وتيلس_باسكاليز": "browserforge.headers.utils.pascalize",
    "بروسيرفورج_هيديرس_وتيلس_باسكاليز_هيديرس": "browserforge.headers.utils.pascalize_headers",
    "بروسيرفورج_هيديرس_وتيلس_توبليفي": "browserforge.headers.utils.tuplify",
    "بروسيرفورج_هيديرس_وتيلس_جلب_بروسير": "browserforge.headers.utils.get_browser",
    "بروسيرفورج_هيديرس_وتيلس_جلب_وسير_اجينت": "browserforge.headers.utils.get_user_agent",
    "بروسيرفورج_ينجيكتورس_بليوريغت_ينجيكتور_اسينك_جديد_كونتيكست": "browserforge.injectors.playwright.injector.AsyncNewContext",
    "بروسيرفورج_ينجيكتورس_بليوريغت_ينجيكتور_جديد_كونتيكست": "browserforge.injectors.playwright.injector.NewContext",
    "بروسيرفورج_ينجيكتورس_بيبيتير_ينجيكتور_جديد_باج": "browserforge.injectors.pyppeteer.injector.NewPage",
    "بروسيرفورج_ينجيكتورس_وتيلس_تشيك_يف_ينستاليد": "browserforge.injectors.utils.CheckIfInstalled",
    "بروسيرفورج_ينجيكتورس_وتيلس_فقط_ينجيكتابل_هيديرس": "browserforge.injectors.utils.only_injectable_headers",
    "بروسيرفورج_ينجيكتورس_وتيلس_وتيلس_جس": "browserforge.injectors.utils.utils_js",
    "بروسيرفورج_ينجيكتورس_وتيلس_ينجيكت_فونكتيون": "browserforge.injectors.utils.InjectFunction",
}

BROWSERFORGE_CONSTS = {
    "بروسيرفورج_فينجيربرينتس_جينيراتور_USE_ورجسون": "browserforge.fingerprints.generator.USE_ORJSON",
    "بروسيرفورج_هيديرس_جينيراتور_ميسينج_VALUE_داتاسيت_TOKEN": "browserforge.headers.generator.MISSING_VALUE_DATASET_TOKEN",
}

IMPORT_MODULES = ['browserforge', 'browserforge.bayesian_network', 'browserforge.download', 'browserforge.fingerprints.generator', 'browserforge.headers.generator', 'browserforge.headers.utils', 'browserforge.injectors.playwright.injector', 'browserforge.injectors.pyppeteer.injector', 'browserforge.injectors.utils']
IMPORT_CHECK = r"(?<![\w.])(?:browserforge)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BROWSERFORGE_HELP = [
    "# browserforge - مكتبة browserforge للغة APL",
]

_BROWSERFORGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _browserforge_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BROWSERFORGE_CONSTS:
        return BROWSERFORGE_CONSTS[word]
    if word in BROWSERFORGE_FUNCS:
        return BROWSERFORGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BROWSERFORGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BROWSERFORGE_TOKEN.sub(_browserforge_replace, text)
