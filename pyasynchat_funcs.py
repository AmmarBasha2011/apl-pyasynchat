"""مولّد تلقائياً — مكتبة pyasynchat لـ APL.

مكتبة asynchat للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asynchat، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYASYNCHAT_FUNCS = {
    "اسينتشات_اسينك_تشات": "asynchat.async_chat",
    "اسينتشات_اسينك_تشات_أغلق_وهين_دون": "asynchat.async_chat.close_when_done",
    "اسينتشات_اسينك_تشات_بوش": "asynchat.async_chat.push",
    "اسينتشات_اسينك_تشات_بوش_ويث_برودوسير": "asynchat.async_chat.push_with_producer",
    "اسينتشات_اسينك_تشات_تجاهل_بوفيرس": "asynchat.async_chat.discard_buffers",
    "اسينتشات_اسينك_تشات_جلب_تيرميناتور": "asynchat.async_chat.get_terminator",
    "اسينتشات_اسينك_تشات_ريدابل": "asynchat.async_chat.readable",
    "اسينتشات_اسينك_تشات_ضبط_تيرميناتور": "asynchat.async_chat.set_terminator",
    "اسينتشات_اسينك_تشات_فاوند_تيرميناتور": "asynchat.async_chat.found_terminator",
    "اسينتشات_اسينك_تشات_كوليكت_ينكومينج_بيانات": "asynchat.async_chat.collect_incoming_data",
    "اسينتشات_اسينك_تشات_هاندل_أغلق": "asynchat.async_chat.handle_close",
    "اسينتشات_اسينك_تشات_هاندل_اقرأ": "asynchat.async_chat.handle_read",
    "اسينتشات_اسينك_تشات_هاندل_اكتب": "asynchat.async_chat.handle_write",
    "اسينتشات_اسينك_تشات_وريتابل": "asynchat.async_chat.writable",
    "اسينتشات_اسينك_تشات_ينيتيات_سيند": "asynchat.async_chat.initiate_send",
    "اسينتشات_جد_بريفيكس_عند_نهاية": "asynchat.find_prefix_at_end",
    "اسينتشات_سيمبل_برودوسير": "asynchat.simple_producer",
    "اسينتشات_سيمبل_برودوسير_مور": "asynchat.simple_producer.more",
}

PYASYNCHAT_CONSTS = {
}

IMPORT_MODULES = ['asynchat']
IMPORT_CHECK = r"(?<![\w.])(?:asynchat)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYASYNCHAT_HELP = [
    "# pyasynchat - مكتبة asynchat للغة APL",
]

_PYASYNCHAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyasynchat_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYASYNCHAT_CONSTS:
        return PYASYNCHAT_CONSTS[word]
    if word in PYASYNCHAT_FUNCS:
        return PYASYNCHAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYASYNCHAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYASYNCHAT_TOKEN.sub(_pyasynchat_replace, text)
