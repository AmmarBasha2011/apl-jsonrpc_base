"""مولّد تلقائياً — مكتبة jsonrpc_base لـ APL.

مكتبة jsonrpc_base للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonrpc_base، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONRPC_BASE_FUNCS = {
    "جسونربك_أساس_جسونربك_بروتوكول_خطأ": "jsonrpc_base.jsonrpc.ProtocolError",
    "جسونربك_أساس_جسونربك_ترانسبورت_خطأ": "jsonrpc_base.jsonrpc.TransportError",
    "جسونربك_أساس_جسونربك_جسونربك_خطأ": "jsonrpc_base.jsonrpc.JSONRPCError",
    "جسونربك_أساس_جسونربك_ريسبونس": "jsonrpc_base.jsonrpc.Response",
    "جسونربك_أساس_جسونربك_ريسبونس_بارس_ريسبونس": "jsonrpc_base.jsonrpc.Response.parse_response",
    "جسونربك_أساس_جسونربك_ريسبونس_سيرياليز": "jsonrpc_base.jsonrpc.Response.serialize",
    "جسونربك_أساس_جسونربك_ريكويست": "jsonrpc_base.jsonrpc.Request",
    "جسونربك_أساس_جسونربك_ريكويست_بارس": "jsonrpc_base.jsonrpc.Request.parse",
    "جسونربك_أساس_جسونربك_ريكويست_بارس_ريسبونس": "jsonrpc_base.jsonrpc.Request.parse_response",
    "جسونربك_أساس_جسونربك_ريكويست_جلب_ارجس": "jsonrpc_base.jsonrpc.Request.get_args",
    "جسونربك_أساس_جسونربك_ريكويست_سيرياليز": "jsonrpc_base.jsonrpc.Request.serialize",
    "جسونربك_أساس_جسونربك_سيرفير": "jsonrpc_base.jsonrpc.Server",
    "جسونربك_أساس_جسونربك_سيرفير_اسينك_ريسيف_ريكويست": "jsonrpc_base.jsonrpc.Server.async_receive_request",
    "جسونربك_أساس_جسونربك_سيرفير_ريسيف_ريكويست": "jsonrpc_base.jsonrpc.Server.receive_request",
    "جسونربك_أساس_جسونربك_سيرفير_سيند_ميساج": "jsonrpc_base.jsonrpc.Server.send_message",
    "جسونربك_أساس_جسونربك_ميثود": "jsonrpc_base.jsonrpc.Method",
    "جسونربك_أساس_جسونربك_ميساج": "jsonrpc_base.jsonrpc.Message",
    "جسونربك_أساس_جسونربك_ميساج_بارس_ريسبونس": "jsonrpc_base.jsonrpc.Message.parse_response",
    "جسونربك_أساس_جسونربك_ميساج_سيرياليز": "jsonrpc_base.jsonrpc.Message.serialize",
}

JSONRPC_BASE_CONSTS = {
}

IMPORT_MODULES = ['jsonrpc_base', 'jsonrpc_base.jsonrpc']
IMPORT_CHECK = r"(?<![\w.])(?:jsonrpc_base)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONRPC_BASE_HELP = [
    "# jsonrpc_base - مكتبة jsonrpc_base للغة APL",
]

_JSONRPC_BASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonrpc_base_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONRPC_BASE_CONSTS:
        return JSONRPC_BASE_CONSTS[word]
    if word in JSONRPC_BASE_FUNCS:
        return JSONRPC_BASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONRPC_BASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONRPC_BASE_TOKEN.sub(_jsonrpc_base_replace, text)
