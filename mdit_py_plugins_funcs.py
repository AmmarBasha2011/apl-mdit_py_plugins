"""مولّد تلقائياً — مكتبة mdit_py_plugins لـ APL.

مكتبة mdit_py_plugins للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mdit_py_plugins، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MDIT_PY_PLUGINS_FUNCS = {
    "مديت_بي_بلوجينس_اترس_بارس_بارس": "mdit_py_plugins.attrs.parse.parse",
    "مديت_بي_بلوجينس_اترس_بارس_بارس_خطأ": "mdit_py_plugins.attrs.parse.ParseError",
    "مديت_بي_بلوجينس_اترس_بارس_توكين_حالة": "mdit_py_plugins.attrs.parse.TokenState",
    "مديت_بي_بلوجينس_اترس_بارس_توكين_حالة_ألحق": "mdit_py_plugins.attrs.parse.TokenState.append",
    "مديت_بي_بلوجينس_اترس_بارس_توكين_حالة_ضبط_بدء": "mdit_py_plugins.attrs.parse.TokenState.set_start",
    "مديت_بي_بلوجينس_اترس_بارس_توكين_حالة_كومبيل": "mdit_py_plugins.attrs.parse.TokenState.compile",
    "مديت_بي_بلوجينس_اترس_بارس_حالة": "mdit_py_plugins.attrs.parse.State",
    "مديت_بي_بلوجينس_اترس_بارس_هاندل_بدء": "mdit_py_plugins.attrs.parse.handle_start",
    "مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج": "mdit_py_plugins.attrs.parse.handle_scanning",
    "مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج_بار_قيمة": "mdit_py_plugins.attrs.parse.handle_scanning_bare_value",
    "مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج_قيمة": "mdit_py_plugins.attrs.parse.handle_scanning_value",
    "مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج_كلاس": "mdit_py_plugins.attrs.parse.handle_scanning_class",
    "مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج_كوتيد_قيمة": "mdit_py_plugins.attrs.parse.handle_scanning_quoted_value",
    "مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج_كومينت": "mdit_py_plugins.attrs.parse.handle_scanning_comment",
    "مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج_مفتاح": "mdit_py_plugins.attrs.parse.handle_scanning_key",
    "مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج_يد": "mdit_py_plugins.attrs.parse.handle_scanning_id",
    "مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج_يسكابيد": "mdit_py_plugins.attrs.parse.handle_scanning_escaped",
    "مديت_بي_بلوجينس_اترس_فهرس_اترس_بلوجين": "mdit_py_plugins.attrs.index.attrs_plugin",
    "مديت_بي_بلوجينس_اترس_فهرس_اترس_بلوك_بلوجين": "mdit_py_plugins.attrs.index.attrs_block_plugin",
    "مديت_بي_بلوجينس_ادمون_فهرس_ادمون_بلوجين": "mdit_py_plugins.admon.index.admon_plugin",
    "مديت_بي_بلوجينس_ادمون_فهرس_ادمونيتيون": "mdit_py_plugins.admon.index.admonition",
    "مديت_بي_بلوجينس_امسماث_امسماث_بلوجين": "mdit_py_plugins.amsmath.amsmath_plugin",
    "مديت_بي_بلوجينس_امسماث_امسماث_بلوك": "mdit_py_plugins.amsmath.amsmath_block",
    "مديت_بي_بلوجينس_انتشورس_فهرس_انتشورس_بلوجين": "mdit_py_plugins.anchors.index.anchors_plugin",
    "مديت_بي_بلوجينس_انتشورس_فهرس_سلوجيفي": "mdit_py_plugins.anchors.index.slugify",
    "مديت_بي_بلوجينس_انتشورس_فهرس_فريد_سلوج": "mdit_py_plugins.anchors.index.unique_slug",
    "مديت_بي_بلوجينس_تاسكليستس_تاسكليستس_بلوجين": "mdit_py_plugins.tasklists.tasklists_plugin",
    "مديت_بي_بلوجينس_تيكسماث_فهرس_ابلي_رول": "mdit_py_plugins.texmath.index.applyRule",
    "مديت_بي_بلوجينس_تيكسماث_فهرس_تيكسماث_بلوجين": "mdit_py_plugins.texmath.index.texmath_plugin",
    "مديت_بي_بلوجينس_تيكسماث_فهرس_دولار_بر": "mdit_py_plugins.texmath.index.dollar_pre",
    "مديت_بي_بلوجينس_تيكسماث_فهرس_دولار_بوست": "mdit_py_plugins.texmath.index.dollar_post",
    "مديت_بي_بلوجينس_تيكسماث_فهرس_رول_قاموس_نوع": "mdit_py_plugins.texmath.index.RuleDictType",
    "مديت_بي_بلوجينس_تيكسماث_فهرس_ريندير": "mdit_py_plugins.texmath.index.render",
    "مديت_بي_بلوجينس_تيكسماث_فهرس_ماك_بلوك_فونك": "mdit_py_plugins.texmath.index.make_block_func",
    "مديت_بي_بلوجينس_تيكسماث_فهرس_ماك_ينلين_فونك": "mdit_py_plugins.texmath.index.make_inline_func",
    "مديت_بي_بلوجينس_جفم_اوتولينك_فهرس_جفم_اوتولينك_بلوجين": "mdit_py_plugins.gfm_autolink.index.gfm_autolink_plugin",
    "مديت_بي_بلوجينس_جفم_جفم_بلوجين": "mdit_py_plugins.gfm.gfm_plugin",
    "مديت_بي_بلوجينس_دولارماث_فهرس_دولارماث_بلوجين": "mdit_py_plugins.dollarmath.index.dollarmath_plugin",
    "مديت_بي_بلوجينس_دولارماث_فهرس_ماث_بلوك_دولار": "mdit_py_plugins.dollarmath.index.math_block_dollar",
    "مديت_بي_بلوجينس_دولارماث_فهرس_ماث_ينلين_دولار": "mdit_py_plugins.dollarmath.index.math_inline_dollar",
    "مديت_بي_بلوجينس_دولارماث_فهرس_هل_يسكابيد": "mdit_py_plugins.dollarmath.index.is_escaped",
    "مديت_بي_بلوجينس_ديفليست_فهرس_ديفليست_بلوجين": "mdit_py_plugins.deflist.index.deflist_plugin",
    "مديت_بي_بلوجينس_سوبستيتوتيون_سوبستيتوتيون_بلوجين": "mdit_py_plugins.substitution.substitution_plugin",
    "مديت_بي_بلوجينس_سوبسكريبت_توكينيز": "mdit_py_plugins.subscript.tokenize",
    "مديت_بي_بلوجينس_سوبسكريبت_سوب_أغلق": "mdit_py_plugins.subscript.sub_close",
    "مديت_بي_بلوجينس_سوبسكريبت_سوب_افتح": "mdit_py_plugins.subscript.sub_open",
    "مديت_بي_بلوجينس_سوبسكريبت_سوب_بلوجين": "mdit_py_plugins.subscript.sub_plugin",
    "مديت_بي_بلوجينس_سوبيرسكريبت_فهرس_سوبيرسكريبت_بلوجين": "mdit_py_plugins.superscript.index.superscript_plugin",
    "مديت_بي_بلوجينس_سيكتيون_ريف_فهرس_ريندير_سيكتيون_ريف": "mdit_py_plugins.section_ref.index.render_section_ref",
    "مديت_بي_بلوجينس_سيكتيون_ريف_فهرس_سيكتيون_ريف_بلوجين": "mdit_py_plugins.section_ref.index.section_ref_plugin",
    "مديت_بي_بلوجينس_فرونت_ماتير_فهرس_فرونت_ماتير_بلوجين": "mdit_py_plugins.front_matter.index.front_matter_plugin",
    "مديت_بي_بلوجينس_فوتنوت_فهرس_ريندير_فوتنوت_أغلق": "mdit_py_plugins.footnote.index.render_footnote_close",
    "مديت_بي_بلوجينس_فوتنوت_فهرس_ريندير_فوتنوت_افتح": "mdit_py_plugins.footnote.index.render_footnote_open",
    "مديت_بي_بلوجينس_فوتنوت_فهرس_ريندير_فوتنوت_انتشور": "mdit_py_plugins.footnote.index.render_footnote_anchor",
    "مديت_بي_بلوجينس_فوتنوت_فهرس_ريندير_فوتنوت_انتشور_اسم": "mdit_py_plugins.footnote.index.render_footnote_anchor_name",
    "مديت_بي_بلوجينس_فوتنوت_فهرس_ريندير_فوتنوت_بلوك_أغلق": "mdit_py_plugins.footnote.index.render_footnote_block_close",
    "مديت_بي_بلوجينس_فوتنوت_فهرس_ريندير_فوتنوت_بلوك_افتح": "mdit_py_plugins.footnote.index.render_footnote_block_open",
    "مديت_بي_بلوجينس_فوتنوت_فهرس_ريندير_فوتنوت_ريف": "mdit_py_plugins.footnote.index.render_footnote_ref",
    "مديت_بي_بلوجينس_فوتنوت_فهرس_ريندير_فوتنوت_كابتيون": "mdit_py_plugins.footnote.index.render_footnote_caption",
    "مديت_بي_بلوجينس_فوتنوت_فهرس_فوتنوت_بلوجين": "mdit_py_plugins.footnote.index.footnote_plugin",
    "مديت_بي_بلوجينس_فوتنوت_فهرس_فوتنوت_ديف": "mdit_py_plugins.footnote.index.footnote_def",
    "مديت_بي_بلوجينس_فوتنوت_فهرس_فوتنوت_ذيل": "mdit_py_plugins.footnote.index.footnote_tail",
    "مديت_بي_بلوجينس_فوتنوت_فهرس_فوتنوت_ريف": "mdit_py_plugins.footnote.index.footnote_ref",
    "مديت_بي_بلوجينس_فوتنوت_فهرس_فوتنوت_ينلين": "mdit_py_plugins.footnote.index.footnote_inline",
    "مديت_بي_بلوجينس_فيلد_قائمة_بارس_اسم_ماركير": "mdit_py_plugins.field_list.parseNameMarker",
    "مديت_بي_بلوجينس_فيلد_قائمة_تيمب_حالة_تشانجيس": "mdit_py_plugins.field_list.temp_state_changes",
    "مديت_بي_بلوجينس_فيلد_قائمة_ضبط_بارينت_نوع": "mdit_py_plugins.field_list.set_parent_type",
    "مديت_بي_بلوجينس_فيلد_قائمة_فيلدليست_بلوجين": "mdit_py_plugins.field_list.fieldlist_plugin",
    "مديت_بي_بلوجينس_كولون_فينك_كولون_فينك_بلوجين": "mdit_py_plugins.colon_fence.colon_fence_plugin",
    "مديت_بي_بلوجينس_كونتينير_فهرس_كونتينير_بلوجين": "mdit_py_plugins.container.index.container_plugin",
    "مديت_بي_بلوجينس_ميست_بلوكس_فهرس_بلوك_بريك": "mdit_py_plugins.myst_blocks.index.block_break",
    "مديت_بي_بلوجينس_ميست_بلوكس_فهرس_تارجيت": "mdit_py_plugins.myst_blocks.index.target",
    "مديت_بي_بلوجينس_ميست_بلوكس_فهرس_ريندير_ميست_تارجيت": "mdit_py_plugins.myst_blocks.index.render_myst_target",
    "مديت_بي_بلوجينس_ميست_بلوكس_فهرس_ريندير_ميست_سطر_كومينت": "mdit_py_plugins.myst_blocks.index.render_myst_line_comment",
    "مديت_بي_بلوجينس_ميست_بلوكس_فهرس_سطر_كومينت": "mdit_py_plugins.myst_blocks.index.line_comment",
    "مديت_بي_بلوجينس_ميست_بلوكس_فهرس_ميست_بلوك_بلوجين": "mdit_py_plugins.myst_blocks.index.myst_block_plugin",
    "مديت_بي_بلوجينس_ميست_رول_فهرس_ريندير_ميست_رول": "mdit_py_plugins.myst_role.index.render_myst_role",
    "مديت_بي_بلوجينس_ميست_رول_فهرس_ميست_رول": "mdit_py_plugins.myst_role.index.myst_role",
    "مديت_بي_بلوجينس_ميست_رول_فهرس_ميست_رول_بلوجين": "mdit_py_plugins.myst_role.index.myst_role_plugin",
    "مديت_بي_بلوجينس_وتيلس_هل_كود_بلوك": "mdit_py_plugins.utils.is_code_block",
    "مديت_بي_بلوجينس_وردكاونت_باسيك_عدد": "mdit_py_plugins.wordcount.basic_count",
    "مديت_بي_بلوجينس_وردكاونت_وردكاونت_بلوجين": "mdit_py_plugins.wordcount.wordcount_plugin",
}

MDIT_PY_PLUGINS_CONSTS = {
    "مديت_بي_بلوجينس_ادمون_فهرس_MAX_ماركير_LEN": "mdit_py_plugins.admon.index.MAX_MARKER_LEN",
    "مديت_بي_بلوجينس_ادمون_فهرس_TYPE_تشيكينج": "mdit_py_plugins.admon.index.TYPE_CHECKING",
    "مديت_بي_بلوجينس_ادمون_فهرس_ماركير_LEN": "mdit_py_plugins.admon.index.MARKER_LEN",
    "مديت_بي_بلوجينس_امسماث_RE_OPEN": "mdit_py_plugins.amsmath.RE_OPEN",
    "مديت_بي_بلوجينس_امسماث_TYPE_تشيكينج": "mdit_py_plugins.amsmath.TYPE_CHECKING",
    "مديت_بي_بلوجينس_تيكسماث_فهرس_TYPE_تشيكينج": "mdit_py_plugins.texmath.index.TYPE_CHECKING",
    "مديت_بي_بلوجينس_دولارماث_فهرس_TYPE_تشيكينج": "mdit_py_plugins.dollarmath.index.TYPE_CHECKING",
    "مديت_بي_بلوجينس_سوبسكريبت_TILDE_CHAR": "mdit_py_plugins.subscript.TILDE_CHAR",
    "مديت_بي_بلوجينس_سيكتيون_ريف_فهرس_TYPE_تشيكينج": "mdit_py_plugins.section_ref.index.TYPE_CHECKING",
    "مديت_بي_بلوجينس_فوتنوت_فهرس_TYPE_تشيكينج": "mdit_py_plugins.footnote.index.TYPE_CHECKING",
    "مديت_بي_بلوجينس_كولون_فينك_TYPE_تشيكينج": "mdit_py_plugins.colon_fence.TYPE_CHECKING",
    "مديت_بي_بلوجينس_كونتينير_فهرس_TYPE_تشيكينج": "mdit_py_plugins.container.index.TYPE_CHECKING",
    "مديت_بي_بلوجينس_ميست_بلوكس_فهرس_TYPE_تشيكينج": "mdit_py_plugins.myst_blocks.index.TYPE_CHECKING",
    "مديت_بي_بلوجينس_ميست_رول_فهرس_TYPE_تشيكينج": "mdit_py_plugins.myst_role.index.TYPE_CHECKING",
}

IMPORT_MODULES = ['mdit_py_plugins', 'mdit_py_plugins.admon.index', 'mdit_py_plugins.amsmath', 'mdit_py_plugins.anchors.index', 'mdit_py_plugins.attrs.index', 'mdit_py_plugins.attrs.parse', 'mdit_py_plugins.colon_fence', 'mdit_py_plugins.container.index', 'mdit_py_plugins.deflist.index', 'mdit_py_plugins.dollarmath.index', 'mdit_py_plugins.field_list', 'mdit_py_plugins.footnote.index', 'mdit_py_plugins.front_matter.index', 'mdit_py_plugins.gfm', 'mdit_py_plugins.gfm_autolink.index', 'mdit_py_plugins.myst_blocks.index', 'mdit_py_plugins.myst_role.index', 'mdit_py_plugins.section_ref.index', 'mdit_py_plugins.subscript', 'mdit_py_plugins.substitution', 'mdit_py_plugins.superscript.index', 'mdit_py_plugins.tasklists', 'mdit_py_plugins.texmath.index', 'mdit_py_plugins.utils', 'mdit_py_plugins.wordcount']
IMPORT_CHECK = r"(?<![\w.])(?:mdit_py_plugins)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MDIT_PY_PLUGINS_HELP = [
    "# mdit_py_plugins - مكتبة mdit_py_plugins للغة APL",
]

_MDIT_PY_PLUGINS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mdit_py_plugins_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MDIT_PY_PLUGINS_CONSTS:
        return MDIT_PY_PLUGINS_CONSTS[word]
    if word in MDIT_PY_PLUGINS_FUNCS:
        return MDIT_PY_PLUGINS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MDIT_PY_PLUGINS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MDIT_PY_PLUGINS_TOKEN.sub(_mdit_py_plugins_replace, text)
