# مكتبة peakrdl_cli للغة APL

مكتبة peakrdl للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `peakrdl`.

## التثبيت

```
عمار مكتبة تحميل peakrdl_cli
```

أو من داخل مشروعك:

```apl
استورد peakrdl
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `peakrdl`، فلازم تكون متسطبة:

```
pip install peakrdl-cli
```

## الكلمات اللي بتضيفها

**86 عنصراً عربياً** (الدوال: 76، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيكردل_إعداد_ستشيما_أي_نوع` | `peakrdl.config.schema.AnyType` | دالة |
| `بيكردل_إعداد_ستشيما_أي_نوع_يكستراكت` | `peakrdl.config.schema.AnyType.extract` | دالة |
| `بيكردل_إعداد_ستشيما_اري` | `peakrdl.config.schema.Array` | دالة |
| `بيكردل_إعداد_ستشيما_اري_يكستراكت` | `peakrdl.config.schema.Array.extract` | دالة |
| `بيكردل_إعداد_ستشيما_بولين` | `peakrdl.config.schema.Boolean` | دالة |
| `بيكردل_إعداد_ستشيما_بيثون_وبجيكت_يمبورت` | `peakrdl.config.schema.PythonObjectImport` | دالة |
| `بيكردل_إعداد_ستشيما_بيثون_وبجيكت_يمبورت_يكستراكت` | `peakrdl.config.schema.PythonObjectImport.extract` | دالة |
| `بيكردل_إعداد_ستشيما_تاريخ` | `peakrdl.config.schema.Date` | دالة |
| `بيكردل_إعداد_ستشيما_تاريخ_ووقت` | `peakrdl.config.schema.DateTime` | دالة |
| `بيكردل_إعداد_ستشيما_تشويك` | `peakrdl.config.schema.Choice` | دالة |
| `بيكردل_إعداد_ستشيما_تشويك_يكستراكت` | `peakrdl.config.schema.Choice.extract` | دالة |
| `بيكردل_إعداد_ستشيما_ثابت_مابينج` | `peakrdl.config.schema.FixedMapping` | دالة |
| `بيكردل_إعداد_ستشيما_ثابت_مابينج_يكستراكت` | `peakrdl.config.schema.FixedMapping.extract` | دالة |
| `بيكردل_إعداد_ستشيما_ديريكتوري_مسار` | `peakrdl.config.schema.DirectoryPath` | دالة |
| `بيكردل_إعداد_ستشيما_ديريكتوري_مسار_يكستراكت` | `peakrdl.config.schema.DirectoryPath.extract` | دالة |
| `بيكردل_إعداد_ستشيما_ستشيما` | `peakrdl.config.schema.Schema` | دالة |
| `بيكردل_إعداد_ستشيما_ستشيما_استثناء` | `peakrdl.config.schema.SchemaException` | دالة |
| `بيكردل_إعداد_ستشيما_ستشيما_يكستراكت` | `peakrdl.config.schema.Schema.extract` | دالة |
| `بيكردل_إعداد_ستشيما_عشري` | `peakrdl.config.schema.Float` | دالة |
| `بيكردل_إعداد_ستشيما_مسار` | `peakrdl.config.schema.Path` | دالة |
| `بيكردل_إعداد_ستشيما_مسار_يكستراكت` | `peakrdl.config.schema.Path.extract` | دالة |
| `بيكردل_إعداد_ستشيما_ملف_مسار` | `peakrdl.config.schema.FilePath` | دالة |
| `بيكردل_إعداد_ستشيما_ملف_مسار_يكستراكت` | `peakrdl.config.schema.FilePath.extract` | دالة |
| `بيكردل_إعداد_ستشيما_نص` | `peakrdl.config.schema.String` | دالة |
| `بيكردل_إعداد_ستشيما_نورماليز` | `peakrdl.config.schema.normalize` | دالة |
| `بيكردل_إعداد_ستشيما_وسير_مابينج` | `peakrdl.config.schema.UserMapping` | دالة |
| `بيكردل_إعداد_ستشيما_وسير_مابينج_يكستراكت` | `peakrdl.config.schema.UserMapping.extract` | دالة |
| `بيكردل_إعداد_ستشيما_وقت` | `peakrdl.config.schema.Time` | دالة |
| `بيكردل_إعداد_ستشيما_ينتيجير` | `peakrdl.config.schema.Integer` | دالة |
| `بيكردل_إعداد_لودير_اب_إعداد` | `peakrdl.config.loader.AppConfig` | دالة |
| `بيكردل_إعداد_لودير_اب_إعداد_جلب_ناميسباك` | `peakrdl.config.loader.AppConfig.get_namespace` | دالة |
| `بيكردل_إعداد_لودير_حمّل_كفج` | `peakrdl.config.loader.load_cfg` | دالة |
| `بيكردل_ارجفيل_بارس_ارجفيل` | `peakrdl.argfile.parse_argfile` | دالة |
| `بيكردل_ارجفيل_يكسباند_ارجفيل` | `peakrdl.argfile.expand_argfile` | دالة |
| `بيكردل_ارجفيل_يكسباند_توكينس` | `peakrdl.argfile.expand_tokens` | دالة |
| `بيكردل_بروسيس_ينبوت_أضف_ردل_كومبيل_ارجومينتس` | `peakrdl.process_input.add_rdl_compile_arguments` | دالة |
| `بيكردل_بروسيس_ينبوت_أضف_يلابورات_ارجومينتس` | `peakrdl.process_input.add_elaborate_arguments` | دالة |
| `بيكردل_بروسيس_ينبوت_أضف_يمبورتير_ارجومينتس` | `peakrdl.process_input.add_importer_arguments` | دالة |
| `بيكردل_بروسيس_ينبوت_بارس_باراميتيرس` | `peakrdl.process_input.parse_parameters` | دالة |
| `بيكردل_بروسيس_ينبوت_بارس_ديفينيس` | `peakrdl.process_input.parse_defines` | دالة |
| `بيكردل_بروسيس_ينبوت_بروسيس_ينبوت` | `peakrdl.process_input.process_input` | دالة |
| `بيكردل_بروسيس_ينبوت_حمّل_ملف` | `peakrdl.process_input.load_file` | دالة |
| `بيكردل_بلوجينس_يكسبورتير_جلب_يكسبورتير_بلوجينس` | `peakrdl.plugins.exporter.get_exporter_plugins` | دالة |
| `بيكردل_بلوجينس_يكسبورتير_يكسبورتير_سوبكوماند_بلوجين` | `peakrdl.plugins.exporter.ExporterSubcommandPlugin` | دالة |
| `بيكردل_بلوجينس_يمبورتير_جلب_يمبورتير_بلوجينس` | `peakrdl.plugins.importer.get_importer_plugins` | دالة |
| `بيكردل_بلوجينس_يمبورتير_يمبورتير_بلوجين` | `peakrdl.plugins.importer.ImporterPlugin` | دالة |
| `بيكردل_بلوجينس_ينتري_بوينتس_جلب_اسم_فروم_ديست` | `peakrdl.plugins.entry_points.get_name_from_dist` | دالة |
| `بيكردل_بلوجينس_ينتري_بوينتس_جلب_ينتري_بوينتس` | `peakrdl.plugins.entry_points.get_entry_points` | دالة |
| `بيكردل_سوبكوماند_سوبكوماند` | `peakrdl.subcommand.Subcommand` | دالة |
| `بيكردل_سوبكوماند_سوبكوماند_أضف_ارجومينتس` | `peakrdl.subcommand.Subcommand.add_arguments` | دالة |
| `بيكردل_سوبكوماند_سوبكوماند_مين` | `peakrdl.subcommand.Subcommand.main` | دالة |
| `بيكردل_سوبكوماند_يكسبورتير_سوبكوماند` | `peakrdl.subcommand.ExporterSubcommand` | دالة |
| `بيكردل_سوبكوماند_يكسبورتير_سوبكوماند_أضف_ارجومينتس` | `peakrdl.subcommand.ExporterSubcommand.add_arguments` | دالة |
| `بيكردل_سوبكوماند_يكسبورتير_سوبكوماند_أضف_يكسبورتير_ارجومينتس` | `peakrdl.subcommand.ExporterSubcommand.add_exporter_arguments` | دالة |
| `بيكردل_سوبكوماند_يكسبورتير_سوبكوماند_دو_يكسبورت` | `peakrdl.subcommand.ExporterSubcommand.do_export` | دالة |
| `بيكردل_سوبكوماند_يكسبورتير_سوبكوماند_مين` | `peakrdl.subcommand.ExporterSubcommand.main` | دالة |
| `بيكردل_كمد_بريبروسيس_بريبروسيس` | `peakrdl.cmd.preprocess.Preprocess` | دالة |
| `بيكردل_كمد_بريبروسيس_بريبروسيس_أضف_ارجومينتس` | `peakrdl.cmd.preprocess.Preprocess.add_arguments` | دالة |
| `بيكردل_كمد_بريبروسيس_بريبروسيس_مين` | `peakrdl.cmd.preprocess.Preprocess.main` | دالة |
| `بيكردل_كمد_فرّغ_فرّغ` | `peakrdl.cmd.dump.Dump` | دالة |
| `بيكردل_كمد_فرّغ_فرّغ_أضف_يكسبورتير_ارجومينتس` | `peakrdl.cmd.dump.Dump.add_exporter_arguments` | دالة |
| `بيكردل_كمد_فرّغ_فرّغ_دو_يكسبورت` | `peakrdl.cmd.dump.Dump.do_export` | دالة |
| `بيكردل_كمد_فرّغ_فرّغ_ليستينير` | `peakrdl.cmd.dump.DumpListener` | دالة |
| `بيكردل_كمد_فرّغ_فرّغ_ليستينير_ينتير_ريج` | `peakrdl.cmd.dump.DumpListener.enter_Reg` | دالة |
| `بيكردل_كمد_فرّغ_فرّغ_ليستينير_ينتير_فيلد` | `peakrdl.cmd.dump.DumpListener.enter_Field` | دالة |
| `بيكردل_كمد_قائمة_جلوبالس_قائمة_جلوبالس` | `peakrdl.cmd.list_globals.ListGlobals` | دالة |
| `بيكردل_كمد_قائمة_جلوبالس_قائمة_جلوبالس_أضف_ارجومينتس` | `peakrdl.cmd.list_globals.ListGlobals.add_arguments` | دالة |
| `بيكردل_كمد_قائمة_جلوبالس_قائمة_جلوبالس_مين` | `peakrdl.cmd.list_globals.ListGlobals.main` | دالة |
| `بيكردل_مين_جلب_بيكردل_كفج_ارج` | `peakrdl.main.get_peakrdl_cfg_arg` | دالة |
| `بيكردل_مين_ريبورت_بلوجينس_يمبل` | `peakrdl.main.ReportPluginsImpl` | دالة |
| `بيكردل_مين_سوبكوماند_هيلب_فورماتير` | `peakrdl.main.SubcommandHelpFormatter` | دالة |
| `بيكردل_مين_مين` | `peakrdl.main.main` | دالة |
| `بيكردل_يمبورتير_يمبورتير` | `peakrdl.importer.Importer` | دالة |
| `بيكردل_يمبورتير_يمبورتير_أضف_يمبورتير_ارجومينتس` | `peakrdl.importer.Importer.add_importer_arguments` | دالة |
| `بيكردل_يمبورتير_يمبورتير_دو_يمبورت` | `peakrdl.importer.Importer.do_import` | دالة |
| `بيكردل_يمبورتير_يمبورتير_هل_كومباتيبل` | `peakrdl.importer.Importer.is_compatible` | دالة |
| `بيكردل_بروسيس_ينبوت_TYPE_تشيكينج` | `peakrdl.process_input.TYPE_CHECKING` | ثابت |
| `بيكردل_بلوجينس_يكسبورتير_TYPE_تشيكينج` | `peakrdl.plugins.exporter.TYPE_CHECKING` | ثابت |
| `بيكردل_بلوجينس_يمبورتير_TYPE_تشيكينج` | `peakrdl.plugins.importer.TYPE_CHECKING` | ثابت |
| `بيكردل_بلوجينس_ينتري_بوينتس_TYPE_تشيكينج` | `peakrdl.plugins.entry_points.TYPE_CHECKING` | ثابت |
| `بيكردل_سوبكوماند_TYPE_تشيكينج` | `peakrdl.subcommand.TYPE_CHECKING` | ثابت |
| `بيكردل_كمد_بريبروسيس_TYPE_تشيكينج` | `peakrdl.cmd.preprocess.TYPE_CHECKING` | ثابت |
| `بيكردل_كمد_فرّغ_TYPE_تشيكينج` | `peakrdl.cmd.dump.TYPE_CHECKING` | ثابت |
| `بيكردل_كمد_قائمة_جلوبالس_TYPE_تشيكينج` | `peakrdl.cmd.list_globals.TYPE_CHECKING` | ثابت |
| `بيكردل_مين_ديسكريبتيون` | `peakrdl.main.DESCRIPTION` | ثابت |
| `بيكردل_يمبورتير_TYPE_تشيكينج` | `peakrdl.importer.TYPE_CHECKING` | ثابت |
