"""مولّد تلقائياً — مكتبة seekpath لـ APL.

مكتبة seekpath للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية seekpath، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEEKPATH_FUNCS = {
    "سيكباث_بريلاوينزون_بريلاوينزون_BZ": "seekpath.brillouinzone.brillouinzone.BZ",
    "سيكباث_بريلاوينزون_بريلاوينزون_BZ_هل_ينسيد_بز": "seekpath.brillouinzone.brillouinzone.BZ.is_inside_bz",
    "سيكباث_بريلاوينزون_بريلاوينزون_جلب_BZ": "seekpath.brillouinzone.brillouinzone.get_BZ",
    "سيكباث_جيتباثس_جلب_مسار": "seekpath.getpaths.get_path",
    "سيكباث_جيتباثس_جلب_مسار_وريج_سيل": "seekpath.getpaths.get_path_orig_cell",
    "سيكباث_جيتباثس_جلب_يكسبليسيت_فروم_يمبليسيت": "seekpath.getpaths.get_explicit_from_implicit",
    "سيكباث_جيتباثس_جلب_يكسبليسيت_ك_مسار": "seekpath.getpaths.get_explicit_k_path",
    "سيكباث_جيتباثس_جلب_يكسبليسيت_ك_مسار_وريج_سيل": "seekpath.getpaths.get_explicit_k_path_orig_cell",
    "سيكباث_سوبيرسيل_وارنينج": "seekpath.SupercellWarning",
    "سيكباث_هبكوت_تولس_تشيك_سبجليب_فيرسيون": "seekpath.hpkot.tools.check_spglib_version",
    "سيكباث_هبكوت_تولس_جلب_دوت_اكسيس_داتاسيت": "seekpath.hpkot.tools.get_dot_access_dataset",
    "سيكباث_هبكوت_تولس_جلب_ريسيبروكال_سيل_روس": "seekpath.hpkot.tools.get_reciprocal_cell_rows",
    "سيكباث_هبكوت_تولس_جلب_ريل_سيل_فروم_ريسيبروكال_روس": "seekpath.hpkot.tools.get_real_cell_from_reciprocal_rows",
    "سيكباث_هبكوت_تولس_جلب_سيل_بارامس": "seekpath.hpkot.tools.get_cell_params",
    "سيكباث_هبكوت_تولس_جلب_مسار_بيانات": "seekpath.hpkot.tools.get_path_data",
    "سيكباث_هبكوت_تولس_مدّد_كبارام": "seekpath.hpkot.tools.extend_kparam",
    "سيكباث_هبكوت_تولس_يفال_يكسبر": "seekpath.hpkot.tools.eval_expr",
    "سيكباث_هبكوت_تولس_يفال_يكسبر_سيمبل": "seekpath.hpkot.tools.eval_expr_simple",
    "سيكباث_هبكوت_جلب_مسار": "seekpath.hpkot.get_path",
    "سيكباث_هبكوت_سبج_مابينج_بجنوم_فروم_بجينت": "seekpath.hpkot.spg_mapping.pgnum_from_pgint",
    "سيكباث_هبكوت_سبج_مابينج_بوينتجراوب_يملك_ينفيرسيون": "seekpath.hpkot.spg_mapping.pointgroup_has_inversion",
    "سيكباث_هبكوت_سبج_مابينج_جلب_P_ماتريكس": "seekpath.hpkot.spg_mapping.get_P_matrix",
    "سيكباث_هبكوت_سبج_مابينج_جلب_بريميتيف": "seekpath.hpkot.spg_mapping.get_primitive",
    "سيكباث_هبكوت_سبج_مابينج_جلب_سبجراوب_بيانات": "seekpath.hpkot.spg_mapping.get_spgroup_data",
    "سيكباث_هبكوت_سبج_مابينج_جلب_سبجراوب_بيانات_ريلتيم": "seekpath.hpkot.spg_mapping.get_spgroup_data_realtime",
    "سيكباث_هبكوت_سبج_مابينج_جلب_كريستال_فاميلي": "seekpath.hpkot.spg_mapping.get_crystal_family",
    "سيكباث_هبكوت_سيميتري_ديتيكتيون_خطأ": "seekpath.hpkot.SymmetryDetectionError",
    "سيكباث_هبكوت_يدج_كاس_وارنينج": "seekpath.hpkot.EdgeCaseWarning",
}

SEEKPATH_CONSTS = {
}

IMPORT_MODULES = ['seekpath', 'seekpath.brillouinzone.brillouinzone', 'seekpath.getpaths', 'seekpath.hpkot', 'seekpath.hpkot.spg_mapping', 'seekpath.hpkot.tools']
IMPORT_CHECK = r"(?<![\w.])(?:seekpath)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEEKPATH_HELP = [
    "# seekpath - مكتبة seekpath للغة APL",
]

_SEEKPATH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _seekpath_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEEKPATH_CONSTS:
        return SEEKPATH_CONSTS[word]
    if word in SEEKPATH_FUNCS:
        return SEEKPATH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEEKPATH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEEKPATH_TOKEN.sub(_seekpath_replace, text)
