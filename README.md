Last updated: 2026-12-04

# مكتبة browserforge للغة APL

مكتبة browserforge للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `browserforge`.

## التثبيت

```
عمار مكتبة تحميل browserforge
```

أو من داخل مشروعك:

```apl
استورد browserforge
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `browserforge`، فلازم تكون متسطبة:

```
pip install browserforge
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 48، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بروسيرفورج_بيسيان_نيتورك_اري_اضمم` | `browserforge.bayesian_network.array_zip` | دالة |
| `بروسيرفورج_بيسيان_نيتورك_اري_تقاطع` | `browserforge.bayesian_network.array_intersection` | دالة |
| `بروسيرفورج_بيسيان_نيتورك_بيسيان_نود` | `browserforge.bayesian_network.BayesianNode` | دالة |
| `بروسيرفورج_بيسيان_نيتورك_بيسيان_نود_جلب_بروبابيليتيس_جيفين_كنون_قيم` | `browserforge.bayesian_network.BayesianNode.get_probabilities_given_known_values` | دالة |
| `بروسيرفورج_بيسيان_نيتورك_بيسيان_نود_عينة` | `browserforge.bayesian_network.BayesianNode.sample` | دالة |
| `بروسيرفورج_بيسيان_نيتورك_بيسيان_نود_عينة_اكوردينج_إلى_ريستريكتيونس` | `browserforge.bayesian_network.BayesianNode.sample_according_to_restrictions` | دالة |
| `بروسيرفورج_بيسيان_نيتورك_بيسيان_نود_عينة_عشوائي_قيمة_فروم_بوسيبيليتيس` | `browserforge.bayesian_network.BayesianNode.sample_random_value_from_possibilities` | دالة |
| `بروسيرفورج_بيسيان_نيتورك_بيسيان_نيتورك` | `browserforge.bayesian_network.BayesianNetwork` | دالة |
| `بروسيرفورج_بيسيان_نيتورك_بيسيان_نيتورك_جينيرات_عينة` | `browserforge.bayesian_network.BayesianNetwork.generate_sample` | دالة |
| `بروسيرفورج_بيسيان_نيتورك_بيسيان_نيتورك_جينيرات_كونسيستينت_عينة_وهين_بوسيبل` | `browserforge.bayesian_network.BayesianNetwork.generate_consistent_sample_when_possible` | دالة |
| `بروسيرفورج_بيسيان_نيتورك_بيسيان_نيتورك_ريكورسيفيلي_جينيرات_كونسيستينت_عينة_وهين_بوسيبل` | `browserforge.bayesian_network.BayesianNetwork.recursively_generate_consistent_sample_when_possible` | دالة |
| `بروسيرفورج_بيسيان_نيتورك_جلب_بوسيبل_قيم` | `browserforge.bayesian_network.get_possible_values` | دالة |
| `بروسيرفورج_بيسيان_نيتورك_صفّي_حسب_آخر_ليفيل_مفاتيح` | `browserforge.bayesian_network.filter_by_last_level_keys` | دالة |
| `بروسيرفورج_بيسيان_نيتورك_ونديبير` | `browserforge.bayesian_network.undeeper` | دالة |
| `بروسيرفورج_بيسيان_نيتورك_يكستراكت_جسون` | `browserforge.bayesian_network.extract_json` | دالة |
| `بروسيرفورج_دونلود_احذف` | `browserforge.download.Remove` | دالة |
| `بروسيرفورج_دونلود_دونلود` | `browserforge.download.Download` | دالة |
| `بروسيرفورج_دونلود_دونلود_يف_نوت_يكسيستس` | `browserforge.download.DownloadIfNotExists` | دالة |
| `بروسيرفورج_دونلود_هل_دونلوديد` | `browserforge.download.IsDownloaded` | دالة |
| `بروسيرفورج_فينجيربرينتس_جينيراتور_سكرين` | `browserforge.fingerprints.generator.Screen` | دالة |
| `بروسيرفورج_فينجيربرينتس_جينيراتور_سكرين_فينجيربرينت` | `browserforge.fingerprints.generator.ScreenFingerprint` | دالة |
| `بروسيرفورج_فينجيربرينتس_جينيراتور_سكرين_هل_ضبط` | `browserforge.fingerprints.generator.Screen.is_set` | دالة |
| `بروسيرفورج_فينجيربرينتس_جينيراتور_فيديو_كارد` | `browserforge.fingerprints.generator.VideoCard` | دالة |
| `بروسيرفورج_فينجيربرينتس_جينيراتور_فينجيربرينت` | `browserforge.fingerprints.generator.Fingerprint` | دالة |
| `بروسيرفورج_فينجيربرينتس_جينيراتور_فينجيربرينت_جينيراتور` | `browserforge.fingerprints.generator.FingerprintGenerator` | دالة |
| `بروسيرفورج_فينجيربرينتس_جينيراتور_فينجيربرينت_جينيراتور_بارتيال_كسب` | `browserforge.fingerprints.generator.FingerprintGenerator.partial_csp` | دالة |
| `بروسيرفورج_فينجيربرينتس_جينيراتور_فينجيربرينت_جينيراتور_جينيرات` | `browserforge.fingerprints.generator.FingerprintGenerator.generate` | دالة |
| `بروسيرفورج_فينجيربرينتس_جينيراتور_فينجيربرينت_دومبس` | `browserforge.fingerprints.generator.Fingerprint.dumps` | دالة |
| `بروسيرفورج_فينجيربرينتس_جينيراتور_نافيجاتور_فينجيربرينت` | `browserforge.fingerprints.generator.NavigatorFingerprint` | دالة |
| `بروسيرفورج_هيديرس_جينيراتور_بروسير` | `browserforge.headers.generator.Browser` | دالة |
| `بروسيرفورج_هيديرس_جينيراتور_هتب_بروسير_وبجيكت` | `browserforge.headers.generator.HttpBrowserObject` | دالة |
| `بروسيرفورج_هيديرس_جينيراتور_هيدير_جينيراتور` | `browserforge.headers.generator.HeaderGenerator` | دالة |
| `بروسيرفورج_هيديرس_جينيراتور_هيدير_جينيراتور_جينيرات` | `browserforge.headers.generator.HeaderGenerator.generate` | دالة |
| `بروسيرفورج_هيديرس_جينيراتور_هيدير_جينيراتور_صفّي_بروسير_هتب` | `browserforge.headers.generator.HeaderGenerator.filter_browser_http` | دالة |
| `بروسيرفورج_هيديرس_جينيراتور_هيدير_جينيراتور_صفّي_وثير_قيم` | `browserforge.headers.generator.HeaderGenerator.filter_other_values` | دالة |
| `بروسيرفورج_هيديرس_جينيراتور_هيدير_جينيراتور_وردير_هيديرس` | `browserforge.headers.generator.HeaderGenerator.order_headers` | دالة |
| `بروسيرفورج_هيديرس_وتيلس_باسكاليز` | `browserforge.headers.utils.pascalize` | دالة |
| `بروسيرفورج_هيديرس_وتيلس_باسكاليز_هيديرس` | `browserforge.headers.utils.pascalize_headers` | دالة |
| `بروسيرفورج_هيديرس_وتيلس_توبليفي` | `browserforge.headers.utils.tuplify` | دالة |
| `بروسيرفورج_هيديرس_وتيلس_جلب_بروسير` | `browserforge.headers.utils.get_browser` | دالة |
| `بروسيرفورج_هيديرس_وتيلس_جلب_وسير_اجينت` | `browserforge.headers.utils.get_user_agent` | دالة |
| `بروسيرفورج_ينجيكتورس_بليوريغت_ينجيكتور_اسينك_جديد_كونتيكست` | `browserforge.injectors.playwright.injector.AsyncNewContext` | دالة |
| `بروسيرفورج_ينجيكتورس_بليوريغت_ينجيكتور_جديد_كونتيكست` | `browserforge.injectors.playwright.injector.NewContext` | دالة |
| `بروسيرفورج_ينجيكتورس_بيبيتير_ينجيكتور_جديد_باج` | `browserforge.injectors.pyppeteer.injector.NewPage` | دالة |
| `بروسيرفورج_ينجيكتورس_وتيلس_تشيك_يف_ينستاليد` | `browserforge.injectors.utils.CheckIfInstalled` | دالة |
| `بروسيرفورج_ينجيكتورس_وتيلس_فقط_ينجيكتابل_هيديرس` | `browserforge.injectors.utils.only_injectable_headers` | دالة |
| `بروسيرفورج_ينجيكتورس_وتيلس_وتيلس_جس` | `browserforge.injectors.utils.utils_js` | دالة |
| `بروسيرفورج_ينجيكتورس_وتيلس_ينجيكت_فونكتيون` | `browserforge.injectors.utils.InjectFunction` | دالة |
| `بروسيرفورج_فينجيربرينتس_جينيراتور_USE_ورجسون` | `browserforge.fingerprints.generator.USE_ORJSON` | ثابت |
| `بروسيرفورج_هيديرس_جينيراتور_ميسينج_VALUE_داتاسيت_TOKEN` | `browserforge.headers.generator.MISSING_VALUE_DATASET_TOKEN` | ثابت |
