"""مولّد تلقائياً — مكتبة hive_builder لـ APL.

مكتبة hive_builder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hive_builder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HIVE_BUILDER_FUNCS = {
    "مكتبة_هيف_انسبيل_كوماند_أساس": "hive_builder.hive.ansbileCommandBase",
    "مكتبة_هيف_انسبيل_كوماند_أساس_بويلد_كونتيكست": "hive_builder.hive.ansbileCommandBase.build_context",
    "مكتبة_هيف_انسبيل_كوماند_أساس_جلب_بليبوك_مسار": "hive_builder.hive.ansbileCommandBase.get_playbook_path",
    "مكتبة_هيف_انسبيل_كوماند_أساس_سيتوب_بارسير": "hive_builder.hive.ansbileCommandBase.setup_parser",
    "مكتبة_هيف_انسبيل_كوماند_أساس_كوليكت_انسيبل_فارس": "hive_builder.hive.ansbileCommandBase.collect_ansible_vars",
    "مكتبة_هيف_انسبيل_كوماند_أساس_كوليكت_انسيبل_كفج_فارس": "hive_builder.hive.ansbileCommandBase.collect_ansible_cfg_vars",
    "مكتبة_هيف_انسبيل_كوماند_أساس_كوليكت_ينفيرونمينت_فارس": "hive_builder.hive.ansbileCommandBase.collect_environment_vars",
    "مكتبة_هيف_بويلد_فولوميس": "hive_builder.hive.buildVolumes",
    "مكتبة_هيف_بويلد_فولوميس_جلب_حد_تارجيتس": "hive_builder.hive.buildVolumes.get_limit_targets",
    "مكتبة_هيف_بويلد_نيتوركس": "hive_builder.hive.buildNetworks",
    "مكتبة_هيف_بويلد_يماجيس": "hive_builder.hive.buildImages",
    "مكتبة_هيف_بويلد_يماجيس_جلب_حد_تارجيتس": "hive_builder.hive.buildImages.get_limit_targets",
    "مكتبة_هيف_بويلد_ينفرا": "hive_builder.hive.buildInfra",
    "مكتبة_هيف_جلب_بارسير": "hive_builder.hive.get_parser",
    "مكتبة_هيف_جلب_بيثون_مسار": "hive_builder.hive.get_python_path",
    "مكتبة_هيف_جلب_ينستالدير": "hive_builder.hive.getInstalldir",
    "مكتبة_هيف_جلب_ينستالدير_دو": "hive_builder.hive.getInstalldir.do",
    "مكتبة_هيف_خطأ": "hive_builder.hive.Error",
    "مكتبة_هيف_ديبلوي_سيرفيسيس": "hive_builder.hive.deployServices",
    "مكتبة_هيف_ديريكتوري_كاست": "hive_builder.hive.directory_cast",
    "مكتبة_هيف_ريداكت_اوس_كريدينتيالس": "hive_builder.hive.redact_aws_credentials",
    "مكتبة_هيف_سيتوب_باش_كومبليتيون": "hive_builder.hive.setupBashCompletion",
    "مكتبة_هيف_سيتوب_باش_كومبليتيون_دو": "hive_builder.hive.setupBashCompletion.do",
    "مكتبة_هيف_سيتوب_هوستس": "hive_builder.hive.setupHosts",
    "مكتبة_هيف_سيتوب_هوستس_جلب_حد_تارجيتس": "hive_builder.hive.setupHosts.get_limit_targets",
    "مكتبة_هيف_شغّل_اند_تشيك_انسيبل_بليبوك": "hive_builder.hive.run_and_check_ansible_playbook",
    "مكتبة_هيف_صحيح_كاست": "hive_builder.hive.int_cast",
    "مكتبة_هيف_ضبط_بيرسيستينت": "hive_builder.hive.setPersistent",
    "مكتبة_هيف_ضبط_بيرسيستينت_دو": "hive_builder.hive.setPersistent.do",
    "مكتبة_هيف_ضبط_بيرسيستينت_سيتوب_بارسير": "hive_builder.hive.setPersistent.setup_parser",
    "مكتبة_هيف_فاس_أساس": "hive_builder.hive.phaseBase",
    "مكتبة_هيف_فاس_أساس_جلب_حد_تارجيتس": "hive_builder.hive.phaseBase.get_limit_targets",
    "مكتبة_هيف_فاس_أساس_دو": "hive_builder.hive.phaseBase.do",
    "مكتبة_هيف_فاس_أساس_دو_واحد": "hive_builder.hive.phaseBase.do_one",
    "مكتبة_هيف_فاس_ويث_دوكير_سوكيت": "hive_builder.hive.phaseWithDockerSocket",
    "مكتبة_هيف_فاس_ويث_دوكير_سوكيت_دو_واحد": "hive_builder.hive.phaseWithDockerSocket.do_one",
    "مكتبة_هيف_قائمة_سيرفيسيس": "hive_builder.hive.listServices",
    "مكتبة_هيف_قائمة_سيرفيسيس_دو": "hive_builder.hive.listServices.do",
    "مكتبة_هيف_قائمة_فولوميس": "hive_builder.hive.listVolumes",
    "مكتبة_هيف_قائمة_فولوميس_دو": "hive_builder.hive.listVolumes.do",
    "مكتبة_هيف_قائمة_هوستس": "hive_builder.hive.listHosts",
    "مكتبة_هيف_قائمة_هوستس_دو": "hive_builder.hive.listHosts.do",
    "مكتبة_هيف_قاموس_كاست": "hive_builder.hive.dict_cast",
    "مكتبة_هيف_كل_فاس": "hive_builder.hive.allPhase",
    "مكتبة_هيف_كل_فاس_دو": "hive_builder.hive.allPhase.do",
    "مكتبة_هيف_كوماند_هاندلير_أساس": "hive_builder.hive.commandHandlerBase",
    "مكتبة_هيف_كوماند_هاندلير_أساس_سيتوب_بارسير": "hive_builder.hive.commandHandlerBase.setup_parser",
    "مكتبة_هيف_منطقي_كاست": "hive_builder.hive.bool_cast",
    "مكتبة_هيف_مين": "hive_builder.hive.main",
    "مكتبة_هيف_هيف_كونتيكست": "hive_builder.hive.hiveContext",
    "مكتبة_هيف_هيف_كونتيكست_أضف_ارجومينت": "hive_builder.hive.hiveContext.add_argument",
    "مكتبة_هيف_هيف_كونتيكست_جلب_بارسير": "hive_builder.hive.hiveContext.get_parser",
    "مكتبة_هيف_هيف_كونتيكست_جلب_كاست": "hive_builder.hive.hiveContext.get_cast",
    "مكتبة_هيف_هيف_كونتيكست_حمّل_بيرسيستينتس": "hive_builder.hive.hiveContext.load_persistents",
    "مكتبة_هيف_هيف_كونتيكست_حمّل_ديفاولتس": "hive_builder.hive.hiveContext.load_defaults",
    "مكتبة_هيف_هيف_كونتيكست_حمّل_فاريابليس_ميتينف": "hive_builder.hive.hiveContext.load_variables_metainf",
    "مكتبة_هيف_هيف_كونتيكست_حمّل_كوماند_سطر_خيارات": "hive_builder.hive.hiveContext.load_command_line_options",
    "مكتبة_هيف_هيف_كونتيكست_دو_سوبكوماند": "hive_builder.hive.hiveContext.do_subcommand",
    "مكتبة_هيف_هيف_كونتيكست_ريسيت_لوجير": "hive_builder.hive.hiveContext.reset_logger",
    "مكتبة_هيف_هيف_كونتيكست_ساف_بيرسيستينت": "hive_builder.hive.hiveContext.save_persistent",
    "مكتبة_هيف_هيف_كونتيكست_سيتوب": "hive_builder.hive.hiveContext.setup",
    "مكتبة_هيف_هيف_كونتيكست_ضبط_بيرسيستينت": "hive_builder.hive.hiveContext.set_persistent",
    "مكتبة_هيف_هيف_كونتيكست_ينيت_لوجير": "hive_builder.hive.hiveContext.init_logger",
    "مكتبة_هيف_هيف_كونتيكست_ينيتياليز": "hive_builder.hive.hiveContext.initialize",
    "مكتبة_هيف_يكسيك_سش": "hive_builder.hive.execSsh",
    "مكتبة_هيف_يكسيك_سش_دو": "hive_builder.hive.execSsh.do",
    "مكتبة_هيف_ينستال_كوليكتيون": "hive_builder.hive.installCollection",
    "مكتبة_هيف_ينستال_كوليكتيون_دو": "hive_builder.hive.installCollection.do",
    "مكتبة_هيف_ينفينتوري_قائمة": "hive_builder.hive.inventoryList",
    "مكتبة_هيف_ينفينتوري_قائمة_دو": "hive_builder.hive.inventoryList.do",
    "مكتبة_هيف_ينوم_كاست": "hive_builder.hive.enum_cast",
    "مكتبة_هيف_ينيتياليز_سيرفيسيس": "hive_builder.hive.initializeServices",
    "مكتبة_هيف_ينيتياليز_سيرفيسيس_جلب_بليبوك_مسار": "hive_builder.hive.initializeServices.get_playbook_path",
    "مكتبة_هيف_ينيتياليز_سيرفيسيس_جلب_حد_تارجيتس": "hive_builder.hive.initializeServices.get_limit_targets",
    "مكتبة_هيف_ينيتياليز_ينفيرونمينت": "hive_builder.hive.initializeEnvironment",
    "مكتبة_هيف_ينيتياليز_ينفيرونمينت_دو": "hive_builder.hive.initializeEnvironment.do",
}

HIVE_BUILDER_CONSTS = {
    "مكتبة_هيف_DEBUG": "hive_builder.hive.DEBUG",
    "مكتبة_هيف_INFO": "hive_builder.hive.INFO",
}

IMPORT_MODULES = ['hive_builder', 'hive_builder.hive']
IMPORT_CHECK = r"(?<![\w.])(?:hive_builder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HIVE_BUILDER_HELP = [
    "# hive_builder - مكتبة hive_builder للغة APL",
]

_HIVE_BUILDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hive_builder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HIVE_BUILDER_CONSTS:
        return HIVE_BUILDER_CONSTS[word]
    if word in HIVE_BUILDER_FUNCS:
        return HIVE_BUILDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HIVE_BUILDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HIVE_BUILDER_TOKEN.sub(_hive_builder_replace, text)
