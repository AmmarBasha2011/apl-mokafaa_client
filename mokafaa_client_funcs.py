"""مولّد تلقائياً — مكتبة mokafaa_client لـ APL.

مكتبة mokafaa_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mokafaa_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOKAFAA_CLIENT_FUNCS = {
    "موكافا_كلينت_كلينت_موكافا_كلينت": "mokafaa_client.client.MokafaaClient",
    "موكافا_كلينت_كلينت_موكافا_كلينت_اعكس_ترانساكتيون": "mokafaa_client.client.MokafaaClient.reverse_transaction",
    "موكافا_كلينت_كلينت_موكافا_كلينت_اوثوريز_كوستومير": "mokafaa_client.client.MokafaaClient.authorize_customer",
    "موكافا_كلينت_كلينت_موكافا_كلينت_جلب_وث_توكين": "mokafaa_client.client.MokafaaClient.get_oauth_token",
    "موكافا_كلينت_كلينت_موكافا_كلينت_ريديم_بوينتس": "mokafaa_client.client.MokafaaClient.redeem_points",
}

MOKAFAA_CLIENT_CONSTS = {
}

IMPORT_MODULES = ['mokafaa_client', 'mokafaa_client.client']
IMPORT_CHECK = r"(?<![\w.])(?:mokafaa_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOKAFAA_CLIENT_HELP = [
    "# mokafaa_client - مكتبة mokafaa_client للغة APL",
]

_MOKAFAA_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mokafaa_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOKAFAA_CLIENT_CONSTS:
        return MOKAFAA_CLIENT_CONSTS[word]
    if word in MOKAFAA_CLIENT_FUNCS:
        return MOKAFAA_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOKAFAA_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOKAFAA_CLIENT_TOKEN.sub(_mokafaa_client_replace, text)
