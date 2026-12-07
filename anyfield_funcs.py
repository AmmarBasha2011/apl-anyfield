"""مولّد تلقائياً — مكتبة anyfield لـ APL.

مكتبة anyfield للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية anyfield، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANYFIELD_FUNCS = {
    "انيفيلد_C_فيلد": "anyfield.CField",
    "انيفيلد_C_فيلد_ق_يحتوي": "anyfield.CField.q_contains",
    "انيفيلد_C_فيلد_ق_ين": "anyfield.CField.q_in",
    "انيفيلد_S_عرض": "anyfield.SView",
    "انيفيلد_S_فيلد": "anyfield.SField",
    "انيفيلد_S_فيلد_ق_يحتوي": "anyfield.SField.q_contains",
    "انيفيلد_S_فيلد_ق_ين": "anyfield.SField.q_in",
    "انيفيلد_S_فيلد_ميتا": "anyfield.SFieldMeta",
    "انيفيلد_S_فيلد_ميتا_أضف_وبيراتيون": "anyfield.SFieldMeta.add_operation",
    "انيفيلد_إلى_S_فيلد": "anyfield.toSField",
    "انيفيلد_إلى_فن": "anyfield.toFn",
    "انيفيلد_بلاك_هولدير_كلاس": "anyfield.PlaceHolderClass",
    "انيفيلد_كومبوت_حالة": "anyfield.ComputeState",
    "انيفيلد_كومبوت_حالة_ريسولف": "anyfield.ComputeState.resolve",
    "انيفيلد_هاندل_حالة": "anyfield.handle_state",
    "انيفيلد_هاندل_سفيلد": "anyfield.handle_sfield",
    "انيفيلد_وبيراتور": "anyfield.Operator",
}

ANYFIELD_CONSTS = {
}

IMPORT_MODULES = ['anyfield']
IMPORT_CHECK = r"(?<![\w.])(?:anyfield)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANYFIELD_HELP = [
    "# anyfield - مكتبة anyfield للغة APL",
]

_ANYFIELD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _anyfield_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANYFIELD_CONSTS:
        return ANYFIELD_CONSTS[word]
    if word in ANYFIELD_FUNCS:
        return ANYFIELD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANYFIELD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANYFIELD_TOKEN.sub(_anyfield_replace, text)
