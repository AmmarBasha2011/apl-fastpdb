"""مولّد تلقائياً — مكتبة fastpdb لـ APL.

مكتبة fastpdb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastpdb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTPDB_FUNCS = {
    "فاستبدب_PDB_ملف": "fastpdb.PDBFile",
    "فاستبدب_PDB_ملف_اقرأ": "fastpdb.PDBFile.read",
    "فاستبدب_PDB_ملف_جلب_ريمارك": "fastpdb.PDBFile.get_remark",
    "فاستبدب_PDB_ملف_جلب_ستروكتور": "fastpdb.PDBFile.get_structure",
    "فاستبدب_PDB_ملف_جلب_كورد": "fastpdb.PDBFile.get_coord",
    "فاستبدب_PDB_ملف_جلب_موديل_عدد": "fastpdb.PDBFile.get_model_count",
    "فاستبدب_PDB_ملف_ضبط_ستروكتور": "fastpdb.PDBFile.set_structure",
}

FASTPDB_CONSTS = {
}

IMPORT_MODULES = ['fastpdb']
IMPORT_CHECK = r"(?<![\w.])(?:fastpdb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTPDB_HELP = [
    "# fastpdb - مكتبة fastpdb للغة APL",
]

_FASTPDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastpdb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTPDB_CONSTS:
        return FASTPDB_CONSTS[word]
    if word in FASTPDB_FUNCS:
        return FASTPDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTPDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTPDB_TOKEN.sub(_fastpdb_replace, text)
