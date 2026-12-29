Last updated: 2026-12-07

# مكتبة pytest_json_ctrf للغة APL

مكتبة ctrf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ctrf`.

## التثبيت

```
عمار مكتبة تحميل pytest_json_ctrf
```

أو من داخل مشروعك:

```apl
استورد ctrf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ctrf`، فلازم تكون متسطبة:

```
pip install pytest-json-ctrf
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 23، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كترف_أساس_ميتاداتا_ريبورت_أساس_ميتاداتا_ريبورت` | `ctrf.BaseMetadataReport.BaseMetadataReport` | دالة |
| `كترف_أساس_ميتاداتا_ريبورت_أساس_ميتاداتا_ريبورت_بيتيست_رونتيست_بروتوكول` | `ctrf.BaseMetadataReport.BaseMetadataReport.pytest_runtest_protocol` | دالة |
| `كترف_أساس_ميتاداتا_ريبورت_أساس_ميتاداتا_ريبورت_بيتيست_رونتيست_ماكيريبورت` | `ctrf.BaseMetadataReport.BaseMetadataReport.pytest_runtest_makereport` | دالة |
| `كترف_أساس_ميتاداتا_ريبورت_أساس_ميتاداتا_ريبورت_بيتيست_كونفيجور` | `ctrf.BaseMetadataReport.BaseMetadataReport.pytest_configure` | دالة |
| `كترف_تيست_وبجيكت_تيست_ستاتوس` | `ctrf.TestObject.TestStatus` | دالة |
| `كترف_تيست_وبجيكت_تيست_وبجيكت` | `ctrf.TestObject.TestObject` | دالة |
| `كترف_تيست_وبجيكت_تيست_وبجيكت_حدّث` | `ctrf.TestObject.TestObject.update` | دالة |
| `كترف_تيست_وبجيكت_تيست_وبجيكت_سيرياليز` | `ctrf.TestObject.TestObject.serialize` | دالة |
| `كترف_تيست_وبجيكت_تيست_وبجيكت_ضبط_ستاتوس` | `ctrf.TestObject.TestObject.set_status` | دالة |
| `كترف_ريبورت_ريبورت` | `ctrf.Report.Report` | دالة |
| `كترف_ريبورت_ريبورت_إيقاف` | `ctrf.Report.Report.stop` | دالة |
| `كترف_ريبورت_ريبورت_بدء` | `ctrf.Report.Report.start` | دالة |
| `كترف_ريبورت_ريبورت_جلب_ريبورت` | `ctrf.Report.Report.get_report` | دالة |
| `كترف_ريبورت_ريبورت_ساف` | `ctrf.Report.Report.save` | دالة |
| `كترف_ريبورت_ريبورت_قائمة_تيستس_حسب_ستاتوس` | `ctrf.Report.Report.list_tests_by_status` | دالة |
| `كترف_ريبورت_ريبورت_كوليكت` | `ctrf.Report.Report.collect` | دالة |
| `كترف_كومون_تيست_ريبورت_بلوجين_CTRF` | `ctrf.CommonTestReportPlugin.CTRF` | دالة |
| `كترف_كومون_تيست_ريبورت_بلوجين_CTRF_بيتيست_رونتيست_لوجريبورت` | `ctrf.CommonTestReportPlugin.CTRF.pytest_runtest_logreport` | دالة |
| `كترف_كومون_تيست_ريبورت_بلوجين_CTRF_بيتيست_سيسيونستارت` | `ctrf.CommonTestReportPlugin.CTRF.pytest_sessionstart` | دالة |
| `كترف_كومون_تيست_ريبورت_بلوجين_CTRF_بيتيست_سيسيونفينيش` | `ctrf.CommonTestReportPlugin.CTRF.pytest_sessionfinish` | دالة |
| `كترف_مين_بيتيست_ادوبتيون` | `ctrf.main.pytest_addoption` | دالة |
| `كترف_مين_بيتيست_كونفيجور` | `ctrf.main.pytest_configure` | دالة |
| `كترف_مين_بيتيست_ونكونفيجور` | `ctrf.main.pytest_unconfigure` | دالة |
| `كترف_مين_MAX_PARAM_طول` | `ctrf.main.MAX_PARAM_LENGTH` | ثابت |
