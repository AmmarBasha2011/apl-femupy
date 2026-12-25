"""مولّد تلقائياً — مكتبة femupy لـ APL.

مكتبة femupy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية femupy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FEMUPY_FUNCS = {
    "مكتبة_مين_MAC_ماتريكس": "femupy.main.MAC_matrix",
    "مكتبة_مين_اري_بلوت": "femupy.main.array_plot",
    "مكتبة_مين_بريبار_FMAC_ينبوت": "femupy.main.prepare_FMAC_input",
    "مكتبة_مين_دياج_MAC_ماتريكس": "femupy.main.diag_MAC_matrix",
    "مكتبة_مين_رتّب_حسب_دياجونال": "femupy.main.sort_by_diagonal",
    "مكتبة_مين_سوروجات_موديل": "femupy.main.SurrogateModel",
    "مكتبة_مين_سوروجات_موديل_أضف_بيانات": "femupy.main.SurrogateModel.add_data",
    "مكتبة_مين_سوروجات_موديل_افتراضي_باراميتيرس": "femupy.main.SurrogateModel.default_parameters",
    "مكتبة_مين_سوروجات_موديل_بريديكت": "femupy.main.SurrogateModel.predict",
    "مكتبة_مين_سوروجات_موديل_بريديكت_افتراضي": "femupy.main.SurrogateModel.predict_default",
    "مكتبة_مين_سوروجات_موديل_بلوت_سينسيتيفيتيس": "femupy.main.SurrogateModel.plot_sensitivities",
    "مكتبة_مين_سوروجات_موديل_ترين": "femupy.main.SurrogateModel.train",
    "مكتبة_مين_سوروجات_موديل_جينيرات_سامبليس": "femupy.main.SurrogateModel.generate_samples",
    "مكتبة_مين_سوروجات_موديل_كروس_فاليدات": "femupy.main.SurrogateModel.cross_validate",
    "مكتبة_مين_سوروجات_موديل_كومبوت_سينسيتيفيتيس": "femupy.main.SurrogateModel.compute_sensitivities",
    "مكتبة_مين_سيناريو": "femupy.main.Scenario",
    "مكتبة_مين_سيناريو_أضف_ويغتس": "femupy.main.Scenario.add_weights",
    "مكتبة_مين_سيناريو_بريديكت_مودال_بروبيرتيس": "femupy.main.Scenario.predict_modal_properties",
    "مكتبة_مين_سيناريو_بلوت_FMAC": "femupy.main.Scenario.plot_FMAC",
    "مكتبة_مين_سيناريو_بلوت_MAC": "femupy.main.Scenario.plot_MAC",
    "مكتبة_مين_طابق_موديس": "femupy.main.match_modes",
    "مكتبة_مين_كروس_فاليداتيون": "femupy.main.CrossValidation",
    "مكتبة_مين_كروس_فاليداتيون_بلوت": "femupy.main.CrossValidation.plot",
    "مكتبة_مين_كومبوت_دوت_برودوكتس": "femupy.main.compute_dot_products",
    "مكتبة_مين_كومبوت_وبجيكتيف_فونكتيون": "femupy.main.compute_objective_function",
    "مكتبة_مين_كومبوت_يرورس": "femupy.main.compute_errors",
    "مكتبة_مين_كونفيدينك_ماتريكس": "femupy.main.confidence_matrix",
    "مكتبة_مين_ميسوريمينت": "femupy.main.Measurement",
    "مكتبة_مين_ميسوريمينت_اوتو_MAC": "femupy.main.Measurement.AutoMAC",
    "مكتبة_مين_ميسوريمينت_بلوت_اوتو_MAC": "femupy.main.Measurement.plot_AutoMAC",
    "مكتبة_مين_نورماليز_اند_فليب_يجينفيكتورس": "femupy.main.normalize_and_flip_eigenvectors",
    "مكتبة_مين_نورماليز_يجينفيكتورس": "femupy.main.normalize_eigenvectors",
    "مكتبة_مين_وبتيميساتيون_سيرتش": "femupy.main.OptimisationSearch",
    "مكتبة_مين_وبتيميساتيون_سيرتش_بلوت_باراميتير_سكاتير": "femupy.main.OptimisationSearch.plot_parameter_scatter",
    "مكتبة_مين_وبتيميساتيون_سيرتش_بلوت_باراميتير_يفولوتيون": "femupy.main.OptimisationSearch.plot_parameter_evolution",
    "مكتبة_مين_وبتيميساتيون_سيرتش_بلوت_باريتو_فرونت": "femupy.main.OptimisationSearch.plot_pareto_front",
    "مكتبة_مين_وبتيميساتيون_سيرتش_بلوت_كونفيرجينك": "femupy.main.OptimisationSearch.plot_convergence",
    "مكتبة_مين_وبتيميساتيون_سيرتش_شغّل": "femupy.main.OptimisationSearch.run",
}

FEMUPY_CONSTS = {
}

IMPORT_MODULES = ['femupy', 'femupy.main']
IMPORT_CHECK = r"(?<![\w.])(?:femupy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FEMUPY_HELP = [
    "# femupy - مكتبة femupy للغة APL",
]

_FEMUPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _femupy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FEMUPY_CONSTS:
        return FEMUPY_CONSTS[word]
    if word in FEMUPY_FUNCS:
        return FEMUPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FEMUPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FEMUPY_TOKEN.sub(_femupy_replace, text)
