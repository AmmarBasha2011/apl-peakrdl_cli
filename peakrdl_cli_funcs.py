"""مولّد تلقائياً — مكتبة peakrdl_cli لـ APL.

مكتبة peakrdl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية peakrdl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PEAKRDL_CLI_FUNCS = {
    "بيكردل_إعداد_ستشيما_أي_نوع": "peakrdl.config.schema.AnyType",
    "بيكردل_إعداد_ستشيما_أي_نوع_يكستراكت": "peakrdl.config.schema.AnyType.extract",
    "بيكردل_إعداد_ستشيما_اري": "peakrdl.config.schema.Array",
    "بيكردل_إعداد_ستشيما_اري_يكستراكت": "peakrdl.config.schema.Array.extract",
    "بيكردل_إعداد_ستشيما_بولين": "peakrdl.config.schema.Boolean",
    "بيكردل_إعداد_ستشيما_بيثون_وبجيكت_يمبورت": "peakrdl.config.schema.PythonObjectImport",
    "بيكردل_إعداد_ستشيما_بيثون_وبجيكت_يمبورت_يكستراكت": "peakrdl.config.schema.PythonObjectImport.extract",
    "بيكردل_إعداد_ستشيما_تاريخ": "peakrdl.config.schema.Date",
    "بيكردل_إعداد_ستشيما_تاريخ_ووقت": "peakrdl.config.schema.DateTime",
    "بيكردل_إعداد_ستشيما_تشويك": "peakrdl.config.schema.Choice",
    "بيكردل_إعداد_ستشيما_تشويك_يكستراكت": "peakrdl.config.schema.Choice.extract",
    "بيكردل_إعداد_ستشيما_ثابت_مابينج": "peakrdl.config.schema.FixedMapping",
    "بيكردل_إعداد_ستشيما_ثابت_مابينج_يكستراكت": "peakrdl.config.schema.FixedMapping.extract",
    "بيكردل_إعداد_ستشيما_ديريكتوري_مسار": "peakrdl.config.schema.DirectoryPath",
    "بيكردل_إعداد_ستشيما_ديريكتوري_مسار_يكستراكت": "peakrdl.config.schema.DirectoryPath.extract",
    "بيكردل_إعداد_ستشيما_ستشيما": "peakrdl.config.schema.Schema",
    "بيكردل_إعداد_ستشيما_ستشيما_استثناء": "peakrdl.config.schema.SchemaException",
    "بيكردل_إعداد_ستشيما_ستشيما_يكستراكت": "peakrdl.config.schema.Schema.extract",
    "بيكردل_إعداد_ستشيما_عشري": "peakrdl.config.schema.Float",
    "بيكردل_إعداد_ستشيما_مسار": "peakrdl.config.schema.Path",
    "بيكردل_إعداد_ستشيما_مسار_يكستراكت": "peakrdl.config.schema.Path.extract",
    "بيكردل_إعداد_ستشيما_ملف_مسار": "peakrdl.config.schema.FilePath",
    "بيكردل_إعداد_ستشيما_ملف_مسار_يكستراكت": "peakrdl.config.schema.FilePath.extract",
    "بيكردل_إعداد_ستشيما_نص": "peakrdl.config.schema.String",
    "بيكردل_إعداد_ستشيما_نورماليز": "peakrdl.config.schema.normalize",
    "بيكردل_إعداد_ستشيما_وسير_مابينج": "peakrdl.config.schema.UserMapping",
    "بيكردل_إعداد_ستشيما_وسير_مابينج_يكستراكت": "peakrdl.config.schema.UserMapping.extract",
    "بيكردل_إعداد_ستشيما_وقت": "peakrdl.config.schema.Time",
    "بيكردل_إعداد_ستشيما_ينتيجير": "peakrdl.config.schema.Integer",
    "بيكردل_إعداد_لودير_اب_إعداد": "peakrdl.config.loader.AppConfig",
    "بيكردل_إعداد_لودير_اب_إعداد_جلب_ناميسباك": "peakrdl.config.loader.AppConfig.get_namespace",
    "بيكردل_إعداد_لودير_حمّل_كفج": "peakrdl.config.loader.load_cfg",
    "بيكردل_ارجفيل_بارس_ارجفيل": "peakrdl.argfile.parse_argfile",
    "بيكردل_ارجفيل_يكسباند_ارجفيل": "peakrdl.argfile.expand_argfile",
    "بيكردل_ارجفيل_يكسباند_توكينس": "peakrdl.argfile.expand_tokens",
    "بيكردل_بروسيس_ينبوت_أضف_ردل_كومبيل_ارجومينتس": "peakrdl.process_input.add_rdl_compile_arguments",
    "بيكردل_بروسيس_ينبوت_أضف_يلابورات_ارجومينتس": "peakrdl.process_input.add_elaborate_arguments",
    "بيكردل_بروسيس_ينبوت_أضف_يمبورتير_ارجومينتس": "peakrdl.process_input.add_importer_arguments",
    "بيكردل_بروسيس_ينبوت_بارس_باراميتيرس": "peakrdl.process_input.parse_parameters",
    "بيكردل_بروسيس_ينبوت_بارس_ديفينيس": "peakrdl.process_input.parse_defines",
    "بيكردل_بروسيس_ينبوت_بروسيس_ينبوت": "peakrdl.process_input.process_input",
    "بيكردل_بروسيس_ينبوت_حمّل_ملف": "peakrdl.process_input.load_file",
    "بيكردل_بلوجينس_يكسبورتير_جلب_يكسبورتير_بلوجينس": "peakrdl.plugins.exporter.get_exporter_plugins",
    "بيكردل_بلوجينس_يكسبورتير_يكسبورتير_سوبكوماند_بلوجين": "peakrdl.plugins.exporter.ExporterSubcommandPlugin",
    "بيكردل_بلوجينس_يمبورتير_جلب_يمبورتير_بلوجينس": "peakrdl.plugins.importer.get_importer_plugins",
    "بيكردل_بلوجينس_يمبورتير_يمبورتير_بلوجين": "peakrdl.plugins.importer.ImporterPlugin",
    "بيكردل_بلوجينس_ينتري_بوينتس_جلب_اسم_فروم_ديست": "peakrdl.plugins.entry_points.get_name_from_dist",
    "بيكردل_بلوجينس_ينتري_بوينتس_جلب_ينتري_بوينتس": "peakrdl.plugins.entry_points.get_entry_points",
    "بيكردل_سوبكوماند_سوبكوماند": "peakrdl.subcommand.Subcommand",
    "بيكردل_سوبكوماند_سوبكوماند_أضف_ارجومينتس": "peakrdl.subcommand.Subcommand.add_arguments",
    "بيكردل_سوبكوماند_سوبكوماند_مين": "peakrdl.subcommand.Subcommand.main",
    "بيكردل_سوبكوماند_يكسبورتير_سوبكوماند": "peakrdl.subcommand.ExporterSubcommand",
    "بيكردل_سوبكوماند_يكسبورتير_سوبكوماند_أضف_ارجومينتس": "peakrdl.subcommand.ExporterSubcommand.add_arguments",
    "بيكردل_سوبكوماند_يكسبورتير_سوبكوماند_أضف_يكسبورتير_ارجومينتس": "peakrdl.subcommand.ExporterSubcommand.add_exporter_arguments",
    "بيكردل_سوبكوماند_يكسبورتير_سوبكوماند_دو_يكسبورت": "peakrdl.subcommand.ExporterSubcommand.do_export",
    "بيكردل_سوبكوماند_يكسبورتير_سوبكوماند_مين": "peakrdl.subcommand.ExporterSubcommand.main",
    "بيكردل_كمد_بريبروسيس_بريبروسيس": "peakrdl.cmd.preprocess.Preprocess",
    "بيكردل_كمد_بريبروسيس_بريبروسيس_أضف_ارجومينتس": "peakrdl.cmd.preprocess.Preprocess.add_arguments",
    "بيكردل_كمد_بريبروسيس_بريبروسيس_مين": "peakrdl.cmd.preprocess.Preprocess.main",
    "بيكردل_كمد_فرّغ_فرّغ": "peakrdl.cmd.dump.Dump",
    "بيكردل_كمد_فرّغ_فرّغ_أضف_يكسبورتير_ارجومينتس": "peakrdl.cmd.dump.Dump.add_exporter_arguments",
    "بيكردل_كمد_فرّغ_فرّغ_دو_يكسبورت": "peakrdl.cmd.dump.Dump.do_export",
    "بيكردل_كمد_فرّغ_فرّغ_ليستينير": "peakrdl.cmd.dump.DumpListener",
    "بيكردل_كمد_فرّغ_فرّغ_ليستينير_ينتير_ريج": "peakrdl.cmd.dump.DumpListener.enter_Reg",
    "بيكردل_كمد_فرّغ_فرّغ_ليستينير_ينتير_فيلد": "peakrdl.cmd.dump.DumpListener.enter_Field",
    "بيكردل_كمد_قائمة_جلوبالس_قائمة_جلوبالس": "peakrdl.cmd.list_globals.ListGlobals",
    "بيكردل_كمد_قائمة_جلوبالس_قائمة_جلوبالس_أضف_ارجومينتس": "peakrdl.cmd.list_globals.ListGlobals.add_arguments",
    "بيكردل_كمد_قائمة_جلوبالس_قائمة_جلوبالس_مين": "peakrdl.cmd.list_globals.ListGlobals.main",
    "بيكردل_مين_جلب_بيكردل_كفج_ارج": "peakrdl.main.get_peakrdl_cfg_arg",
    "بيكردل_مين_ريبورت_بلوجينس_يمبل": "peakrdl.main.ReportPluginsImpl",
    "بيكردل_مين_سوبكوماند_هيلب_فورماتير": "peakrdl.main.SubcommandHelpFormatter",
    "بيكردل_مين_مين": "peakrdl.main.main",
    "بيكردل_يمبورتير_يمبورتير": "peakrdl.importer.Importer",
    "بيكردل_يمبورتير_يمبورتير_أضف_يمبورتير_ارجومينتس": "peakrdl.importer.Importer.add_importer_arguments",
    "بيكردل_يمبورتير_يمبورتير_دو_يمبورت": "peakrdl.importer.Importer.do_import",
    "بيكردل_يمبورتير_يمبورتير_هل_كومباتيبل": "peakrdl.importer.Importer.is_compatible",
}

PEAKRDL_CLI_CONSTS = {
    "بيكردل_بروسيس_ينبوت_TYPE_تشيكينج": "peakrdl.process_input.TYPE_CHECKING",
    "بيكردل_بلوجينس_يكسبورتير_TYPE_تشيكينج": "peakrdl.plugins.exporter.TYPE_CHECKING",
    "بيكردل_بلوجينس_يمبورتير_TYPE_تشيكينج": "peakrdl.plugins.importer.TYPE_CHECKING",
    "بيكردل_بلوجينس_ينتري_بوينتس_TYPE_تشيكينج": "peakrdl.plugins.entry_points.TYPE_CHECKING",
    "بيكردل_سوبكوماند_TYPE_تشيكينج": "peakrdl.subcommand.TYPE_CHECKING",
    "بيكردل_كمد_بريبروسيس_TYPE_تشيكينج": "peakrdl.cmd.preprocess.TYPE_CHECKING",
    "بيكردل_كمد_فرّغ_TYPE_تشيكينج": "peakrdl.cmd.dump.TYPE_CHECKING",
    "بيكردل_كمد_قائمة_جلوبالس_TYPE_تشيكينج": "peakrdl.cmd.list_globals.TYPE_CHECKING",
    "بيكردل_مين_ديسكريبتيون": "peakrdl.main.DESCRIPTION",
    "بيكردل_يمبورتير_TYPE_تشيكينج": "peakrdl.importer.TYPE_CHECKING",
}

IMPORT_MODULES = ['peakrdl', 'peakrdl.argfile', 'peakrdl.cmd.dump', 'peakrdl.cmd.list_globals', 'peakrdl.cmd.preprocess', 'peakrdl.config.loader', 'peakrdl.config.schema', 'peakrdl.importer', 'peakrdl.main', 'peakrdl.plugins.entry_points', 'peakrdl.plugins.exporter', 'peakrdl.plugins.importer', 'peakrdl.process_input', 'peakrdl.subcommand']
IMPORT_CHECK = r"(?<![\w.])(?:peakrdl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PEAKRDL_CLI_HELP = [
    "# peakrdl_cli - مكتبة peakrdl للغة APL",
]

_PEAKRDL_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _peakrdl_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PEAKRDL_CLI_CONSTS:
        return PEAKRDL_CLI_CONSTS[word]
    if word in PEAKRDL_CLI_FUNCS:
        return PEAKRDL_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PEAKRDL_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PEAKRDL_CLI_TOKEN.sub(_peakrdl_cli_replace, text)
