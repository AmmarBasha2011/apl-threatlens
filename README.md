Last updated: 2026-12-08

# مكتبة threatlens للغة APL

مكتبة threatlens للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `threatlens`.

## التثبيت

```
عمار مكتبة تحميل threatlens
```

أو من داخل مشروعك:

```apl
استورد threatlens
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `threatlens`، فلازم تكون متسطبة:

```
pip install threatlens
```

## الكلمات اللي بتضيفها

**74 عنصراً عربياً** (الدوال: 39، الثوابت: 35).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ثريتلينس_ريبورتس_جينيرات_ريبورت` | `threatlens.reports.generate_report` | دالة |
| `ثريتلينس_سيرفير_اسيس_بريفاسي_يمباكت` | `threatlens.server.assess_privacy_impact` | دالة |
| `ثريتلينس_سيرفير_اناليز_ثريت_لاندسكاب` | `threatlens.server.analyze_threat_landscape` | دالة |
| `ثريتلينس_سيرفير_بويلد_اتاك_تري_تول` | `threatlens.server.build_attack_tree_tool` | دالة |
| `ثريتلينس_سيرفير_جينيرات_ثريت_ريبورت` | `threatlens.server.generate_threat_report` | دالة |
| `ثريتلينس_سيرفير_سكور_ريسكس` | `threatlens.server.score_risks` | دالة |
| `ثريتلينس_سيرفير_سوجيست_ميتيجاتيونس` | `threatlens.server.suggest_mitigations` | دالة |
| `ثريتلينس_سيرفير_شغّل_باستا_اناليسيس` | `threatlens.server.run_pasta_analysis` | دالة |
| `ثريتلينس_سيرفير_طبّق_إلى_كو` | `threatlens.server.map_to_cwe` | دالة |
| `ثريتلينس_سيرفير_كوريلات_فراميوركس` | `threatlens.server.correlate_frameworks` | دالة |
| `ثريتلينس_فراميوركس_اتاك_تري_بويلد_اتاك_تري` | `threatlens.frameworks.attack_tree.build_attack_tree` | دالة |
| `ثريتلينس_فراميوركس_اتاك_تري_بويلد_اتاك_تريس` | `threatlens.frameworks.attack_tree.build_attack_trees` | دالة |
| `ثريتلينس_فراميوركس_باستا_شغّل_باستا` | `threatlens.frameworks.pasta.run_pasta` | دالة |
| `ثريتلينس_فراميوركس_دريد_اجريجات_ريسك` | `threatlens.frameworks.dread.aggregate_risk` | دالة |
| `ثريتلينس_فراميوركس_دريد_سكور_ثريت` | `threatlens.frameworks.dread.score_threat` | دالة |
| `ثريتلينس_فراميوركس_دريد_سكور_ثريتس` | `threatlens.frameworks.dread.score_threats` | دالة |
| `ثريتلينس_فراميوركس_ستريد_اناليز_ستريد` | `threatlens.frameworks.stride.analyze_stride` | دالة |
| `ثريتلينس_فراميوركس_ستريد_ستريد_كاتيجوريس_فور_نص` | `threatlens.frameworks.stride.stride_categories_for_text` | دالة |
| `ثريتلينس_فراميوركس_ليندون_اسيس_بريفاسي` | `threatlens.frameworks.linddun.assess_privacy` | دالة |
| `ثريتلينس_فراميوركس_ليندون_ديتيكت_بريفاسي_سيجنالس` | `threatlens.frameworks.linddun.detect_privacy_signals` | دالة |
| `ثريتلينس_كوريلاتيون_فراميورك_كوفيراج_سوماري` | `threatlens.correlation.framework_coverage_summary` | دالة |
| `ثريتلينس_كوريلاتيون_كوريلات_ثريت` | `threatlens.correlation.correlate_threat` | دالة |
| `ثريتلينس_كوريلاتيون_كوريلات_كل` | `threatlens.correlation.correlate_all` | دالة |
| `ثريتلينس_مابينجس_كويس_فور_ثريت_كاتيجوريس` | `threatlens.mappings.cwes_for_threat_categories` | دالة |
| `ثريتلينس_مابينجس_ليندون_فور_ستريد` | `threatlens.mappings.linddun_for_stride` | دالة |
| `ثريتلينس_مابينجس_ميتر_فور_ثريت_كاتيجوريس` | `threatlens.mappings.mitre_for_threat_categories` | دالة |
| `ثريتلينس_موديلس_اتاك_تري` | `threatlens.models.AttackTree` | دالة |
| `ثريتلينس_موديلس_اتاك_نود` | `threatlens.models.AttackNode` | دالة |
| `ثريتلينس_موديلس_باستا_ستاج` | `threatlens.models.PastaStage` | دالة |
| `ثريتلينس_موديلس_باستا_ستاج_نتيجة` | `threatlens.models.PastaStageResult` | دالة |
| `ثريتلينس_موديلس_بريفاسي_يمباكت` | `threatlens.models.PrivacyImpact` | دالة |
| `ثريتلينس_موديلس_ثريت` | `threatlens.models.Threat` | دالة |
| `ثريتلينس_موديلس_ثريت_لاندسكاب` | `threatlens.models.ThreatLandscape` | دالة |
| `ثريتلينس_موديلس_جات_نوع` | `threatlens.models.GateType` | دالة |
| `ثريتلينس_موديلس_دريد_سكور` | `threatlens.models.DreadScore` | دالة |
| `ثريتلينس_موديلس_ستريد_كاتيجوري` | `threatlens.models.StrideCategory` | دالة |
| `ثريتلينس_موديلس_سيفيريتي` | `threatlens.models.Severity` | دالة |
| `ثريتلينس_موديلس_فراميورك_كوريلاتيون` | `threatlens.models.FrameworkCorrelation` | دالة |
| `ثريتلينس_موديلس_ليندون_كاتيجوري` | `threatlens.models.LinddunCategory` | دالة |
| `ثريتلينس_ريبورتس_TYPE_تشيكينج` | `threatlens.reports.TYPE_CHECKING` | ثابت |
| `ثريتلينس_فراميوركس_اتاك_تري_TYPE_تشيكينج` | `threatlens.frameworks.attack_tree.TYPE_CHECKING` | ثابت |
| `ثريتلينس_فراميوركس_باستا_TYPE_تشيكينج` | `threatlens.frameworks.pasta.TYPE_CHECKING` | ثابت |
| `ثريتلينس_فراميوركس_دريد_TYPE_تشيكينج` | `threatlens.frameworks.dread.TYPE_CHECKING` | ثابت |
| `ثريتلينس_فراميوركس_ستريد_TYPE_تشيكينج` | `threatlens.frameworks.stride.TYPE_CHECKING` | ثابت |
| `ثريتلينس_فراميوركس_ليندون_TYPE_تشيكينج` | `threatlens.frameworks.linddun.TYPE_CHECKING` | ثابت |
| `ثريتلينس_كوريلاتيون_TYPE_تشيكينج` | `threatlens.correlation.TYPE_CHECKING` | ثابت |
| `ثريتلينس_موديلس_باستا_ستاج_RISK_يمباكت` | `threatlens.models.PastaStage.RISK_IMPACT` | ثابت |
| `ثريتلينس_موديلس_باستا_ستاج_اتاك_موديلينج` | `threatlens.models.PastaStage.ATTACK_MODELING` | ثابت |
| `ثريتلينس_موديلس_باستا_ستاج_بوسينيس_وبجيكتيفيس` | `threatlens.models.PastaStage.BUSINESS_OBJECTIVES` | ثابت |
| `ثريتلينس_موديلس_باستا_ستاج_تيتشنيكال_SCOPE` | `threatlens.models.PastaStage.TECHNICAL_SCOPE` | ثابت |
| `ثريتلينس_موديلس_باستا_ستاج_ثريت_اناليسيس` | `threatlens.models.PastaStage.THREAT_ANALYSIS` | ثابت |
| `ثريتلينس_موديلس_باستا_ستاج_ديكومبوسيتيون` | `threatlens.models.PastaStage.DECOMPOSITION` | ثابت |
| `ثريتلينس_موديلس_باستا_ستاج_فولنيرابيليتي_اناليسيس` | `threatlens.models.PastaStage.VULNERABILITY_ANALYSIS` | ثابت |
| `ثريتلينس_موديلس_جات_نوع_AND` | `threatlens.models.GateType.AND` | ثابت |
| `ثريتلينس_موديلس_جات_نوع_LEAF` | `threatlens.models.GateType.LEAF` | ثابت |
| `ثريتلينس_موديلس_جات_نوع_OR` | `threatlens.models.GateType.OR` | ثابت |
| `ثريتلينس_موديلس_ستريد_كاتيجوري_تامبيرينج` | `threatlens.models.StrideCategory.TAMPERING` | ثابت |
| `ثريتلينس_موديلس_ستريد_كاتيجوري_دينيال_OF_سيرفيك` | `threatlens.models.StrideCategory.DENIAL_OF_SERVICE` | ثابت |
| `ثريتلينس_موديلس_ستريد_كاتيجوري_ريبودياتيون` | `threatlens.models.StrideCategory.REPUDIATION` | ثابت |
| `ثريتلينس_موديلس_ستريد_كاتيجوري_سبوفينج` | `threatlens.models.StrideCategory.SPOOFING` | ثابت |
| `ثريتلينس_موديلس_ستريد_كاتيجوري_يليفاتيون_OF_بريفيليج` | `threatlens.models.StrideCategory.ELEVATION_OF_PRIVILEGE` | ثابت |
| `ثريتلينس_موديلس_ستريد_كاتيجوري_ينفورماتيون_ديسكلوسور` | `threatlens.models.StrideCategory.INFORMATION_DISCLOSURE` | ثابت |
| `ثريتلينس_موديلس_سيفيريتي_HIGH` | `threatlens.models.Severity.HIGH` | ثابت |
| `ثريتلينس_موديلس_سيفيريتي_INFO` | `threatlens.models.Severity.INFO` | ثابت |
| `ثريتلينس_موديلس_سيفيريتي_LOW` | `threatlens.models.Severity.LOW` | ثابت |
| `ثريتلينس_موديلس_سيفيريتي_كريتيكال` | `threatlens.models.Severity.CRITICAL` | ثابت |
| `ثريتلينس_موديلس_سيفيريتي_ميديوم` | `threatlens.models.Severity.MEDIUM` | ثابت |
| `ثريتلينس_موديلس_ليندون_كاتيجوري_NON_ريبودياتيون` | `threatlens.models.LinddunCategory.NON_REPUDIATION` | ثابت |
| `ثريتلينس_موديلس_ليندون_كاتيجوري_NON_كومبليانك` | `threatlens.models.LinddunCategory.NON_COMPLIANCE` | ثابت |
| `ثريتلينس_موديلس_ليندون_كاتيجوري_ديتيكتابيليتي` | `threatlens.models.LinddunCategory.DETECTABILITY` | ثابت |
| `ثريتلينس_موديلس_ليندون_كاتيجوري_ديسكلوسور` | `threatlens.models.LinddunCategory.DISCLOSURE` | ثابت |
| `ثريتلينس_موديلس_ليندون_كاتيجوري_لينكابيليتي` | `threatlens.models.LinddunCategory.LINKABILITY` | ثابت |
| `ثريتلينس_موديلس_ليندون_كاتيجوري_وناوارينيس` | `threatlens.models.LinddunCategory.UNAWARENESS` | ثابت |
| `ثريتلينس_موديلس_ليندون_كاتيجوري_يدينتيفيابيليتي` | `threatlens.models.LinddunCategory.IDENTIFIABILITY` | ثابت |
