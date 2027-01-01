"""مولّد تلقائياً — مكتبة including_machine لـ APL.

مكتبة including_machine للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية including_machine، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INCLUDING_MACHINE_FUNCS = {
    "مكتبة_إعداد_إعداد": "including_machine.config.Config",
    "مكتبة_إعداد_إعداد_إلى_قاموس": "including_machine.config.Config.to_dict",
    "مكتبة_إعداد_إعداد_حدّث_فروم_قاموس": "including_machine.config.Config.update_from_dict",
    "مكتبة_بروفيديرس_باستا_ريسبوند": "including_machine.providers.basta.respond",
    "مكتبة_بروفيديرس_تينكير_ريسبوند": "including_machine.providers.tinker.respond",
    "مكتبة_بروفيديرس_ديبسيك_ريسبوند": "including_machine.providers.depsek.respond",
    "مكتبة_بروفيديرس_سترانجيلوف_ريسبوند": "including_machine.providers.strangelove.respond",
    "مكتبة_بروفيديرس_قروج_ريسبوند": "including_machine.providers.qrog.respond",
    "مكتبة_بروفيديرس_كاستور_بولوكس_ريسبوند": "including_machine.providers.castor_pollux.respond",
    "مكتبة_بروفيديرس_ميتي_جلب_ويثير": "including_machine.providers.metai.get_weather",
    "مكتبة_بروفيديرس_ميتي_ديكود_اوتبوت": "including_machine.providers.metai.decode_output",
    "مكتبة_بروفيديرس_ميتي_ريسبوند": "including_machine.providers.metai.respond",
    "مكتبة_بروفيديرس_ميتي_كويري": "including_machine.providers.metai.query",
    "مكتبة_بروفيديرس_وبيني_ريسبوند": "including_machine.providers.openai.respond",
    "مكتبة_بروفيديرس_يلوميناتي_ديكود_اوتبوت": "including_machine.providers.illuminati.decode_output",
    "مكتبة_بروفيديرس_يلوميناتي_ريسبوند": "including_machine.providers.illuminati.respond",
    "مكتبة_بروفيديرس_يليكترويد_ريسبوند": "including_machine.providers.electroid.respond",
    "مكتبة_جيثف_دونلود_جيثوب_ملف": "including_machine.githf.download_github_file",
    "مكتبة_جيثف_فيتش_ينستروكتيونس": "including_machine.githf.fetch_instructions",
    "مكتبة_كلي_خيارات_اند_ارجومينتس": "including_machine.cli.options_and_arguments",
    "مكتبة_كلي_شغّل": "including_machine.cli.run",
    "مكتبة_وتيليتيس_انوثير_بلاتو_نص_إلى_موج": "including_machine.utilities.another_plato_text_to_muj",
    "مكتبة_وتيليتيس_بلاتو_نص_إلى_كمج": "including_machine.utilities.plato_text_to_cmj",
    "مكتبة_وتيليتيس_بلاتو_نص_إلى_مبوج": "including_machine.utilities.plato_text_to_mpuj",
    "مكتبة_وتيليتيس_بلاتو_نص_إلى_موج": "including_machine.utilities.plato_text_to_muj",
    "مكتبة_وتيليتيس_جديد_بلاتو_نص": "including_machine.utilities.new_plato_text",
    "مكتبة_وتيليتيس_كمج_إلى_بلاتو_نص": "including_machine.utilities.cmj_to_plato_text",
    "مكتبة_وتيليتيس_لم_ساوب_إلى_نص": "including_machine.utilities.llm_soup_to_text",
    "مكتبة_وتيليتيس_ميساجيس_إلى_مبج": "including_machine.utilities.messages_to_mpj",
}

INCLUDING_MACHINE_CONSTS = {
}

IMPORT_MODULES = ['including_machine', 'including_machine.cli', 'including_machine.config', 'including_machine.githf', 'including_machine.machine', 'including_machine.providers.basta', 'including_machine.providers.castor_pollux', 'including_machine.providers.depsek', 'including_machine.providers.electroid', 'including_machine.providers.illuminati', 'including_machine.providers.metai', 'including_machine.providers.openai', 'including_machine.providers.qrog', 'including_machine.providers.strangelove', 'including_machine.providers.tinker', 'including_machine.utilities']
IMPORT_CHECK = r"(?<![\w.])(?:including_machine)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INCLUDING_MACHINE_HELP = [
    "# including_machine - مكتبة including_machine للغة APL",
]

_INCLUDING_MACHINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _including_machine_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INCLUDING_MACHINE_CONSTS:
        return INCLUDING_MACHINE_CONSTS[word]
    if word in INCLUDING_MACHINE_FUNCS:
        return INCLUDING_MACHINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INCLUDING_MACHINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INCLUDING_MACHINE_TOKEN.sub(_including_machine_replace, text)
