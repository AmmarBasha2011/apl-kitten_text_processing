"""مولّد تلقائياً — مكتبة kitten_text_processing لـ APL.

مكتبة kitten_text_processing للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kitten_text_processing، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KITTEN_TEXT_PROCESSING_FUNCS = {
    "باي_موجة_ثالثة_نورماليزير_لانجواج_كود": "kitten_text_processing.normalizer.language_code",
    "باي_موجة_ثالثة_نورماليزير_نورماليز_نص": "kitten_text_processing.normalizer.normalize_text",
    "باي_موجة_ثالثة_نورماليزير_نورماليزير": "kitten_text_processing.normalizer.Normalizer",
    "باي_موجة_ثالثة_نورماليزير_نورماليزير_نورماليز": "kitten_text_processing.normalizer.Normalizer.normalize",
    "باي_موجة_ثالثة_نورماليزير_نورماليزير_نورماليز_قائمة": "kitten_text_processing.normalizer.Normalizer.normalize_list",
    "باي_موجة_ثالثة_نورماليزير_وارم": "kitten_text_processing.normalizer.warm",
}

KITTEN_TEXT_PROCESSING_CONSTS = {
    "باي_موجة_ثالثة_بريسيرفيس_سينتينيلس": "kitten_text_processing.PRESERVES_SENTINELS",
    "باي_موجة_ثالثة_نورماليزير_بريسيرفيس_سينتينيلس": "kitten_text_processing.normalizer.PRESERVES_SENTINELS",
}

IMPORT_MODULES = ['kitten_text_processing', 'kitten_text_processing.normalizer']
IMPORT_CHECK = r"(?<![\w.])(?:kitten_text_processing)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KITTEN_TEXT_PROCESSING_HELP = [
    "# kitten_text_processing - مكتبة kitten_text_processing للغة APL",
]

_KITTEN_TEXT_PROCESSING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kitten_text_processing_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KITTEN_TEXT_PROCESSING_CONSTS:
        return KITTEN_TEXT_PROCESSING_CONSTS[word]
    if word in KITTEN_TEXT_PROCESSING_FUNCS:
        return KITTEN_TEXT_PROCESSING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KITTEN_TEXT_PROCESSING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KITTEN_TEXT_PROCESSING_TOKEN.sub(_kitten_text_processing_replace, text)
