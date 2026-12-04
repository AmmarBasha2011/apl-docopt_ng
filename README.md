# مكتبة docopt_ng للغة APL

مكتبة docopt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `docopt`.

## التثبيت

```
عمار مكتبة تحميل docopt_ng
```

أو من داخل مشروعك:

```apl
استورد docopt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `docopt`، فلازم تكون متسطبة:

```
pip install docopt-ng
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 51، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دوكوبت_ارجومينت` | `docopt.Argument` | دالة |
| `دوكوبت_ارجومينت_سينجل_طابق` | `docopt.Argument.single_match` | دالة |
| `دوكوبت_باتيرن` | `docopt.Pattern` | دالة |
| `دوكوبت_بارس_اتوم` | `docopt.parse_atom` | دالة |
| `دوكوبت_بارس_ارجف` | `docopt.parse_argv` | دالة |
| `دوكوبت_بارس_باتيرن` | `docopt.parse_pattern` | دالة |
| `دوكوبت_بارس_تسلسل` | `docopt.parse_seq` | دالة |
| `دوكوبت_بارس_خيارات` | `docopt.parse_options` | دالة |
| `دوكوبت_بارس_دوكسترينج_سيكتيونس` | `docopt.parse_docstring_sections` | دالة |
| `دوكوبت_بارس_شورتس` | `docopt.parse_shorts` | دالة |
| `دوكوبت_بارس_لونجير` | `docopt.parse_longer` | دالة |
| `دوكوبت_بارس_يكسبر` | `docopt.parse_expr` | دالة |
| `دوكوبت_بارسيد_خيارات` | `docopt.ParsedOptions` | دالة |
| `دوكوبت_برانتش_باتيرن` | `docopt.BranchPattern` | دالة |
| `دوكوبت_برانتش_باتيرن_طابق` | `docopt.BranchPattern.match` | دالة |
| `دوكوبت_برانتش_باتيرن_فلات` | `docopt.BranchPattern.flat` | دالة |
| `دوكوبت_برانتش_باتيرن_فيكس` | `docopt.BranchPattern.fix` | دالة |
| `دوكوبت_برانتش_باتيرن_فيكس_ريبيتينج_ارجومينتس` | `docopt.BranchPattern.fix_repeating_arguments` | دالة |
| `دوكوبت_برانتش_باتيرن_فيكس_يدينتيتيس` | `docopt.BranchPattern.fix_identities` | دالة |
| `دوكوبت_ترانسفورم` | `docopt.transform` | دالة |
| `دوكوبت_توكينس` | `docopt.Tokens` | دالة |
| `دوكوبت_توكينس_فروم_باتيرن` | `docopt.Tokens.from_pattern` | دالة |
| `دوكوبت_توكينس_كورينت` | `docopt.Tokens.current` | دالة |
| `دوكوبت_توكينس_موف` | `docopt.Tokens.move` | دالة |
| `دوكوبت_خيار` | `docopt.Option` | دالة |
| `دوكوبت_خيار_بارس` | `docopt.Option.parse` | دالة |
| `دوكوبت_خيار_سينجل_طابق` | `docopt.Option.single_match` | دالة |
| `دوكوبت_خيارات_شورتكوت` | `docopt.OptionsShortcut` | دالة |
| `دوكوبت_دوك_سيكتيونس` | `docopt.DocSections` | دالة |
| `دوكوبت_دوكوبت` | `docopt.docopt` | دالة |
| `دوكوبت_دوكوبت_لانجواج_خطأ` | `docopt.DocoptLanguageError` | دالة |
| `دوكوبت_دوكوبت_يكسيت` | `docopt.DocoptExit` | دالة |
| `دوكوبت_ريكويريد` | `docopt.Required` | دالة |
| `دوكوبت_ريكويريد_طابق` | `docopt.Required.match` | دالة |
| `دوكوبت_فورمال_وساج` | `docopt.formal_usage` | دالة |
| `دوكوبت_كوماند` | `docopt.Command` | دالة |
| `دوكوبت_كوماند_سينجل_طابق` | `docopt.Command.single_match` | دالة |
| `دوكوبت_ليف_باتيرن` | `docopt.LeafPattern` | دالة |
| `دوكوبت_ليف_باتيرن_سينجل_طابق` | `docopt.LeafPattern.single_match` | دالة |
| `دوكوبت_ليف_باتيرن_طابق` | `docopt.LeafPattern.match` | دالة |
| `دوكوبت_ليف_باتيرن_فلات` | `docopt.LeafPattern.flat` | دالة |
| `دوكوبت_ليفينشتين` | `docopt.levenshtein` | دالة |
| `دوكوبت_ليفينشتين_نورم` | `docopt.levenshtein_norm` | دالة |
| `دوكوبت_لينت_دوكسترينج` | `docopt.lint_docstring` | دالة |
| `دوكوبت_نوت_ريكويريد` | `docopt.NotRequired` | دالة |
| `دوكوبت_نوت_ريكويريد_طابق` | `docopt.NotRequired.match` | دالة |
| `دوكوبت_واحد_ور_مور` | `docopt.OneOrMore` | دالة |
| `دوكوبت_واحد_ور_مور_طابق` | `docopt.OneOrMore.match` | دالة |
| `دوكوبت_يثير` | `docopt.Either` | دالة |
| `دوكوبت_يثير_طابق` | `docopt.Either.match` | دالة |
| `دوكوبت_يكستراس` | `docopt.extras` | دالة |
