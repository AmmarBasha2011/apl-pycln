# مكتبة pycln للغة APL

مكتبة pycln للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pycln`.

## التثبيت

```
عمار مكتبة تحميل pycln
```

أو من داخل مشروعك:

```apl
استورد pycln
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pycln`، فلازم تكون متسطبة:

```
pip install pycln
```

## الكلمات اللي بتضيفها

**121 عنصراً عربياً** (الدوال: 90، الثوابت: 31).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيكلن_فيرسيون_رد_نداء` | `pycln.version_callback` | دالة |
| `بيكلن_وتيلس_إعداد_إعداد` | `pycln.utils.config.Config` | دالة |
| `بيكلن_وتيلس_إعداد_بارس_إعداد_ملف` | `pycln.utils.config.ParseConfigFile` | دالة |
| `بيكلن_وتيلس_إعداد_بارس_إعداد_ملف_بارس` | `pycln.utils.config.ParseConfigFile.parse` | دالة |
| `بيكلن_وتيلس_باثو_جلب_لوكال_يمبورت_بث_مسار` | `pycln.utils.pathu.get_local_import_pth_path` | دالة |
| `بيكلن_وتيلس_باثو_جلب_لوكال_يمبورت_فروم_بث_مسار` | `pycln.utils.pathu.get_local_import_from_pth_path` | دالة |
| `بيكلن_وتيلس_باثو_جلب_مودول_مسار` | `pycln.utils.pathu.get_module_path` | دالة |
| `بيكلن_وتيلس_باثو_يلد_ساورسيس` | `pycln.utils.pathu.yield_sources` | دالة |
| `بيكلن_وتيلس_ترانسفورم_ريبويلد_يمبورت` | `pycln.utils.transform.rebuild_import` | دالة |
| `بيكلن_وتيلس_ترانسفورم_يمبورت_ترانسفورمير` | `pycln.utils.transform.ImportTransformer` | دالة |
| `بيكلن_وتيلس_ترانسفورم_يمبورت_ترانسفورمير_ريفاكتور_يمبورت` | `pycln.utils.transform.ImportTransformer.refactor_import` | دالة |
| `بيكلن_وتيلس_ترانسفورم_يمبورت_ترانسفورمير_ريفاكتور_يمبورت_ستار` | `pycln.utils.transform.ImportTransformer.refactor_import_star` | دالة |
| `بيكلن_وتيلس_ترانسفورم_يمبورت_ترانسفورمير_ليف_يمبورت` | `pycln.utils.transform.ImportTransformer.leave_Import` | دالة |
| `بيكلن_وتيلس_ترانسفورم_يمبورت_ترانسفورمير_ليف_يمبورت_فروم` | `pycln.utils.transform.ImportTransformer.leave_ImportFrom` | دالة |
| `بيكلن_وتيلس_ريبورت_ريبورت` | `pycln.utils.report.Report` | دالة |
| `بيكلن_وتيلس_ريبورت_ريبورت_اوتبوت_ستدين_إلى_ستداوت` | `pycln.utils.report.Report.output_stdin_to_stdout` | دالة |
| `بيكلن_وتيلس_ريبورت_ريبورت_تشانجيد_ملف` | `pycln.utils.report.Report.changed_file` | دالة |
| `بيكلن_وتيلس_ريبورت_ريبورت_جلب_لوكاتيون` | `pycln.utils.report.Report.get_location` | دالة |
| `بيكلن_وتيلس_ريبورت_ريبورت_ريبويلد_ريبورت_يمبورت` | `pycln.utils.report.Report.rebuild_report_import` | دالة |
| `بيكلن_وتيلس_ريبورت_ريبورت_ريموفيد_يمبورت` | `pycln.utils.report.Report.removed_import` | دالة |
| `بيكلن_وتيلس_ريبورت_ريبورت_سيتشو` | `pycln.utils.report.Report.secho` | دالة |
| `بيكلن_وتيلس_ريبورت_ريبورت_فيلور` | `pycln.utils.report.Report.failure` | دالة |
| `بيكلن_وتيلس_ريبورت_ريبورت_كولوريد_ونيفيد_ديف` | `pycln.utils.report.Report.colored_unified_diff` | دالة |
| `بيكلن_وتيلس_ريبورت_ريبورت_ونتشانجيد_ملف` | `pycln.utils.report.Report.unchanged_file` | دالة |
| `بيكلن_وتيلس_ريبورت_ريبورت_يجنوريد_مسار` | `pycln.utils.report.Report.ignored_path` | دالة |
| `بيكلن_وتيلس_ريبورت_ريبورت_يجنوريد_يمبورت` | `pycln.utils.report.Report.ignored_import` | دالة |
| `بيكلن_وتيلس_ريبورت_ريبورت_يكسبانديد_ستار` | `pycln.utils.report.Report.expanded_star` | دالة |
| `بيكلن_وتيلس_ريبورت_ريبورت_ينيت_ويثاوت_كل_وارنينج` | `pycln.utils.report.Report.init_without_all_warning` | دالة |
| `بيكلن_وتيلس_ريجيكسو_جلب_جيتيجنور` | `pycln.utils.regexu.get_gitignore` | دالة |
| `بيكلن_وتيلس_ريجيكسو_ساف_كومبيل` | `pycln.utils.regexu.safe_compile` | دالة |
| `بيكلن_وتيلس_ريجيكسو_سترباث` | `pycln.utils.regexu.strpath` | دالة |
| `بيكلن_وتيلس_ريجيكسو_سكيب_ملف` | `pycln.utils.regexu.skip_file` | دالة |
| `بيكلن_وتيلس_ريجيكسو_سكيب_يمبورت` | `pycln.utils.regexu.skip_import` | دالة |
| `بيكلن_وتيلس_ريجيكسو_هل_ستوب_ملف` | `pycln.utils.regexu.is_stub_file` | دالة |
| `بيكلن_وتيلس_ريجيكسو_هل_يكسكلوديد` | `pycln.utils.regexu.is_excluded` | دالة |
| `بيكلن_وتيلس_ريجيكسو_هل_ينكلوديد` | `pycln.utils.regexu.is_included` | دالة |
| `بيكلن_وتيلس_ريجيكسو_هل_ينيت_ملف` | `pycln.utils.regexu.is_init_file` | دالة |
| `بيكلن_وتيلس_ريفاكتور_بي_مسار` | `pycln.utils.refactor.PyPath` | دالة |
| `بيكلن_وتيلس_ريفاكتور_ريفاكتور` | `pycln.utils.refactor.Refactor` | دالة |
| `بيكلن_وتيلس_ريفاكتور_ريفاكتور_احذف_وسيليس_باسيس` | `pycln.utils.refactor.Refactor.remove_useless_passes` | دالة |
| `بيكلن_وتيلس_ريفاكتور_ريفاكتور_سيسيون` | `pycln.utils.refactor.Refactor.session` | دالة |
| `بيكلن_وتيلس_ريفاكتور_كسول_ليب_CST_لودير` | `pycln.utils.refactor.LazyLibCSTLoader` | دالة |
| `بيكلن_وتيلس_سكان_بارس_است` | `pycln.utils.scan.parse_ast` | دالة |
| `بيكلن_وتيلس_سكان_ريكورسيف` | `pycln.utils.scan.recursive` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_إحصاءات` | `pycln.utils.scan.SourceStats` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير` | `pycln.utils.scan.SourceAnalyzer` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_جلب_إحصاءات` | `pycln.utils.scan.SourceAnalyzer.get_stats` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_اتريبوت` | `pycln.utils.scan.SourceAnalyzer.visit_Attribute` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_ارج` | `pycln.utils.scan.SourceAnalyzer.visit_arg` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_استدعاء` | `pycln.utils.scan.SourceAnalyzer.visit_Call` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_اسم` | `pycln.utils.scan.SourceAnalyzer.visit_Name` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_اسيجن` | `pycln.utils.scan.SourceAnalyzer.visit_Assign` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_اسينك_فونكتيون_ديف` | `pycln.utils.scan.SourceAnalyzer.visit_AsyncFunctionDef` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_ان_اسيجن` | `pycln.utils.scan.SourceAnalyzer.visit_AnnAssign` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_اوج_اسيجن` | `pycln.utils.scan.SourceAnalyzer.visit_AugAssign` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_سوبسكريبت` | `pycln.utils.scan.SourceAnalyzer.visit_Subscript` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_طابق_اس` | `pycln.utils.scan.SourceAnalyzer.visit_MatchAs` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_فونكتيون_ديف` | `pycln.utils.scan.SourceAnalyzer.visit_FunctionDef` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_كلاس_ديف` | `pycln.utils.scan.SourceAnalyzer.visit_ClassDef` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_يكسبر` | `pycln.utils.scan.SourceAnalyzer.visit_Expr` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_يمبورت` | `pycln.utils.scan.SourceAnalyzer.visit_Import` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_فيسيت_يمبورت_فروم` | `pycln.utils.scan.SourceAnalyzer.visit_ImportFrom` | دالة |
| `بيكلن_وتيلس_سكان_ساورك_اناليزير_يملك_كل` | `pycln.utils.scan.SourceAnalyzer.has_all` | دالة |
| `بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير` | `pycln.utils.scan.SideEffectsAnalyzer` | دالة |
| `بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير_جينيريك_فيسيت` | `pycln.utils.scan.SideEffectsAnalyzer.generic_visit` | دالة |
| `بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير_فيسيت_استدعاء` | `pycln.utils.scan.SideEffectsAnalyzer.visit_Call` | دالة |
| `بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير_فيسيت_اسينك_فونكتيون_ديف` | `pycln.utils.scan.SideEffectsAnalyzer.visit_AsyncFunctionDef` | دالة |
| `بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير_فيسيت_فونكتيون_ديف` | `pycln.utils.scan.SideEffectsAnalyzer.visit_FunctionDef` | دالة |
| `بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير_فيسيت_كلاس_ديف` | `pycln.utils.scan.SideEffectsAnalyzer.visit_ClassDef` | دالة |
| `بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير_فيسيت_يمبورت` | `pycln.utils.scan.SideEffectsAnalyzer.visit_Import` | دالة |
| `بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير_فيسيت_يمبورت_فروم` | `pycln.utils.scan.SideEffectsAnalyzer.visit_ImportFrom` | دالة |
| `بيكلن_وتيلس_سكان_سيد_يفيكتس_اناليزير_يملك_سيد_يفيكتس` | `pycln.utils.scan.SideEffectsAnalyzer.has_side_effects` | دالة |
| `بيكلن_وتيلس_سكان_يكسباند_يمبورت_ستار` | `pycln.utils.scan.expand_import_star` | دالة |
| `بيكلن_وتيلس_سكان_يمبورت_إحصاءات` | `pycln.utils.scan.ImportStats` | دالة |
| `بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير` | `pycln.utils.scan.ImportablesAnalyzer` | دالة |
| `بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_جلب_إحصاءات` | `pycln.utils.scan.ImportablesAnalyzer.get_stats` | دالة |
| `بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_جينيريك_فيسيت` | `pycln.utils.scan.ImportablesAnalyzer.generic_visit` | دالة |
| `بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_اسم` | `pycln.utils.scan.ImportablesAnalyzer.visit_Name` | دالة |
| `بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_اسيجن` | `pycln.utils.scan.ImportablesAnalyzer.visit_Assign` | دالة |
| `بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_اسينك_فونكتيون_ديف` | `pycln.utils.scan.ImportablesAnalyzer.visit_AsyncFunctionDef` | دالة |
| `بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_اوج_اسيجن` | `pycln.utils.scan.ImportablesAnalyzer.visit_AugAssign` | دالة |
| `بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_فونكتيون_ديف` | `pycln.utils.scan.ImportablesAnalyzer.visit_FunctionDef` | دالة |
| `بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_كلاس_ديف` | `pycln.utils.scan.ImportablesAnalyzer.visit_ClassDef` | دالة |
| `بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_يكسبر` | `pycln.utils.scan.ImportablesAnalyzer.visit_Expr` | دالة |
| `بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_يمبورت` | `pycln.utils.scan.ImportablesAnalyzer.visit_Import` | دالة |
| `بيكلن_وتيلس_سكان_يمبورتابليس_اناليزير_فيسيت_يمبورت_فروم` | `pycln.utils.scan.ImportablesAnalyzer.visit_ImportFrom` | دالة |
| `بيكلن_وتيلس_سكان_يملك_سيد_يفيكتس` | `pycln.utils.scan.HasSideEffects` | دالة |
| `بيكلن_وتيلس_ياو_اقرأ_ستدين` | `pycln.utils.iou.read_stdin` | دالة |
| `بيكلن_وتيلس_ياو_ساف_اقرأ` | `pycln.utils.iou.safe_read` | دالة |
| `بيكلن_وتيلس_ياو_ساف_اكتب` | `pycln.utils.iou.safe_write` | دالة |
| `بيكلن_ISWIN` | `pycln.ISWIN` | ثابت |
| `بيكلن_UTF8` | `pycln.UTF8` | ثابت |
| `بيكلن_وتيلس_باثو_DIST_باكاجيس` | `pycln.utils.pathu.DIST_PACKAGES` | ثابت |
| `بيكلن_وتيلس_باثو_ISWIN` | `pycln.utils.pathu.ISWIN` | ثابت |
| `بيكلن_وتيلس_باثو_LIB_دينلود` | `pycln.utils.pathu.LIB_DYNLOAD` | ثابت |
| `بيكلن_وتيلس_باثو_PTH_يكستينسيون` | `pycln.utils.pathu.PTH_EXTENSION` | ثابت |
| `بيكلن_وتيلس_باثو_PY_يكستينسيون` | `pycln.utils.pathu.PY_EXTENSION` | ثابت |
| `بيكلن_وتيلس_باثو_SITE_باكاجيس` | `pycln.utils.pathu.SITE_PACKAGES` | ثابت |
| `بيكلن_وتيلس_باثو_استثناء` | `pycln.utils.pathu.EXCLUDE` | ثابت |
| `بيكلن_وتيلس_باثو_تضمين` | `pycln.utils.pathu.INCLUDE` | ثابت |
| `بيكلن_وتيلس_باثو_جيتيجنور` | `pycln.utils.pathu.GITIGNORE` | ثابت |
| `بيكلن_وتيلس_ترانسفورم_سباسي4` | `pycln.utils.transform.SPACE4` | ثابت |
| `بيكلن_وتيلس_ريجيكسو_EMPTY_REGEX` | `pycln.utils.regexu.EMPTY_REGEX` | ثابت |
| `بيكلن_وتيلس_ريجيكسو_INIT_FILE_REGEX` | `pycln.utils.regexu.INIT_FILE_REGEX` | ثابت |
| `بيكلن_وتيلس_ريجيكسو_ISWIN` | `pycln.utils.regexu.ISWIN` | ثابت |
| `بيكلن_وتيلس_ريجيكسو_SKIP_FILE_REGEX` | `pycln.utils.regexu.SKIP_FILE_REGEX` | ثابت |
| `بيكلن_وتيلس_ريجيكسو_SKIP_يمبورت_REGEX` | `pycln.utils.regexu.SKIP_IMPORT_REGEX` | ثابت |
| `بيكلن_وتيلس_ريجيكسو_STUB_FILE_REGEX` | `pycln.utils.regexu.STUB_FILE_REGEX` | ثابت |
| `بيكلن_وتيلس_ريجيكسو_استثناء` | `pycln.utils.regexu.EXCLUDE` | ثابت |
| `بيكلن_وتيلس_ريجيكسو_استثناء_REGEX` | `pycln.utils.regexu.EXCLUDE_REGEX` | ثابت |
| `بيكلن_وتيلس_ريجيكسو_تضمين` | `pycln.utils.regexu.INCLUDE` | ثابت |
| `بيكلن_وتيلس_ريجيكسو_تضمين_REGEX` | `pycln.utils.regexu.INCLUDE_REGEX` | ثابت |
| `بيكلن_وتيلس_ريجيكسو_جيتيجنور` | `pycln.utils.regexu.GITIGNORE` | ثابت |
| `بيكلن_وتيلس_ريفاكتور_ISWIN` | `pycln.utils.refactor.ISWIN` | ثابت |
| `بيكلن_وتيلس_ريفاكتور_PYCLN_UTILS` | `pycln.utils.refactor.PYCLN_UTILS` | ثابت |
| `بيكلن_وتيلس_ريفاكتور_ترانسفورم` | `pycln.utils.refactor.TRANSFORM` | ثابت |
| `بيكلن_وتيلس_ريفاكتور_تشانج_MARK` | `pycln.utils.refactor.CHANGE_MARK` | ثابت |
| `بيكلن_وتيلس_ريفاكتور_نوبيكلن` | `pycln.utils.refactor.NOPYCLN` | ثابت |
| `بيكلن_وتيلس_ياو_CRLF` | `pycln.utils.iou.CRLF` | ثابت |
| `بيكلن_وتيلس_ياو_FORM_FEED_CHAR` | `pycln.utils.iou.FORM_FEED_CHAR` | ثابت |
| `بيكلن_وتيلس_ياو_LF` | `pycln.utils.iou.LF` | ثابت |
