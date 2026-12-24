"""مولّد تلقائياً — مكتبة acme_commerce لـ APL.

مكتبة acme_commerce للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية acme_commerce، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACME_COMMERCE_FUNCS = {
    "اكم_كوميرك_اكم_خطأ": "acme_commerce.AcmeError",
    "اكم_كوميرك_اكم_كلينت": "acme_commerce.AcmeClient",
    "اكم_كوميرك_ستوك": "acme_commerce.Stock",
    "اكم_كوميرك_ضرب": "acme_commerce.Product",
    "اكم_كوميرك_كاتالوج_كلينت": "acme_commerce.CatalogClient",
    "اكم_كوميرك_كاتالوج_كلينت_قائمة": "acme_commerce.CatalogClient.list",
    "اكم_كوميرك_كلي_بويلد_بارسير": "acme_commerce.cli.build_parser",
    "اكم_كوميرك_كلي_مين": "acme_commerce.cli.main",
    "اكم_كوميرك_وردير": "acme_commerce.Order",
    "اكم_كوميرك_وردير_عنصر": "acme_commerce.OrderItem",
    "اكم_كوميرك_ورديرس_كلينت": "acme_commerce.OrdersClient",
    "اكم_كوميرك_ورديرس_كلينت_إنشاء": "acme_commerce.OrdersClient.create",
    "اكم_كوميرك_ويبهوكس": "acme_commerce.Webhooks",
    "اكم_كوميرك_ويبهوكس_فيريفي": "acme_commerce.Webhooks.verify",
    "اكم_كوميرك_ينفينتوري_كلينت": "acme_commerce.InventoryClient",
    "اكم_كوميرك_ينفينتوري_كلينت_جلب": "acme_commerce.InventoryClient.get",
    "اكم_كوميرك_ينفينتوري_كلينت_ريسيرف": "acme_commerce.InventoryClient.reserve",
}

ACME_COMMERCE_CONSTS = {
    "اكم_كوميرك_افتراضي_BASE_URL": "acme_commerce.DEFAULT_BASE_URL",
    "اكم_كوميرك_ساندبوكس_BASE_URL": "acme_commerce.SANDBOX_BASE_URL",
}

IMPORT_MODULES = ['acme_commerce', 'acme_commerce.cli']
IMPORT_CHECK = r"(?<![\w.])(?:acme_commerce)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACME_COMMERCE_HELP = [
    "# acme_commerce - مكتبة acme_commerce للغة APL",
]

_ACME_COMMERCE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _acme_commerce_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACME_COMMERCE_CONSTS:
        return ACME_COMMERCE_CONSTS[word]
    if word in ACME_COMMERCE_FUNCS:
        return ACME_COMMERCE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACME_COMMERCE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACME_COMMERCE_TOKEN.sub(_acme_commerce_replace, text)
