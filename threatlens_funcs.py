"""مولّد تلقائياً — مكتبة threatlens لـ APL.

مكتبة threatlens للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية threatlens، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

THREATLENS_FUNCS = {
    "ثريتلينس_ريبورتس_جينيرات_ريبورت": "threatlens.reports.generate_report",
    "ثريتلينس_سيرفير_اسيس_بريفاسي_يمباكت": "threatlens.server.assess_privacy_impact",
    "ثريتلينس_سيرفير_اناليز_ثريت_لاندسكاب": "threatlens.server.analyze_threat_landscape",
    "ثريتلينس_سيرفير_بويلد_اتاك_تري_تول": "threatlens.server.build_attack_tree_tool",
    "ثريتلينس_سيرفير_جينيرات_ثريت_ريبورت": "threatlens.server.generate_threat_report",
    "ثريتلينس_سيرفير_سكور_ريسكس": "threatlens.server.score_risks",
    "ثريتلينس_سيرفير_سوجيست_ميتيجاتيونس": "threatlens.server.suggest_mitigations",
    "ثريتلينس_سيرفير_شغّل_باستا_اناليسيس": "threatlens.server.run_pasta_analysis",
    "ثريتلينس_سيرفير_طبّق_إلى_كو": "threatlens.server.map_to_cwe",
    "ثريتلينس_سيرفير_كوريلات_فراميوركس": "threatlens.server.correlate_frameworks",
    "ثريتلينس_فراميوركس_اتاك_تري_بويلد_اتاك_تري": "threatlens.frameworks.attack_tree.build_attack_tree",
    "ثريتلينس_فراميوركس_اتاك_تري_بويلد_اتاك_تريس": "threatlens.frameworks.attack_tree.build_attack_trees",
    "ثريتلينس_فراميوركس_باستا_شغّل_باستا": "threatlens.frameworks.pasta.run_pasta",
    "ثريتلينس_فراميوركس_دريد_اجريجات_ريسك": "threatlens.frameworks.dread.aggregate_risk",
    "ثريتلينس_فراميوركس_دريد_سكور_ثريت": "threatlens.frameworks.dread.score_threat",
    "ثريتلينس_فراميوركس_دريد_سكور_ثريتس": "threatlens.frameworks.dread.score_threats",
    "ثريتلينس_فراميوركس_ستريد_اناليز_ستريد": "threatlens.frameworks.stride.analyze_stride",
    "ثريتلينس_فراميوركس_ستريد_ستريد_كاتيجوريس_فور_نص": "threatlens.frameworks.stride.stride_categories_for_text",
    "ثريتلينس_فراميوركس_ليندون_اسيس_بريفاسي": "threatlens.frameworks.linddun.assess_privacy",
    "ثريتلينس_فراميوركس_ليندون_ديتيكت_بريفاسي_سيجنالس": "threatlens.frameworks.linddun.detect_privacy_signals",
    "ثريتلينس_كوريلاتيون_فراميورك_كوفيراج_سوماري": "threatlens.correlation.framework_coverage_summary",
    "ثريتلينس_كوريلاتيون_كوريلات_ثريت": "threatlens.correlation.correlate_threat",
    "ثريتلينس_كوريلاتيون_كوريلات_كل": "threatlens.correlation.correlate_all",
    "ثريتلينس_مابينجس_كويس_فور_ثريت_كاتيجوريس": "threatlens.mappings.cwes_for_threat_categories",
    "ثريتلينس_مابينجس_ليندون_فور_ستريد": "threatlens.mappings.linddun_for_stride",
    "ثريتلينس_مابينجس_ميتر_فور_ثريت_كاتيجوريس": "threatlens.mappings.mitre_for_threat_categories",
    "ثريتلينس_موديلس_اتاك_تري": "threatlens.models.AttackTree",
    "ثريتلينس_موديلس_اتاك_نود": "threatlens.models.AttackNode",
    "ثريتلينس_موديلس_باستا_ستاج": "threatlens.models.PastaStage",
    "ثريتلينس_موديلس_باستا_ستاج_نتيجة": "threatlens.models.PastaStageResult",
    "ثريتلينس_موديلس_بريفاسي_يمباكت": "threatlens.models.PrivacyImpact",
    "ثريتلينس_موديلس_ثريت": "threatlens.models.Threat",
    "ثريتلينس_موديلس_ثريت_لاندسكاب": "threatlens.models.ThreatLandscape",
    "ثريتلينس_موديلس_جات_نوع": "threatlens.models.GateType",
    "ثريتلينس_موديلس_دريد_سكور": "threatlens.models.DreadScore",
    "ثريتلينس_موديلس_ستريد_كاتيجوري": "threatlens.models.StrideCategory",
    "ثريتلينس_موديلس_سيفيريتي": "threatlens.models.Severity",
    "ثريتلينس_موديلس_فراميورك_كوريلاتيون": "threatlens.models.FrameworkCorrelation",
    "ثريتلينس_موديلس_ليندون_كاتيجوري": "threatlens.models.LinddunCategory",
}

THREATLENS_CONSTS = {
    "ثريتلينس_ريبورتس_TYPE_تشيكينج": "threatlens.reports.TYPE_CHECKING",
    "ثريتلينس_فراميوركس_اتاك_تري_TYPE_تشيكينج": "threatlens.frameworks.attack_tree.TYPE_CHECKING",
    "ثريتلينس_فراميوركس_باستا_TYPE_تشيكينج": "threatlens.frameworks.pasta.TYPE_CHECKING",
    "ثريتلينس_فراميوركس_دريد_TYPE_تشيكينج": "threatlens.frameworks.dread.TYPE_CHECKING",
    "ثريتلينس_فراميوركس_ستريد_TYPE_تشيكينج": "threatlens.frameworks.stride.TYPE_CHECKING",
    "ثريتلينس_فراميوركس_ليندون_TYPE_تشيكينج": "threatlens.frameworks.linddun.TYPE_CHECKING",
    "ثريتلينس_كوريلاتيون_TYPE_تشيكينج": "threatlens.correlation.TYPE_CHECKING",
    "ثريتلينس_موديلس_باستا_ستاج_RISK_يمباكت": "threatlens.models.PastaStage.RISK_IMPACT",
    "ثريتلينس_موديلس_باستا_ستاج_اتاك_موديلينج": "threatlens.models.PastaStage.ATTACK_MODELING",
    "ثريتلينس_موديلس_باستا_ستاج_بوسينيس_وبجيكتيفيس": "threatlens.models.PastaStage.BUSINESS_OBJECTIVES",
    "ثريتلينس_موديلس_باستا_ستاج_تيتشنيكال_SCOPE": "threatlens.models.PastaStage.TECHNICAL_SCOPE",
    "ثريتلينس_موديلس_باستا_ستاج_ثريت_اناليسيس": "threatlens.models.PastaStage.THREAT_ANALYSIS",
    "ثريتلينس_موديلس_باستا_ستاج_ديكومبوسيتيون": "threatlens.models.PastaStage.DECOMPOSITION",
    "ثريتلينس_موديلس_باستا_ستاج_فولنيرابيليتي_اناليسيس": "threatlens.models.PastaStage.VULNERABILITY_ANALYSIS",
    "ثريتلينس_موديلس_جات_نوع_AND": "threatlens.models.GateType.AND",
    "ثريتلينس_موديلس_جات_نوع_LEAF": "threatlens.models.GateType.LEAF",
    "ثريتلينس_موديلس_جات_نوع_OR": "threatlens.models.GateType.OR",
    "ثريتلينس_موديلس_ستريد_كاتيجوري_تامبيرينج": "threatlens.models.StrideCategory.TAMPERING",
    "ثريتلينس_موديلس_ستريد_كاتيجوري_دينيال_OF_سيرفيك": "threatlens.models.StrideCategory.DENIAL_OF_SERVICE",
    "ثريتلينس_موديلس_ستريد_كاتيجوري_ريبودياتيون": "threatlens.models.StrideCategory.REPUDIATION",
    "ثريتلينس_موديلس_ستريد_كاتيجوري_سبوفينج": "threatlens.models.StrideCategory.SPOOFING",
    "ثريتلينس_موديلس_ستريد_كاتيجوري_يليفاتيون_OF_بريفيليج": "threatlens.models.StrideCategory.ELEVATION_OF_PRIVILEGE",
    "ثريتلينس_موديلس_ستريد_كاتيجوري_ينفورماتيون_ديسكلوسور": "threatlens.models.StrideCategory.INFORMATION_DISCLOSURE",
    "ثريتلينس_موديلس_سيفيريتي_HIGH": "threatlens.models.Severity.HIGH",
    "ثريتلينس_موديلس_سيفيريتي_INFO": "threatlens.models.Severity.INFO",
    "ثريتلينس_موديلس_سيفيريتي_LOW": "threatlens.models.Severity.LOW",
    "ثريتلينس_موديلس_سيفيريتي_كريتيكال": "threatlens.models.Severity.CRITICAL",
    "ثريتلينس_موديلس_سيفيريتي_ميديوم": "threatlens.models.Severity.MEDIUM",
    "ثريتلينس_موديلس_ليندون_كاتيجوري_NON_ريبودياتيون": "threatlens.models.LinddunCategory.NON_REPUDIATION",
    "ثريتلينس_موديلس_ليندون_كاتيجوري_NON_كومبليانك": "threatlens.models.LinddunCategory.NON_COMPLIANCE",
    "ثريتلينس_موديلس_ليندون_كاتيجوري_ديتيكتابيليتي": "threatlens.models.LinddunCategory.DETECTABILITY",
    "ثريتلينس_موديلس_ليندون_كاتيجوري_ديسكلوسور": "threatlens.models.LinddunCategory.DISCLOSURE",
    "ثريتلينس_موديلس_ليندون_كاتيجوري_لينكابيليتي": "threatlens.models.LinddunCategory.LINKABILITY",
    "ثريتلينس_موديلس_ليندون_كاتيجوري_وناوارينيس": "threatlens.models.LinddunCategory.UNAWARENESS",
    "ثريتلينس_موديلس_ليندون_كاتيجوري_يدينتيفيابيليتي": "threatlens.models.LinddunCategory.IDENTIFIABILITY",
}

IMPORT_MODULES = ['threatlens', 'threatlens.correlation', 'threatlens.frameworks.attack_tree', 'threatlens.frameworks.dread', 'threatlens.frameworks.linddun', 'threatlens.frameworks.pasta', 'threatlens.frameworks.stride', 'threatlens.mappings', 'threatlens.models', 'threatlens.reports', 'threatlens.server']
IMPORT_CHECK = r"(?<![\w.])(?:threatlens)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

THREATLENS_HELP = [
    "# threatlens - مكتبة threatlens للغة APL",
]

_THREATLENS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _threatlens_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in THREATLENS_CONSTS:
        return THREATLENS_CONSTS[word]
    if word in THREATLENS_FUNCS:
        return THREATLENS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def THREATLENS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _THREATLENS_TOKEN.sub(_threatlens_replace, text)
