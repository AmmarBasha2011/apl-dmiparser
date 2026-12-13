"""مولّد تلقائياً — مكتبة dmiparser لـ APL.

مكتبة dmiparser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dmiparser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DMIPARSER_FUNCS = {
    "دميبارسير_دميبارسير_دمي_بارسير": "dmiparser.dmiparser.DmiParser",
    "دميبارسير_دميبارسير_دمي_بارسير_حالة": "dmiparser.dmiparser.DmiParserState",
    "دميبارسير_دميبارسير_دمي_بارسير_سيكتيون": "dmiparser.dmiparser.DmiParserSection",
    "دميبارسير_دميبارسير_دمي_بارسير_سيكتيون_ألحق": "dmiparser.dmiparser.DmiParserSection.append",
    "دميبارسير_دميبارسير_دمي_بارسير_سيكتيون_بروب": "dmiparser.dmiparser.DmiParserSectionProp",
    "دميبارسير_دميبارسير_دمي_بارسير_سيكتيون_بروب_ألحق": "dmiparser.dmiparser.DmiParserSectionProp.append",
    "دميبارسير_دميبارسير_دمي_بارسير_سيكتيون_هاندل": "dmiparser.dmiparser.DmiParserSectionHandle",
    "دميبارسير_دميبارسير_فورمات_اوتبوت": "dmiparser.dmiparser.format_output",
    "دميبارسير_دميديكودير_دميديكودير_دمي_ديكودير": "dmiparser.dmidecoder.dmidecoder.DmiDecoder",
    "دميبارسير_دميديكودير_دميديكودير_دمي_ديكودير_جلب": "dmiparser.dmidecoder.dmidecoder.DmiDecoder.get",
    "دميبارسير_دميديكودير_دميديكودير_دمي_ديكودير_جلب_بروب": "dmiparser.dmidecoder.dmidecoder.DmiDecoder.getProp",
    "دميبارسير_دميديكودير_مين": "dmiparser.dmidecoder.main",
    "دميبارسير_مين": "dmiparser.main",
}

DMIPARSER_CONSTS = {
}

IMPORT_MODULES = ['dmiparser', 'dmiparser.dmidecoder', 'dmiparser.dmidecoder.dmidecoder', 'dmiparser.dmiparser']
IMPORT_CHECK = r"(?<![\w.])(?:dmiparser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DMIPARSER_HELP = [
    "# dmiparser - مكتبة dmiparser للغة APL",
]

_DMIPARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dmiparser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DMIPARSER_CONSTS:
        return DMIPARSER_CONSTS[word]
    if word in DMIPARSER_FUNCS:
        return DMIPARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DMIPARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DMIPARSER_TOKEN.sub(_dmiparser_replace, text)
