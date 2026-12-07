"""مولّد تلقائياً — مكتبة pytest_json_ctrf لـ APL.

مكتبة ctrf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ctrf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_JSON_CTRF_FUNCS = {
    "كترف_أساس_ميتاداتا_ريبورت_أساس_ميتاداتا_ريبورت": "ctrf.BaseMetadataReport.BaseMetadataReport",
    "كترف_أساس_ميتاداتا_ريبورت_أساس_ميتاداتا_ريبورت_بيتيست_رونتيست_بروتوكول": "ctrf.BaseMetadataReport.BaseMetadataReport.pytest_runtest_protocol",
    "كترف_أساس_ميتاداتا_ريبورت_أساس_ميتاداتا_ريبورت_بيتيست_رونتيست_ماكيريبورت": "ctrf.BaseMetadataReport.BaseMetadataReport.pytest_runtest_makereport",
    "كترف_أساس_ميتاداتا_ريبورت_أساس_ميتاداتا_ريبورت_بيتيست_كونفيجور": "ctrf.BaseMetadataReport.BaseMetadataReport.pytest_configure",
    "كترف_تيست_وبجيكت_تيست_ستاتوس": "ctrf.TestObject.TestStatus",
    "كترف_تيست_وبجيكت_تيست_وبجيكت": "ctrf.TestObject.TestObject",
    "كترف_تيست_وبجيكت_تيست_وبجيكت_حدّث": "ctrf.TestObject.TestObject.update",
    "كترف_تيست_وبجيكت_تيست_وبجيكت_سيرياليز": "ctrf.TestObject.TestObject.serialize",
    "كترف_تيست_وبجيكت_تيست_وبجيكت_ضبط_ستاتوس": "ctrf.TestObject.TestObject.set_status",
    "كترف_ريبورت_ريبورت": "ctrf.Report.Report",
    "كترف_ريبورت_ريبورت_إيقاف": "ctrf.Report.Report.stop",
    "كترف_ريبورت_ريبورت_بدء": "ctrf.Report.Report.start",
    "كترف_ريبورت_ريبورت_جلب_ريبورت": "ctrf.Report.Report.get_report",
    "كترف_ريبورت_ريبورت_ساف": "ctrf.Report.Report.save",
    "كترف_ريبورت_ريبورت_قائمة_تيستس_حسب_ستاتوس": "ctrf.Report.Report.list_tests_by_status",
    "كترف_ريبورت_ريبورت_كوليكت": "ctrf.Report.Report.collect",
    "كترف_كومون_تيست_ريبورت_بلوجين_CTRF": "ctrf.CommonTestReportPlugin.CTRF",
    "كترف_كومون_تيست_ريبورت_بلوجين_CTRF_بيتيست_رونتيست_لوجريبورت": "ctrf.CommonTestReportPlugin.CTRF.pytest_runtest_logreport",
    "كترف_كومون_تيست_ريبورت_بلوجين_CTRF_بيتيست_سيسيونستارت": "ctrf.CommonTestReportPlugin.CTRF.pytest_sessionstart",
    "كترف_كومون_تيست_ريبورت_بلوجين_CTRF_بيتيست_سيسيونفينيش": "ctrf.CommonTestReportPlugin.CTRF.pytest_sessionfinish",
    "كترف_مين_بيتيست_ادوبتيون": "ctrf.main.pytest_addoption",
    "كترف_مين_بيتيست_كونفيجور": "ctrf.main.pytest_configure",
    "كترف_مين_بيتيست_ونكونفيجور": "ctrf.main.pytest_unconfigure",
}

PYTEST_JSON_CTRF_CONSTS = {
    "كترف_مين_MAX_PARAM_طول": "ctrf.main.MAX_PARAM_LENGTH",
}

IMPORT_MODULES = ['ctrf', 'ctrf.BaseMetadataReport', 'ctrf.CommonTestReportPlugin', 'ctrf.Report', 'ctrf.TestObject', 'ctrf.main']
IMPORT_CHECK = r"(?<![\w.])(?:ctrf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_JSON_CTRF_HELP = [
    "# pytest_json_ctrf - مكتبة ctrf للغة APL",
]

_PYTEST_JSON_CTRF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_json_ctrf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_JSON_CTRF_CONSTS:
        return PYTEST_JSON_CTRF_CONSTS[word]
    if word in PYTEST_JSON_CTRF_FUNCS:
        return PYTEST_JSON_CTRF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_JSON_CTRF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_JSON_CTRF_TOKEN.sub(_pytest_json_ctrf_replace, text)
