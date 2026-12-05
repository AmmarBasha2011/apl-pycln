"""مولّد تلقائياً — مكتبة pycln لـ APL.

مكتبة pycln للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pycln، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCLN_FUNCS = {
    "بيكلن_فيرسيون_رد_نداء": "pycln.version_callback",
    "بيكلن_وتيلس_إعداد_إعداد": "pycln.utils.config.Config",
    "بيكلن_وتيلس_إعداد_بارس_إعداد_ملف": "pycln.utils.config.ParseConfigFile",
    "بيكلن_وتيلس_إعداد_بارس_إعداد_ملف_بارس": "pycln.utils.config.ParseConfigFile.parse",
    "بيكلن_وتيلس_باثو_جلب_لوكال_يمبورت_بث_مسار": "pycln.utils.pathu.get_local_import_pth_path",
    "بيكلن_وتيلس_باثو_جلب_لوكال_يمبورت_فروم_بث_مسار": "pycln.utils.pathu.get_local_import_from_pth_path",
    "بيكلن_وتيلس_باثو_جلب_مودول_مسار": "pycln.utils.pathu.get_module_path",
    "بيكلن_وتيلس_باثو_يلد_ساورسيس": "pycln.utils.pathu.yield_sources",
    "بيكلن_وتيلس_ترانسفورم_ريبويلد_يمبورت": "pycln.utils.transform.rebuild_import",
    "بيكلن_وتيلس_ترانسفورم_يمبورت_ترانسفورمير": "pycln.utils.transform.ImportTransformer",
    "بيكلن_وتيلس_ترانسفورم_يمبورت_ترانسفورمير_ريفاكتور_يمبورت": "pycln.utils.transform.ImportTransformer.refactor_import",
    "بيكلن_وتيلس_ترانسفورم_يمبورت_ترانسفورمير_ريفاكتور_يمبورت_ستار": "pycln.utils.transform.ImportTransformer.refactor_import_star",
    "بيكلن_وتيلس_ترانسفورم_يمبورت_ترانسفورمير_ليف_يمبورت": "pycln.utils.transform.ImportTransformer.leave_Import",
    "بيكلن_وتيلس_ترانسفورم_يمبورت_ترانسفورمير_ليف_يمبورت_فروم": "pycln.utils.transform.ImportTransformer.leave_ImportFrom",
    "بيكلن_وتيلس_ريبورت_ريبورت": "pycln.utils.report.Report",
    "بيكلن_وتيلس_ريبورت_ريبورت_اوتبوت_ستدين_إلى_ستداوت": "pycln.utils.report.Report.output_stdin_to_stdout",
    "بيكلن_وتيلس_ريبورت_ريبورت_تشانجيد_ملف": "pycln.utils.report.Report.changed_file",
    "بيكلن_وتيلس_ريبورت_ريبورت_جلب_لوكاتيون": "pycln.utils.report.Report.get_location",
    "بيكلن_وتيلس_ريبورت_ريبورت_ريبويلد_ريبورت_يمبورت": "pycln.utils.report.Report.rebuild_report_import",
    "بيكلن_وتيلس_ريبورت_ريبورت_ريموفيد_يمبورت": "pycln.utils.report.Report.removed_import",
    "بيكلن_وتيلس_ريبورت_ريبورت_سيتشو": "pycln.utils.report.Report.secho",
    "بيكلن_وتيلس_ريبورت_ريبورت_فيلور": "pycln.utils.report.Report.failure",
    "بيكلن_وتيلس_ريبورت_ريبورت_كولوريد_ونيفيد_ديف": "pycln.utils.report.Report.colored_unified_diff",
    "بيكلن_وتيلس_ريبورت_ريبورت_ونتشانجيد_ملف": "pycln.utils.report.Report.unchanged_file",
    "بيكلن_وتيلس_ريبورت_ريبورت_يجنوريد_مسار": "pycln.utils.report.Report.ignored_path",
    "بيكلن_وتيلس_ريبورت_ريبورت_يجنوريد_يمبورت": "pycln.utils.report.Report.ignored_import",
    "بيكلن_وتيلس_ريبورت_ريبورت_يكسبانديد_ستار": "pycln.utils.report.Report.expanded_star",
    "بيكلن_وتيلس_ريبورت_ريبورت_ينيت_ويثاوت_كل_وارنينج": "pycln.utils.report.Report.init_without_all_warning",
    "بيكلن_وتيلس_ريجيكسو_جلب_جيتيجنور": "pycln.utils.regexu.get_gitignore",
    "بيكلن_وتيلس_ريجيكسو_ساف_كومبيل": "pycln.utils.regexu.safe_compile",
    "بيكلن_وتيلس_ريجيكسو_سترباث": "pycln.utils.regexu.strpath",
    "بيكلن_وتيلس_ريجيكسو_سكيب_ملف": "pycln.utils.regexu.skip_file",
    "بيكلن_وتيلس_ريجيكسو_سكيب_يمبورت": "pycln.utils.regexu.skip_import",
    "بيكلن_وتيلس_ريجيكسو_هل_ستوب_ملف": "pycln.utils.regexu.is_stub_file",
    "بيكلن_وتيلس_ريجيكسو_هل_يكسكلوديد": "pycln.utils.regexu.is_excluded",
    "بيكلن_وتيلس_ريجيكسو_هل_ينكلوديد": "pycln.utils.regexu.is_included",
    "بيكلن_وتيلس_ريجيكسو_هل_ينيت_ملف": "pycln.utils.regexu.is_init_file",
    "بيكلن_وتيلس_ريفاكتور_بي_مسار": "pycln.utils.refactor.PyPath",
    "بيكلن_وتيلس_ريفاكتور_ريفاكتور": "pycln.utils.refactor.Refactor",
    "بيكلن_وتيلس_ريفاكتور_ريفاكتور_احذف_وسيليس_باسيس": "pycln.utils.refactor.Refactor.remove_useless_passes",
    "بيكلن_وتيلس_ريفاكتور_ريفاكتور_سيسيون": "pycln.utils.refactor.Refactor.session",
    "بيكلن_وتيلس_ريفاكتور_كسول_ليب_CST_لودير": "pycln.utils.refactor.LazyLibCSTLoader",
    "بيكلن_وتيلس_سكان_بارس_است": "pycln.utils.scan.parse_ast",
    "بيكلن_وتيلس_سكان_ريكورسيف": "pycln.utils.scan.recursive",
    "بيكلن_وتيلس_سكان_ساورك_إحصاءات": "pycln.utils.scan.SourceStats",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير": "pycln.utils.scan.SourceAnalyzer",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_جلب_إحصاءات": "pycln.utils.scan.SourceAnalyzer.get_stats",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_اتريبوت": "pycln.utils.scan.SourceAnalyzer.visit_Attribute",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_ارج": "pycln.utils.scan.SourceAnalyzer.visit_arg",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_استدعاء": "pycln.utils.scan.SourceAnalyzer.visit_Call",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_اسم": "pycln.utils.scan.SourceAnalyzer.visit_Name",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_اسيجن": "pycln.utils.scan.SourceAnalyzer.visit_Assign",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_اسينك_فونكتيون_ديف": "pycln.utils.scan.SourceAnalyzer.visit_AsyncFunctionDef",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_ان_اسيجن": "pycln.utils.scan.SourceAnalyzer.visit_AnnAssign",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_اوج_اسيجن": "pycln.utils.scan.SourceAnalyzer.visit_AugAssign",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_سوبسكريبت": "pycln.utils.scan.SourceAnalyzer.visit_Subscript",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_طابق_اس": "pycln.utils.scan.SourceAnalyzer.visit_MatchAs",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_فونكتيون_ديف": "pycln.utils.scan.SourceAnalyzer.visit_FunctionDef",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_كلاس_ديف": "pycln.utils.scan.SourceAnalyzer.visit_ClassDef",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_يكسبر": "pycln.utils.scan.SourceAnalyzer.visit_Expr",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_يمبورت": "pycln.utils.scan.SourceAnalyzer.visit_Import",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_يمبورت_فروم": "pycln.utils.scan.SourceAnalyzer.visit_ImportFrom",
    "بيكلن_وتيلس_سكان_ساورك_اناليزير_يملك_كل": "pycln.utils.scan.SourceAnalyzer.has_all",
    "بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير": "pycln.utils.scan.SideEffectsAnalyzer",
    "بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير_جينيريك_فيسيت": "pycln.utils.scan.SideEffectsAnalyzer.generic_visit",
    "بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير_فيسيت_استدعاء": "pycln.utils.scan.SideEffectsAnalyzer.visit_Call",
    "بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير_فيسيت_اسينك_فونكتيون_ديف": "pycln.utils.scan.SideEffectsAnalyzer.visit_AsyncFunctionDef",
    "بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير_فيسيت_فونكتيون_ديف": "pycln.utils.scan.SideEffectsAnalyzer.visit_FunctionDef",
    "بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير_فيسيت_كلاس_ديف": "pycln.utils.scan.SideEffectsAnalyzer.visit_ClassDef",
    "بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير_فيسيت_يمبورت": "pycln.utils.scan.SideEffectsAnalyzer.visit_Import",
    "بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير_فيسيت_يمبورت_فروم": "pycln.utils.scan.SideEffectsAnalyzer.visit_ImportFrom",
    "بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير_يملك_سيد_يفيكتس": "pycln.utils.scan.SideEffectsAnalyzer.has_side_effects",
    "بيكلن_وتيلس_سكان_يكسباند_يمبورت_ستار": "pycln.utils.scan.expand_import_star",
    "بيكلن_وتيلس_سكان_يمبورت_إحصاءات": "pycln.utils.scan.ImportStats",
    "بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير": "pycln.utils.scan.ImportablesAnalyzer",
    "بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_جلب_إحصاءات": "pycln.utils.scan.ImportablesAnalyzer.get_stats",
    "بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_جينيريك_فيسيت": "pycln.utils.scan.ImportablesAnalyzer.generic_visit",
    "بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_اسم": "pycln.utils.scan.ImportablesAnalyzer.visit_Name",
    "بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_اسيجن": "pycln.utils.scan.ImportablesAnalyzer.visit_Assign",
    "بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_اسينك_فونكتيون_ديف": "pycln.utils.scan.ImportablesAnalyzer.visit_AsyncFunctionDef",
    "بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_اوج_اسيجن": "pycln.utils.scan.ImportablesAnalyzer.visit_AugAssign",
    "بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_فونكتيون_ديف": "pycln.utils.scan.ImportablesAnalyzer.visit_FunctionDef",
    "بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_كلاس_ديف": "pycln.utils.scan.ImportablesAnalyzer.visit_ClassDef",
    "بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_يكسبر": "pycln.utils.scan.ImportablesAnalyzer.visit_Expr",
    "بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_يمبورت": "pycln.utils.scan.ImportablesAnalyzer.visit_Import",
    "بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_يمبورت_فروم": "pycln.utils.scan.ImportablesAnalyzer.visit_ImportFrom",
    "بيكلن_وتيلس_سكان_يملك_سيد_يفيكتس": "pycln.utils.scan.HasSideEffects",
    "بيكلن_وتيلس_ياو_اقرأ_ستدين": "pycln.utils.iou.read_stdin",
    "بيكلن_وتيلس_ياو_ساف_اقرأ": "pycln.utils.iou.safe_read",
    "بيكلن_وتيلس_ياو_ساف_اكتب": "pycln.utils.iou.safe_write",
}

PYCLN_CONSTS = {
    "بيكلن_ISWIN": "pycln.ISWIN",
    "بيكلن_UTF8": "pycln.UTF8",
    "بيكلن_وتيلس_باثو_DIST_باكاجيس": "pycln.utils.pathu.DIST_PACKAGES",
    "بيكلن_وتيلس_باثو_ISWIN": "pycln.utils.pathu.ISWIN",
    "بيكلن_وتيلس_باثو_LIB_دينلود": "pycln.utils.pathu.LIB_DYNLOAD",
    "بيكلن_وتيلس_باثو_PTH_يكستينسيون": "pycln.utils.pathu.PTH_EXTENSION",
    "بيكلن_وتيلس_باثو_PY_يكستينسيون": "pycln.utils.pathu.PY_EXTENSION",
    "بيكلن_وتيلس_باثو_SITE_باكاجيس": "pycln.utils.pathu.SITE_PACKAGES",
    "بيكلن_وتيلس_باثو_استثناء": "pycln.utils.pathu.EXCLUDE",
    "بيكلن_وتيلس_باثو_تضمين": "pycln.utils.pathu.INCLUDE",
    "بيكلن_وتيلس_باثو_جيتيجنور": "pycln.utils.pathu.GITIGNORE",
    "بيكلن_وتيلس_ترانسفورم_سباسي4": "pycln.utils.transform.SPACE4",
    "بيكلن_وتيلس_ريجيكسو_EMPTY_REGEX": "pycln.utils.regexu.EMPTY_REGEX",
    "بيكلن_وتيلس_ريجيكسو_INIT_FILE_REGEX": "pycln.utils.regexu.INIT_FILE_REGEX",
    "بيكلن_وتيلس_ريجيكسو_ISWIN": "pycln.utils.regexu.ISWIN",
    "بيكلن_وتيلس_ريجيكسو_SKIP_FILE_REGEX": "pycln.utils.regexu.SKIP_FILE_REGEX",
    "بيكلن_وتيلس_ريجيكسو_SKIP_يمبورت_REGEX": "pycln.utils.regexu.SKIP_IMPORT_REGEX",
    "بيكلن_وتيلس_ريجيكسو_STUB_FILE_REGEX": "pycln.utils.regexu.STUB_FILE_REGEX",
    "بيكلن_وتيلس_ريجيكسو_استثناء": "pycln.utils.regexu.EXCLUDE",
    "بيكلن_وتيلس_ريجيكسو_استثناء_REGEX": "pycln.utils.regexu.EXCLUDE_REGEX",
    "بيكلن_وتيلس_ريجيكسو_تضمين": "pycln.utils.regexu.INCLUDE",
    "بيكلن_وتيلس_ريجيكسو_تضمين_REGEX": "pycln.utils.regexu.INCLUDE_REGEX",
    "بيكلن_وتيلس_ريجيكسو_جيتيجنور": "pycln.utils.regexu.GITIGNORE",
    "بيكلن_وتيلس_ريفاكتور_ISWIN": "pycln.utils.refactor.ISWIN",
    "بيكلن_وتيلس_ريفاكتور_PYCLN_UTILS": "pycln.utils.refactor.PYCLN_UTILS",
    "بيكلن_وتيلس_ريفاكتور_ترانسفورم": "pycln.utils.refactor.TRANSFORM",
    "بيكلن_وتيلس_ريفاكتور_تشانج_MARK": "pycln.utils.refactor.CHANGE_MARK",
    "بيكلن_وتيلس_ريفاكتور_نوبيكلن": "pycln.utils.refactor.NOPYCLN",
    "بيكلن_وتيلس_ياو_CRLF": "pycln.utils.iou.CRLF",
    "بيكلن_وتيلس_ياو_FORM_FEED_CHAR": "pycln.utils.iou.FORM_FEED_CHAR",
    "بيكلن_وتيلس_ياو_LF": "pycln.utils.iou.LF",
}

IMPORT_MODULES = ['pycln', 'pycln.utils.config', 'pycln.utils.iou', 'pycln.utils.pathu', 'pycln.utils.refactor', 'pycln.utils.regexu', 'pycln.utils.report', 'pycln.utils.scan', 'pycln.utils.transform']
IMPORT_CHECK = r"(?<![\w.])(?:pycln)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCLN_HELP = [
    "# pycln - مكتبة pycln للغة APL",
]

_PYCLN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pycln_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCLN_CONSTS:
        return PYCLN_CONSTS[word]
    if word in PYCLN_FUNCS:
        return PYCLN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCLN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCLN_TOKEN.sub(_pycln_replace, text)
