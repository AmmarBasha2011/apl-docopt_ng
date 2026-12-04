"""مولّد تلقائياً — مكتبة docopt_ng لـ APL.

مكتبة docopt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية docopt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOCOPT_NG_FUNCS = {
    "دوكوبت_ارجومينت": "docopt.Argument",
    "دوكوبت_ارجومينت_سينجل_طابق": "docopt.Argument.single_match",
    "دوكوبت_باتيرن": "docopt.Pattern",
    "دوكوبت_بارس_اتوم": "docopt.parse_atom",
    "دوكوبت_بارس_ارجف": "docopt.parse_argv",
    "دوكوبت_بارس_باتيرن": "docopt.parse_pattern",
    "دوكوبت_بارس_تسلسل": "docopt.parse_seq",
    "دوكوبت_بارس_خيارات": "docopt.parse_options",
    "دوكوبت_بارس_دوكسترينج_سيكتيونس": "docopt.parse_docstring_sections",
    "دوكوبت_بارس_شورتس": "docopt.parse_shorts",
    "دوكوبت_بارس_لونجير": "docopt.parse_longer",
    "دوكوبت_بارس_يكسبر": "docopt.parse_expr",
    "دوكوبت_بارسيد_خيارات": "docopt.ParsedOptions",
    "دوكوبت_برانتش_باتيرن": "docopt.BranchPattern",
    "دوكوبت_برانتش_باتيرن_طابق": "docopt.BranchPattern.match",
    "دوكوبت_برانتش_باتيرن_فلات": "docopt.BranchPattern.flat",
    "دوكوبت_برانتش_باتيرن_فيكس": "docopt.BranchPattern.fix",
    "دوكوبت_برانتش_باتيرن_فيكس_ريبيتينج_ارجومينتس": "docopt.BranchPattern.fix_repeating_arguments",
    "دوكوبت_برانتش_باتيرن_فيكس_يدينتيتيس": "docopt.BranchPattern.fix_identities",
    "دوكوبت_ترانسفورم": "docopt.transform",
    "دوكوبت_توكينس": "docopt.Tokens",
    "دوكوبت_توكينس_فروم_باتيرن": "docopt.Tokens.from_pattern",
    "دوكوبت_توكينس_كورينت": "docopt.Tokens.current",
    "دوكوبت_توكينس_موف": "docopt.Tokens.move",
    "دوكوبت_خيار": "docopt.Option",
    "دوكوبت_خيار_بارس": "docopt.Option.parse",
    "دوكوبت_خيار_سينجل_طابق": "docopt.Option.single_match",
    "دوكوبت_خيارات_شورتكوت": "docopt.OptionsShortcut",
    "دوكوبت_دوك_سيكتيونس": "docopt.DocSections",
    "دوكوبت_دوكوبت": "docopt.docopt",
    "دوكوبت_دوكوبت_لانجواج_خطأ": "docopt.DocoptLanguageError",
    "دوكوبت_دوكوبت_يكسيت": "docopt.DocoptExit",
    "دوكوبت_ريكويريد": "docopt.Required",
    "دوكوبت_ريكويريد_طابق": "docopt.Required.match",
    "دوكوبت_فورمال_وساج": "docopt.formal_usage",
    "دوكوبت_كوماند": "docopt.Command",
    "دوكوبت_كوماند_سينجل_طابق": "docopt.Command.single_match",
    "دوكوبت_ليف_باتيرن": "docopt.LeafPattern",
    "دوكوبت_ليف_باتيرن_سينجل_طابق": "docopt.LeafPattern.single_match",
    "دوكوبت_ليف_باتيرن_طابق": "docopt.LeafPattern.match",
    "دوكوبت_ليف_باتيرن_فلات": "docopt.LeafPattern.flat",
    "دوكوبت_ليفينشتين": "docopt.levenshtein",
    "دوكوبت_ليفينشتين_نورم": "docopt.levenshtein_norm",
    "دوكوبت_لينت_دوكسترينج": "docopt.lint_docstring",
    "دوكوبت_نوت_ريكويريد": "docopt.NotRequired",
    "دوكوبت_نوت_ريكويريد_طابق": "docopt.NotRequired.match",
    "دوكوبت_واحد_ور_مور": "docopt.OneOrMore",
    "دوكوبت_واحد_ور_مور_طابق": "docopt.OneOrMore.match",
    "دوكوبت_يثير": "docopt.Either",
    "دوكوبت_يثير_طابق": "docopt.Either.match",
    "دوكوبت_يكستراس": "docopt.extras",
}

DOCOPT_NG_CONSTS = {
}

IMPORT_MODULES = ['docopt']
IMPORT_CHECK = r"(?<![\w.])(?:docopt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOCOPT_NG_HELP = [
    "# docopt_ng - مكتبة docopt للغة APL",
]

_DOCOPT_NG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _docopt_ng_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOCOPT_NG_CONSTS:
        return DOCOPT_NG_CONSTS[word]
    if word in DOCOPT_NG_FUNCS:
        return DOCOPT_NG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOCOPT_NG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOCOPT_NG_TOKEN.sub(_docopt_ng_replace, text)
