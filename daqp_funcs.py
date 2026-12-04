"""مولّد تلقائياً — مكتبة daqp لـ APL.

مكتبة daqp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية daqp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DAQP_FUNCS = {
    "داقب_موديل": "daqp.Model",
    "داقب_موديل_حدّث": "daqp.Model.update",
    "داقب_موديل_سوفت_ويغتس": "daqp.Model.soft_weights",
    "داقب_موديل_سولف": "daqp.Model.solve",
    "داقب_موديل_سيتوب": "daqp.Model.setup",
}

DAQP_CONSTS = {
    "داقب_EQ_ريدوكتيون_AUTO": "daqp.EQ_REDUCTION_AUTO",
    "داقب_EQ_ريدوكتيون_OFF": "daqp.EQ_REDUCTION_OFF",
    "داقب_EQ_ريدوكتيون_ON": "daqp.EQ_REDUCTION_ON",
}

IMPORT_MODULES = ['daqp']
IMPORT_CHECK = r"(?<![\w.])(?:daqp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DAQP_HELP = [
    "# daqp - مكتبة daqp للغة APL",
]

_DAQP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _daqp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DAQP_CONSTS:
        return DAQP_CONSTS[word]
    if word in DAQP_FUNCS:
        return DAQP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DAQP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DAQP_TOKEN.sub(_daqp_replace, text)
