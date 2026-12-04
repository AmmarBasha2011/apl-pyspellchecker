"""مولّد تلقائياً — مكتبة pyspellchecker لـ APL.

مكتبة spellchecker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spellchecker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSPELLCHECKER_FUNCS = {
    "سبيلتشيكير_سبيلتشيكير_سبيل_تشيكير": "spellchecker.spellchecker.SpellChecker",
    "سبيلتشيكير_سبيلتشيكير_سبيل_تشيكير_قسّم_كلمات": "spellchecker.spellchecker.SpellChecker.split_words",
    "سبيلتشيكير_سبيلتشيكير_سبيل_تشيكير_كانديداتيس": "spellchecker.spellchecker.SpellChecker.candidates",
    "سبيلتشيكير_سبيلتشيكير_سبيل_تشيكير_كلمة_وساج_فريكوينسي": "spellchecker.spellchecker.SpellChecker.word_usage_frequency",
    "سبيلتشيكير_سبيلتشيكير_سبيل_تشيكير_كنون": "spellchecker.spellchecker.SpellChecker.known",
    "سبيلتشيكير_سبيلتشيكير_سبيل_تشيكير_كوريكتيون": "spellchecker.spellchecker.SpellChecker.correction",
    "سبيلتشيكير_سبيلتشيكير_سبيل_تشيكير_لانجواجيس": "spellchecker.spellchecker.SpellChecker.languages",
    "سبيلتشيكير_سبيلتشيكير_سبيل_تشيكير_ونكنون": "spellchecker.spellchecker.SpellChecker.unknown",
    "سبيلتشيكير_سبيلتشيكير_سبيل_تشيكير_يديت_ديستانك_1": "spellchecker.spellchecker.SpellChecker.edit_distance_1",
    "سبيلتشيكير_سبيلتشيكير_سبيل_تشيكير_يديت_ديستانك_2": "spellchecker.spellchecker.SpellChecker.edit_distance_2",
    "سبيلتشيكير_سبيلتشيكير_سبيل_تشيكير_يكسبورت": "spellchecker.spellchecker.SpellChecker.export",
    "سبيلتشيكير_سبيلتشيكير_كلمة_فريكوينسي": "spellchecker.spellchecker.WordFrequency",
    "سبيلتشيكير_سبيلتشيكير_كلمة_فريكوينسي_أضف": "spellchecker.spellchecker.WordFrequency.add",
    "سبيلتشيكير_سبيلتشيكير_كلمة_فريكوينسي_احذف": "spellchecker.spellchecker.WordFrequency.remove",
    "سبيلتشيكير_سبيلتشيكير_كلمة_فريكوينسي_احذف_حسب_ثريشولد": "spellchecker.spellchecker.WordFrequency.remove_by_threshold",
    "سبيلتشيكير_سبيلتشيكير_كلمة_فريكوينسي_احذف_كلمات": "spellchecker.spellchecker.WordFrequency.remove_words",
    "سبيلتشيكير_سبيلتشيكير_كلمة_فريكوينسي_اسحب": "spellchecker.spellchecker.WordFrequency.pop",
    "سبيلتشيكير_سبيلتشيكير_كلمة_فريكوينسي_توكينيز": "spellchecker.spellchecker.WordFrequency.tokenize",
    "سبيلتشيكير_سبيلتشيكير_كلمة_فريكوينسي_حمّل_جسون": "spellchecker.spellchecker.WordFrequency.load_json",
    "سبيلتشيكير_سبيلتشيكير_كلمة_فريكوينسي_حمّل_ديكتيوناري": "spellchecker.spellchecker.WordFrequency.load_dictionary",
    "سبيلتشيكير_سبيلتشيكير_كلمة_فريكوينسي_حمّل_كلمات": "spellchecker.spellchecker.WordFrequency.load_words",
    "سبيلتشيكير_سبيلتشيكير_كلمة_فريكوينسي_حمّل_نص": "spellchecker.spellchecker.WordFrequency.load_text",
    "سبيلتشيكير_سبيلتشيكير_كلمة_فريكوينسي_حمّل_نص_ملف": "spellchecker.spellchecker.WordFrequency.load_text_file",
    "سبيلتشيكير_سبيلتشيكير_كلمة_فريكوينسي_عناصر": "spellchecker.spellchecker.WordFrequency.items",
    "سبيلتشيكير_سبيلتشيكير_كلمة_فريكوينسي_كلمات": "spellchecker.spellchecker.WordFrequency.words",
    "سبيلتشيكير_سبيلتشيكير_كلمة_فريكوينسي_مفاتيح": "spellchecker.spellchecker.WordFrequency.keys",
    "سبيلتشيكير_وتيلس_اكتب_ملف": "spellchecker.utils.write_file",
    "سبيلتشيكير_وتيلس_حمّل_ملف": "spellchecker.utils.load_file",
    "سبيلتشيكير_وتيلس_ديبريكاتيد": "spellchecker.utils.deprecated",
    "سبيلتشيكير_وتيلس_فيل_بعد": "spellchecker.utils.fail_after",
    "سبيلتشيكير_وتيلس_ينسور_ونيكود": "spellchecker.utils.ensure_unicode",
}

PYSPELLCHECKER_CONSTS = {
}

IMPORT_MODULES = ['spellchecker', 'spellchecker.spellchecker', 'spellchecker.utils']
IMPORT_CHECK = r"(?<![\w.])(?:spellchecker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSPELLCHECKER_HELP = [
    "# pyspellchecker - مكتبة spellchecker للغة APL",
]

_PYSPELLCHECKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyspellchecker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSPELLCHECKER_CONSTS:
        return PYSPELLCHECKER_CONSTS[word]
    if word in PYSPELLCHECKER_FUNCS:
        return PYSPELLCHECKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSPELLCHECKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSPELLCHECKER_TOKEN.sub(_pyspellchecker_replace, text)
