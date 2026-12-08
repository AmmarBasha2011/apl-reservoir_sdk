"""مولّد تلقائياً — مكتبة reservoir_sdk لـ APL.

مكتبة examples للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية examples، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RESERVOIR_SDK_FUNCS = {
    "يكسامبليس_ترانسفورمير_داتاسيت_باتش": "examples.transformer.dataset.Batch",
    "يكسامبليس_ترانسفورمير_داتاسيت_حمّل_اسي_داتاسيت": "examples.transformer.dataset.load_ascii_dataset",
    "يكسامبليس_ترانسفورمير_داتاسيت_شوفل": "examples.transformer.dataset.shuffle",
    "يكسامبليس_ترانسفورمير_داتاسيت_كرر": "examples.transformer.dataset.repeat",
    "يكسامبليس_سيمبل_كويري_مين": "examples.simple_query.main",
    "يكسامبليس_كريتور_كويري_مين": "examples.creator_query.main",
}

RESERVOIR_SDK_CONSTS = {
    "يكسامبليس_ترانسفورمير_داتاسيت_PAD_TOKEN": "examples.transformer.dataset.PAD_TOKEN",
    "يكسامبليس_ترانسفورمير_داتاسيت_VOCAB_SIZE": "examples.transformer.dataset.VOCAB_SIZE",
}

IMPORT_MODULES = ['examples', 'examples.creator_query', 'examples.simple_query', 'examples.transformer.dataset']
IMPORT_CHECK = r"(?<![\w.])(?:examples)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RESERVOIR_SDK_HELP = [
    "# reservoir_sdk - مكتبة examples للغة APL",
]

_RESERVOIR_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _reservoir_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RESERVOIR_SDK_CONSTS:
        return RESERVOIR_SDK_CONSTS[word]
    if word in RESERVOIR_SDK_FUNCS:
        return RESERVOIR_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RESERVOIR_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RESERVOIR_SDK_TOKEN.sub(_reservoir_sdk_replace, text)
