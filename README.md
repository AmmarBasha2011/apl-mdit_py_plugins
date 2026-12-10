# مكتبة mdit_py_plugins للغة APL

مكتبة mdit_py_plugins للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mdit_py_plugins`.

## التثبيت

```
عمار مكتبة تحميل mdit_py_plugins
```

أو من داخل مشروعك:

```apl
استورد mdit_py_plugins
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mdit_py_plugins`، فلازم تكون متسطبة:

```
pip install mdit-py-plugins
```

## الكلمات اللي بتضيفها

**96 عنصراً عربياً** (الدوال: 82، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مديت_بي_بلوجينس_اترس_بارس_بارس` | `mdit_py_plugins.attrs.parse.parse` | دالة |
| `مديت_بي_بلوجينس_اترس_بارس_بارس_خطأ` | `mdit_py_plugins.attrs.parse.ParseError` | دالة |
| `مديت_بي_بلوجينس_اترس_بارس_توكين_حالة` | `mdit_py_plugins.attrs.parse.TokenState` | دالة |
| `مديت_بي_بلوجينس_اترس_بارس_توكين_حالة_ألحق` | `mdit_py_plugins.attrs.parse.TokenState.append` | دالة |
| `مديت_بي_بلوجينس_اترس_بارس_توكين_حالة_ضبط_بدء` | `mdit_py_plugins.attrs.parse.TokenState.set_start` | دالة |
| `مديت_بي_بلوجينس_اترس_بارس_توكين_حالة_كومبيل` | `mdit_py_plugins.attrs.parse.TokenState.compile` | دالة |
| `مديت_بي_بلوجينس_اترس_بارس_حالة` | `mdit_py_plugins.attrs.parse.State` | دالة |
| `مديت_بي_بلوجينس_اترس_بارس_هاندل_بدء` | `mdit_py_plugins.attrs.parse.handle_start` | دالة |
| `مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج` | `mdit_py_plugins.attrs.parse.handle_scanning` | دالة |
| `مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج_بار_قيمة` | `mdit_py_plugins.attrs.parse.handle_scanning_bare_value` | دالة |
| `مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج_قيمة` | `mdit_py_plugins.attrs.parse.handle_scanning_value` | دالة |
| `مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج_كلاس` | `mdit_py_plugins.attrs.parse.handle_scanning_class` | دالة |
| `مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج_كوتيد_قيمة` | `mdit_py_plugins.attrs.parse.handle_scanning_quoted_value` | دالة |
| `مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج_كومينت` | `mdit_py_plugins.attrs.parse.handle_scanning_comment` | دالة |
| `مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج_مفتاح` | `mdit_py_plugins.attrs.parse.handle_scanning_key` | دالة |
| `مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج_يد` | `mdit_py_plugins.attrs.parse.handle_scanning_id` | دالة |
| `مديت_بي_بلوجينس_اترس_بارس_هاندل_سكانينج_يسكابيد` | `mdit_py_plugins.attrs.parse.handle_scanning_escaped` | دالة |
| `مديت_بي_بلوجينس_اترس_فهرس_اترس_بلوجين` | `mdit_py_plugins.attrs.index.attrs_plugin` | دالة |
| `مديت_بي_بلوجينس_اترس_فهرس_اترس_بلوك_بلوجين` | `mdit_py_plugins.attrs.index.attrs_block_plugin` | دالة |
| `مديت_بي_بلوجينس_ادمون_فهرس_ادمون_بلوجين` | `mdit_py_plugins.admon.index.admon_plugin` | دالة |
| `مديت_بي_بلوجينس_ادمون_فهرس_ادمونيتيون` | `mdit_py_plugins.admon.index.admonition` | دالة |
| `مديت_بي_بلوجينس_امسماث_امسماث_بلوجين` | `mdit_py_plugins.amsmath.amsmath_plugin` | دالة |
| `مديت_بي_بلوجينس_امسماث_امسماث_بلوك` | `mdit_py_plugins.amsmath.amsmath_block` | دالة |
| `مديت_بي_بلوجينس_انتشورس_فهرس_انتشورس_بلوجين` | `mdit_py_plugins.anchors.index.anchors_plugin` | دالة |
| `مديت_بي_بلوجينس_انتشورس_فهرس_سلوجيفي` | `mdit_py_plugins.anchors.index.slugify` | دالة |
| `مديت_بي_بلوجينس_انتشورس_فهرس_فريد_سلوج` | `mdit_py_plugins.anchors.index.unique_slug` | دالة |
| `مديت_بي_بلوجينس_تاسكليستس_تاسكليستس_بلوجين` | `mdit_py_plugins.tasklists.tasklists_plugin` | دالة |
| `مديت_بي_بلوجينس_تيكسماث_فهرس_ابلي_رول` | `mdit_py_plugins.texmath.index.applyRule` | دالة |
| `مديت_بي_بلوجينس_تيكسماث_فهرس_تيكسماث_بلوجين` | `mdit_py_plugins.texmath.index.texmath_plugin` | دالة |
| `مديت_بي_بلوجينس_تيكسماث_فهرس_دولار_بر` | `mdit_py_plugins.texmath.index.dollar_pre` | دالة |
| `مديت_بي_بلوجينس_تيكسماث_فهرس_دولار_بوست` | `mdit_py_plugins.texmath.index.dollar_post` | دالة |
| `مديت_بي_بلوجينس_تيكسماث_فهرس_رول_قاموس_نوع` | `mdit_py_plugins.texmath.index.RuleDictType` | دالة |
| `مديت_بي_بلوجينس_تيكسماث_فهرس_ريندير` | `mdit_py_plugins.texmath.index.render` | دالة |
| `مديت_بي_بلوجينس_تيكسماث_فهرس_ماك_بلوك_فونك` | `mdit_py_plugins.texmath.index.make_block_func` | دالة |
| `مديت_بي_بلوجينس_تيكسماث_فهرس_ماك_ينلين_فونك` | `mdit_py_plugins.texmath.index.make_inline_func` | دالة |
| `مديت_بي_بلوجينس_جفم_اوتولينك_فهرس_جفم_اوتولينك_بلوجين` | `mdit_py_plugins.gfm_autolink.index.gfm_autolink_plugin` | دالة |
| `مديت_بي_بلوجينس_جفم_جفم_بلوجين` | `mdit_py_plugins.gfm.gfm_plugin` | دالة |
| `مديت_بي_بلوجينس_دولارماث_فهرس_دولارماث_بلوجين` | `mdit_py_plugins.dollarmath.index.dollarmath_plugin` | دالة |
| `مديت_بي_بلوجينس_دولارماث_فهرس_ماث_بلوك_دولار` | `mdit_py_plugins.dollarmath.index.math_block_dollar` | دالة |
| `مديت_بي_بلوجينس_دولارماث_فهرس_ماث_ينلين_دولار` | `mdit_py_plugins.dollarmath.index.math_inline_dollar` | دالة |
| `مديت_بي_بلوجينس_دولارماث_فهرس_هل_يسكابيد` | `mdit_py_plugins.dollarmath.index.is_escaped` | دالة |
| `مديت_بي_بلوجينس_ديفليست_فهرس_ديفليست_بلوجين` | `mdit_py_plugins.deflist.index.deflist_plugin` | دالة |
| `مديت_بي_بلوجينس_سوبستيتوتيون_سوبستيتوتيون_بلوجين` | `mdit_py_plugins.substitution.substitution_plugin` | دالة |
| `مديت_بي_بلوجينس_سوبسكريبت_توكينيز` | `mdit_py_plugins.subscript.tokenize` | دالة |
| `مديت_بي_بلوجينس_سوبسكريبت_سوب_أغلق` | `mdit_py_plugins.subscript.sub_close` | دالة |
| `مديت_بي_بلوجينس_سوبسكريبت_سوب_افتح` | `mdit_py_plugins.subscript.sub_open` | دالة |
| `مديت_بي_بلوجينس_سوبسكريبت_سوب_بلوجين` | `mdit_py_plugins.subscript.sub_plugin` | دالة |
| `مديت_بي_بلوجينس_سوبيرسكريبت_فهرس_سوبيرسكريبت_بلوجين` | `mdit_py_plugins.superscript.index.superscript_plugin` | دالة |
| `مديت_بي_بلوجينس_سيكتيون_ريف_فهرس_ريندير_سيكتيون_ريف` | `mdit_py_plugins.section_ref.index.render_section_ref` | دالة |
| `مديت_بي_بلوجينس_سيكتيون_ريف_فهرس_سيكتيون_ريف_بلوجين` | `mdit_py_plugins.section_ref.index.section_ref_plugin` | دالة |
| `مديت_بي_بلوجينس_فرونت_ماتير_فهرس_فرونت_ماتير_بلوجين` | `mdit_py_plugins.front_matter.index.front_matter_plugin` | دالة |
| `مديت_بي_بلوجينس_فوتنوت_فهرس_ريندير_فوتنوت_أغلق` | `mdit_py_plugins.footnote.index.render_footnote_close` | دالة |
| `مديت_بي_بلوجينس_فوتنوت_فهرس_ريندير_فوتنوت_افتح` | `mdit_py_plugins.footnote.index.render_footnote_open` | دالة |
| `مديت_بي_بلوجينس_فوتنوت_فهرس_ريندير_فوتنوت_انتشور` | `mdit_py_plugins.footnote.index.render_footnote_anchor` | دالة |
| `مديت_بي_بلوجينس_فوتنوت_فهرس_ريندير_فوتنوت_انتشور_اسم` | `mdit_py_plugins.footnote.index.render_footnote_anchor_name` | دالة |
| `مديت_بي_بلوجينس_فوتنوت_فهرس_ريندير_فوتنوت_بلوك_أغلق` | `mdit_py_plugins.footnote.index.render_footnote_block_close` | دالة |
| `مديت_بي_بلوجينس_فوتنوت_فهرس_ريندير_فوتنوت_بلوك_افتح` | `mdit_py_plugins.footnote.index.render_footnote_block_open` | دالة |
| `مديت_بي_بلوجينس_فوتنوت_فهرس_ريندير_فوتنوت_ريف` | `mdit_py_plugins.footnote.index.render_footnote_ref` | دالة |
| `مديت_بي_بلوجينس_فوتنوت_فهرس_ريندير_فوتنوت_كابتيون` | `mdit_py_plugins.footnote.index.render_footnote_caption` | دالة |
| `مديت_بي_بلوجينس_فوتنوت_فهرس_فوتنوت_بلوجين` | `mdit_py_plugins.footnote.index.footnote_plugin` | دالة |
| `مديت_بي_بلوجينس_فوتنوت_فهرس_فوتنوت_ديف` | `mdit_py_plugins.footnote.index.footnote_def` | دالة |
| `مديت_بي_بلوجينس_فوتنوت_فهرس_فوتنوت_ذيل` | `mdit_py_plugins.footnote.index.footnote_tail` | دالة |
| `مديت_بي_بلوجينس_فوتنوت_فهرس_فوتنوت_ريف` | `mdit_py_plugins.footnote.index.footnote_ref` | دالة |
| `مديت_بي_بلوجينس_فوتنوت_فهرس_فوتنوت_ينلين` | `mdit_py_plugins.footnote.index.footnote_inline` | دالة |
| `مديت_بي_بلوجينس_فيلد_قائمة_بارس_اسم_ماركير` | `mdit_py_plugins.field_list.parseNameMarker` | دالة |
| `مديت_بي_بلوجينس_فيلد_قائمة_تيمب_حالة_تشانجيس` | `mdit_py_plugins.field_list.temp_state_changes` | دالة |
| `مديت_بي_بلوجينس_فيلد_قائمة_ضبط_بارينت_نوع` | `mdit_py_plugins.field_list.set_parent_type` | دالة |
| `مديت_بي_بلوجينس_فيلد_قائمة_فيلدليست_بلوجين` | `mdit_py_plugins.field_list.fieldlist_plugin` | دالة |
| `مديت_بي_بلوجينس_كولون_فينك_كولون_فينك_بلوجين` | `mdit_py_plugins.colon_fence.colon_fence_plugin` | دالة |
| `مديت_بي_بلوجينس_كونتينير_فهرس_كونتينير_بلوجين` | `mdit_py_plugins.container.index.container_plugin` | دالة |
| `مديت_بي_بلوجينس_ميست_بلوكس_فهرس_بلوك_بريك` | `mdit_py_plugins.myst_blocks.index.block_break` | دالة |
| `مديت_بي_بلوجينس_ميست_بلوكس_فهرس_تارجيت` | `mdit_py_plugins.myst_blocks.index.target` | دالة |
| `مديت_بي_بلوجينس_ميست_بلوكس_فهرس_ريندير_ميست_تارجيت` | `mdit_py_plugins.myst_blocks.index.render_myst_target` | دالة |
| `مديت_بي_بلوجينس_ميست_بلوكس_فهرس_ريندير_ميست_سطر_كومينت` | `mdit_py_plugins.myst_blocks.index.render_myst_line_comment` | دالة |
| `مديت_بي_بلوجينس_ميست_بلوكس_فهرس_سطر_كومينت` | `mdit_py_plugins.myst_blocks.index.line_comment` | دالة |
| `مديت_بي_بلوجينس_ميست_بلوكس_فهرس_ميست_بلوك_بلوجين` | `mdit_py_plugins.myst_blocks.index.myst_block_plugin` | دالة |
| `مديت_بي_بلوجينس_ميست_رول_فهرس_ريندير_ميست_رول` | `mdit_py_plugins.myst_role.index.render_myst_role` | دالة |
| `مديت_بي_بلوجينس_ميست_رول_فهرس_ميست_رول` | `mdit_py_plugins.myst_role.index.myst_role` | دالة |
| `مديت_بي_بلوجينس_ميست_رول_فهرس_ميست_رول_بلوجين` | `mdit_py_plugins.myst_role.index.myst_role_plugin` | دالة |
| `مديت_بي_بلوجينس_وتيلس_هل_كود_بلوك` | `mdit_py_plugins.utils.is_code_block` | دالة |
| `مديت_بي_بلوجينس_وردكاونت_باسيك_عدد` | `mdit_py_plugins.wordcount.basic_count` | دالة |
| `مديت_بي_بلوجينس_وردكاونت_وردكاونت_بلوجين` | `mdit_py_plugins.wordcount.wordcount_plugin` | دالة |
| `مديت_بي_بلوجينس_ادمون_فهرس_MAX_ماركير_LEN` | `mdit_py_plugins.admon.index.MAX_MARKER_LEN` | ثابت |
| `مديت_بي_بلوجينس_ادمون_فهرس_TYPE_تشيكينج` | `mdit_py_plugins.admon.index.TYPE_CHECKING` | ثابت |
| `مديت_بي_بلوجينس_ادمون_فهرس_ماركير_LEN` | `mdit_py_plugins.admon.index.MARKER_LEN` | ثابت |
| `مديت_بي_بلوجينس_امسماث_RE_OPEN` | `mdit_py_plugins.amsmath.RE_OPEN` | ثابت |
| `مديت_بي_بلوجينس_امسماث_TYPE_تشيكينج` | `mdit_py_plugins.amsmath.TYPE_CHECKING` | ثابت |
| `مديت_بي_بلوجينس_تيكسماث_فهرس_TYPE_تشيكينج` | `mdit_py_plugins.texmath.index.TYPE_CHECKING` | ثابت |
| `مديت_بي_بلوجينس_دولارماث_فهرس_TYPE_تشيكينج` | `mdit_py_plugins.dollarmath.index.TYPE_CHECKING` | ثابت |
| `مديت_بي_بلوجينس_سوبسكريبت_TILDE_CHAR` | `mdit_py_plugins.subscript.TILDE_CHAR` | ثابت |
| `مديت_بي_بلوجينس_سيكتيون_ريف_فهرس_TYPE_تشيكينج` | `mdit_py_plugins.section_ref.index.TYPE_CHECKING` | ثابت |
| `مديت_بي_بلوجينس_فوتنوت_فهرس_TYPE_تشيكينج` | `mdit_py_plugins.footnote.index.TYPE_CHECKING` | ثابت |
| `مديت_بي_بلوجينس_كولون_فينك_TYPE_تشيكينج` | `mdit_py_plugins.colon_fence.TYPE_CHECKING` | ثابت |
| `مديت_بي_بلوجينس_كونتينير_فهرس_TYPE_تشيكينج` | `mdit_py_plugins.container.index.TYPE_CHECKING` | ثابت |
| `مديت_بي_بلوجينس_ميست_بلوكس_فهرس_TYPE_تشيكينج` | `mdit_py_plugins.myst_blocks.index.TYPE_CHECKING` | ثابت |
| `مديت_بي_بلوجينس_ميست_رول_فهرس_TYPE_تشيكينج` | `mdit_py_plugins.myst_role.index.TYPE_CHECKING` | ثابت |
