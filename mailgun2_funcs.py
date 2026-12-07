"""مولّد تلقائياً — مكتبة mailgun2 لـ APL.

مكتبة mailgun2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mailgun2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAILGUN2_FUNCS = {
    "ميلجون_2_ميلجون_ميلجون": "mailgun2.mailgun.Mailgun",
    "ميلجون_2_ميلجون_ميلجون_أضف_قائمة_ميمبير": "mailgun2.mailgun.Mailgun.add_list_member",
    "ميلجون_2_ميلجون_ميلجون_إنشاء_قائمة": "mailgun2.mailgun.Mailgun.create_list",
    "ميلجون_2_ميلجون_ميلجون_بوست": "mailgun2.mailgun.Mailgun.post",
    "ميلجون_2_ميلجون_ميلجون_جلب": "mailgun2.mailgun.Mailgun.get",
    "ميلجون_2_ميلجون_ميلجون_جلب_يفينتس": "mailgun2.mailgun.Mailgun.get_events",
    "ميلجون_2_ميلجون_ميلجون_سيند_ميساج": "mailgun2.mailgun.Mailgun.send_message",
    "ميلجون_2_ميلجون_ميلجون_فاليدات": "mailgun2.mailgun.Mailgun.validate",
    "ميلجون_2_ميلجون_ميلجون_فيريفي_اوثينتيسيتي": "mailgun2.mailgun.Mailgun.verify_authenticity",
}

MAILGUN2_CONSTS = {
    "ميلجون_2_ميلجون_BASE_URL": "mailgun2.mailgun.BASE_URL",
}

IMPORT_MODULES = ['mailgun2', 'mailgun2.mailgun']
IMPORT_CHECK = r"(?<![\w.])(?:mailgun2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAILGUN2_HELP = [
    "# mailgun2 - مكتبة mailgun2 للغة APL",
]

_MAILGUN2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mailgun2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAILGUN2_CONSTS:
        return MAILGUN2_CONSTS[word]
    if word in MAILGUN2_FUNCS:
        return MAILGUN2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAILGUN2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAILGUN2_TOKEN.sub(_mailgun2_replace, text)
