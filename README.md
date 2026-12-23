# مكتبة hive_builder للغة APL

مكتبة hive_builder للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hive_builder`.

## التثبيت

```
عمار مكتبة تحميل hive_builder
```

أو من داخل مشروعك:

```apl
استورد hive_builder
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hive_builder`، فلازم تكون متسطبة:

```
pip install hive-builder
```

## الكلمات اللي بتضيفها

**78 عنصراً عربياً** (الدوال: 76، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_هيف_انسبيل_كوماند_أساس` | `hive_builder.hive.ansbileCommandBase` | دالة |
| `مكتبة_هيف_انسبيل_كوماند_أساس_بويلد_كونتيكست` | `hive_builder.hive.ansbileCommandBase.build_context` | دالة |
| `مكتبة_هيف_انسبيل_كوماند_أساس_جلب_بليبوك_مسار` | `hive_builder.hive.ansbileCommandBase.get_playbook_path` | دالة |
| `مكتبة_هيف_انسبيل_كوماند_أساس_سيتوب_بارسير` | `hive_builder.hive.ansbileCommandBase.setup_parser` | دالة |
| `مكتبة_هيف_انسبيل_كوماند_أساس_كوليكت_انسيبل_فارس` | `hive_builder.hive.ansbileCommandBase.collect_ansible_vars` | دالة |
| `مكتبة_هيف_انسبيل_كوماند_أساس_كوليكت_انسيبل_كفج_فارس` | `hive_builder.hive.ansbileCommandBase.collect_ansible_cfg_vars` | دالة |
| `مكتبة_هيف_انسبيل_كوماند_أساس_كوليكت_ينفيرونمينت_فارس` | `hive_builder.hive.ansbileCommandBase.collect_environment_vars` | دالة |
| `مكتبة_هيف_بويلد_فولوميس` | `hive_builder.hive.buildVolumes` | دالة |
| `مكتبة_هيف_بويلد_فولوميس_جلب_حد_تارجيتس` | `hive_builder.hive.buildVolumes.get_limit_targets` | دالة |
| `مكتبة_هيف_بويلد_نيتوركس` | `hive_builder.hive.buildNetworks` | دالة |
| `مكتبة_هيف_بويلد_يماجيس` | `hive_builder.hive.buildImages` | دالة |
| `مكتبة_هيف_بويلد_يماجيس_جلب_حد_تارجيتس` | `hive_builder.hive.buildImages.get_limit_targets` | دالة |
| `مكتبة_هيف_بويلد_ينفرا` | `hive_builder.hive.buildInfra` | دالة |
| `مكتبة_هيف_جلب_بارسير` | `hive_builder.hive.get_parser` | دالة |
| `مكتبة_هيف_جلب_بيثون_مسار` | `hive_builder.hive.get_python_path` | دالة |
| `مكتبة_هيف_جلب_ينستالدير` | `hive_builder.hive.getInstalldir` | دالة |
| `مكتبة_هيف_جلب_ينستالدير_دو` | `hive_builder.hive.getInstalldir.do` | دالة |
| `مكتبة_هيف_خطأ` | `hive_builder.hive.Error` | دالة |
| `مكتبة_هيف_ديبلوي_سيرفيسيس` | `hive_builder.hive.deployServices` | دالة |
| `مكتبة_هيف_ديريكتوري_كاست` | `hive_builder.hive.directory_cast` | دالة |
| `مكتبة_هيف_ريداكت_اوس_كريدينتيالس` | `hive_builder.hive.redact_aws_credentials` | دالة |
| `مكتبة_هيف_سيتوب_باش_كومبليتيون` | `hive_builder.hive.setupBashCompletion` | دالة |
| `مكتبة_هيف_سيتوب_باش_كومبليتيون_دو` | `hive_builder.hive.setupBashCompletion.do` | دالة |
| `مكتبة_هيف_سيتوب_هوستس` | `hive_builder.hive.setupHosts` | دالة |
| `مكتبة_هيف_سيتوب_هوستس_جلب_حد_تارجيتس` | `hive_builder.hive.setupHosts.get_limit_targets` | دالة |
| `مكتبة_هيف_شغّل_اند_تشيك_انسيبل_بليبوك` | `hive_builder.hive.run_and_check_ansible_playbook` | دالة |
| `مكتبة_هيف_صحيح_كاست` | `hive_builder.hive.int_cast` | دالة |
| `مكتبة_هيف_ضبط_بيرسيستينت` | `hive_builder.hive.setPersistent` | دالة |
| `مكتبة_هيف_ضبط_بيرسيستينت_دو` | `hive_builder.hive.setPersistent.do` | دالة |
| `مكتبة_هيف_ضبط_بيرسيستينت_سيتوب_بارسير` | `hive_builder.hive.setPersistent.setup_parser` | دالة |
| `مكتبة_هيف_فاس_أساس` | `hive_builder.hive.phaseBase` | دالة |
| `مكتبة_هيف_فاس_أساس_جلب_حد_تارجيتس` | `hive_builder.hive.phaseBase.get_limit_targets` | دالة |
| `مكتبة_هيف_فاس_أساس_دو` | `hive_builder.hive.phaseBase.do` | دالة |
| `مكتبة_هيف_فاس_أساس_دو_واحد` | `hive_builder.hive.phaseBase.do_one` | دالة |
| `مكتبة_هيف_فاس_ويث_دوكير_سوكيت` | `hive_builder.hive.phaseWithDockerSocket` | دالة |
| `مكتبة_هيف_فاس_ويث_دوكير_سوكيت_دو_واحد` | `hive_builder.hive.phaseWithDockerSocket.do_one` | دالة |
| `مكتبة_هيف_قائمة_سيرفيسيس` | `hive_builder.hive.listServices` | دالة |
| `مكتبة_هيف_قائمة_سيرفيسيس_دو` | `hive_builder.hive.listServices.do` | دالة |
| `مكتبة_هيف_قائمة_فولوميس` | `hive_builder.hive.listVolumes` | دالة |
| `مكتبة_هيف_قائمة_فولوميس_دو` | `hive_builder.hive.listVolumes.do` | دالة |
| `مكتبة_هيف_قائمة_هوستس` | `hive_builder.hive.listHosts` | دالة |
| `مكتبة_هيف_قائمة_هوستس_دو` | `hive_builder.hive.listHosts.do` | دالة |
| `مكتبة_هيف_قاموس_كاست` | `hive_builder.hive.dict_cast` | دالة |
| `مكتبة_هيف_كل_فاس` | `hive_builder.hive.allPhase` | دالة |
| `مكتبة_هيف_كل_فاس_دو` | `hive_builder.hive.allPhase.do` | دالة |
| `مكتبة_هيف_كوماند_هاندلير_أساس` | `hive_builder.hive.commandHandlerBase` | دالة |
| `مكتبة_هيف_كوماند_هاندلير_أساس_سيتوب_بارسير` | `hive_builder.hive.commandHandlerBase.setup_parser` | دالة |
| `مكتبة_هيف_منطقي_كاست` | `hive_builder.hive.bool_cast` | دالة |
| `مكتبة_هيف_مين` | `hive_builder.hive.main` | دالة |
| `مكتبة_هيف_هيف_كونتيكست` | `hive_builder.hive.hiveContext` | دالة |
| `مكتبة_هيف_هيف_كونتيكست_أضف_ارجومينت` | `hive_builder.hive.hiveContext.add_argument` | دالة |
| `مكتبة_هيف_هيف_كونتيكست_جلب_بارسير` | `hive_builder.hive.hiveContext.get_parser` | دالة |
| `مكتبة_هيف_هيف_كونتيكست_جلب_كاست` | `hive_builder.hive.hiveContext.get_cast` | دالة |
| `مكتبة_هيف_هيف_كونتيكست_حمّل_بيرسيستينتس` | `hive_builder.hive.hiveContext.load_persistents` | دالة |
| `مكتبة_هيف_هيف_كونتيكست_حمّل_ديفاولتس` | `hive_builder.hive.hiveContext.load_defaults` | دالة |
| `مكتبة_هيف_هيف_كونتيكست_حمّل_فاريابليس_ميتينف` | `hive_builder.hive.hiveContext.load_variables_metainf` | دالة |
| `مكتبة_هيف_هيف_كونتيكست_حمّل_كوماند_سطر_خيارات` | `hive_builder.hive.hiveContext.load_command_line_options` | دالة |
| `مكتبة_هيف_هيف_كونتيكست_دو_سوبكوماند` | `hive_builder.hive.hiveContext.do_subcommand` | دالة |
| `مكتبة_هيف_هيف_كونتيكست_ريسيت_لوجير` | `hive_builder.hive.hiveContext.reset_logger` | دالة |
| `مكتبة_هيف_هيف_كونتيكست_ساف_بيرسيستينت` | `hive_builder.hive.hiveContext.save_persistent` | دالة |
| `مكتبة_هيف_هيف_كونتيكست_سيتوب` | `hive_builder.hive.hiveContext.setup` | دالة |
| `مكتبة_هيف_هيف_كونتيكست_ضبط_بيرسيستينت` | `hive_builder.hive.hiveContext.set_persistent` | دالة |
| `مكتبة_هيف_هيف_كونتيكست_ينيت_لوجير` | `hive_builder.hive.hiveContext.init_logger` | دالة |
| `مكتبة_هيف_هيف_كونتيكست_ينيتياليز` | `hive_builder.hive.hiveContext.initialize` | دالة |
| `مكتبة_هيف_يكسيك_سش` | `hive_builder.hive.execSsh` | دالة |
| `مكتبة_هيف_يكسيك_سش_دو` | `hive_builder.hive.execSsh.do` | دالة |
| `مكتبة_هيف_ينستال_كوليكتيون` | `hive_builder.hive.installCollection` | دالة |
| `مكتبة_هيف_ينستال_كوليكتيون_دو` | `hive_builder.hive.installCollection.do` | دالة |
| `مكتبة_هيف_ينفينتوري_قائمة` | `hive_builder.hive.inventoryList` | دالة |
| `مكتبة_هيف_ينفينتوري_قائمة_دو` | `hive_builder.hive.inventoryList.do` | دالة |
| `مكتبة_هيف_ينوم_كاست` | `hive_builder.hive.enum_cast` | دالة |
| `مكتبة_هيف_ينيتياليز_سيرفيسيس` | `hive_builder.hive.initializeServices` | دالة |
| `مكتبة_هيف_ينيتياليز_سيرفيسيس_جلب_بليبوك_مسار` | `hive_builder.hive.initializeServices.get_playbook_path` | دالة |
| `مكتبة_هيف_ينيتياليز_سيرفيسيس_جلب_حد_تارجيتس` | `hive_builder.hive.initializeServices.get_limit_targets` | دالة |
| `مكتبة_هيف_ينيتياليز_ينفيرونمينت` | `hive_builder.hive.initializeEnvironment` | دالة |
| `مكتبة_هيف_ينيتياليز_ينفيرونمينت_دو` | `hive_builder.hive.initializeEnvironment.do` | دالة |
| `مكتبة_هيف_DEBUG` | `hive_builder.hive.DEBUG` | ثابت |
| `مكتبة_هيف_INFO` | `hive_builder.hive.INFO` | ثابت |
