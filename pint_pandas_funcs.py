"""مولّد تلقائياً — مكتبة pint_pandas لـ APL.

مكتبة pint_pandas للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pint_pandas، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PINT_PANDAS_FUNCS = {
    "بينت_بانداس_بينت_اري_بينت_اري": "pint_pandas.pint_array.PintArray",
    "بينت_بانداس_بينت_اري_بينت_اري_استيب": "pint_pandas.pint_array.PintArray.astype",
    "بينت_بانداس_بينت_اري_بينت_اري_انسخ": "pint_pandas.pint_array.PintArray.copy",
    "بينت_بانداس_بينت_اري_بينت_اري_خذ": "pint_pandas.pint_array.PintArray.take",
    "بينت_بانداس_بينت_اري_بينت_اري_سيرتشسورتيد": "pint_pandas.pint_array.PintArray.searchsorted",
    "بينت_بانداس_بينت_اري_بينت_اري_طبّق": "pint_pandas.pint_array.PintArray.map",
    "بينت_بانداس_بينت_اري_بينت_اري_فروم_1_داري_كوانتيتي": "pint_pandas.pint_array.PintArray.from_1darray_quantity",
    "بينت_بانداس_بينت_اري_بينت_اري_فريد": "pint_pandas.pint_array.PintArray.unique",
    "بينت_بانداس_بينت_اري_بينت_اري_قيمة_كاونتس": "pint_pandas.pint_array.PintArray.value_counts",
    "بينت_بانداس_بينت_اري_بينت_اري_يسنا": "pint_pandas.pint_array.PintArray.isna",
    "بينت_بانداس_بينت_اري_بينت_بيانات_فرام_اكسيسور": "pint_pandas.pint_array.PintDataFrameAccessor",
    "بينت_بانداس_بينت_اري_بينت_بيانات_فرام_اكسيسور_إلى_أساس_ونيتس": "pint_pandas.pint_array.PintDataFrameAccessor.to_base_units",
    "بينت_بانداس_بينت_اري_بينت_بيانات_فرام_اكسيسور_ديكوانتيفي": "pint_pandas.pint_array.PintDataFrameAccessor.dequantify",
    "بينت_بانداس_بينت_اري_بينت_بيانات_فرام_اكسيسور_قدّر": "pint_pandas.pint_array.PintDataFrameAccessor.quantify",
    "بينت_بانداس_بينت_اري_بينت_بيانات_فرام_اكسيسور_كونفيرت_وبجيكت_دتيب": "pint_pandas.pint_array.PintDataFrameAccessor.convert_object_dtype",
    "بينت_بانداس_بينت_اري_بينت_سيريس_اكسيسور": "pint_pandas.pint_array.PintSeriesAccessor",
    "بينت_بانداس_بينت_اري_بينت_سيريس_اكسيسور_كونفيرت_وبجيكت_دتيب": "pint_pandas.pint_array.PintSeriesAccessor.convert_object_dtype",
    "بينت_بانداس_بينت_اري_بينت_نوع": "pint_pandas.pint_array.PintType",
    "بينت_بانداس_بينت_اري_بينت_نوع_كونستروكت_اري_نوع": "pint_pandas.pint_array.PintType.construct_array_type",
    "بينت_بانداس_بينت_اري_بينت_نوع_كونستروكت_فروم_كوانتيتي_نص": "pint_pandas.pint_array.PintType.construct_from_quantity_string",
    "بينت_بانداس_بينت_اري_بينت_نوع_كونستروكت_فروم_نص": "pint_pandas.pint_array.PintType.construct_from_string",
    "بينت_بانداس_بينت_اري_بينت_نوع_هل_دتيب": "pint_pandas.pint_array.PintType.is_dtype",
    "بينت_بانداس_بينت_اري_جيتيتيم_ريتورنس_عرض": "pint_pandas.pint_array.getitem_returns_view",
    "بينت_بانداس_بينت_اري_ديليجاتيد": "pint_pandas.pint_array.Delegated",
    "بينت_بانداس_بينت_اري_ديليجاتيد_بروبيرتي": "pint_pandas.pint_array.DelegatedProperty",
    "بينت_بانداس_بينت_اري_ديليجاتيد_سكالار_بروبيرتي": "pint_pandas.pint_array.DelegatedScalarProperty",
    "بينت_بانداس_بينت_اري_ديليجاتيد_سكالار_ميثود": "pint_pandas.pint_array.DelegatedScalarMethod",
    "بينت_بانداس_بينت_اري_ديليجاتيد_ميثود": "pint_pandas.pint_array.DelegatedMethod",
    "بينت_بانداس_بينت_اري_ديليجاتيد_ينبلاك_ميثود": "pint_pandas.pint_array.DelegatedInplaceMethod",
    "بينت_بانداس_بينت_اري_كونفيرت_نب_ينبوتس": "pint_pandas.pint_array.convert_np_inputs",
    "بينت_بانداس_بينت_اري_هل_بينت_نوع": "pint_pandas.pint_array.is_pint_type",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تشيك_راكم": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.check_accumulate",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تشيك_ريدوك": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.check_reduce",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تشيك_ريدوك_فرام": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.check_reduce_frame",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_EA_أنواع": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_EA_types",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_أدرج_ينفاليد": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_insert_invalid",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_ابلي_سيمبل_سيريس": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_apply_simple_series",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_اري_ينتيرفاك_انسخ": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_array_interface_copy",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_جراوبي_ابلي_يدينتيتي": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_groupby_apply_identity",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_جراوبي_يكستينسيون_اج": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_groupby_extension_agg",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_جراوبي_يكستينسيون_نو_رتّب": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_groupby_extension_no_sort",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_ديفمود": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_divmod",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_ديفمود_سيريس_اري": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_divmod_series_array",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_رتّب_قيم_فرام": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_sort_values_frame",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_ريدوك_سكالينج": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_reduce_scaling",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_ريدونلي_بروباجاتيس_إلى_نومبي_اري_ميثود": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_readonly_propagates_to_numpy_array_method",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_طبّق": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_map",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_كرر": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_repeat",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_كرر_ريسيس": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_repeat_raises",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_كومبار_اري": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_compare_array",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_كومبار_سكالار": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_compare_scalar",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_لوك_سيتيتيم_ويث_يكسبانسيون_بريسيرفيس_ي_فهرس_دتيب": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_loc_setitem_with_expansion_preserves_ea_index_dtype",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_ونستاك": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_unstack",
    "بينت_بانداس_تيستسويت_تيست_بانداس_يكستينسيونتيستس_تيست_بينت_اري_تيست_ينفيرت": "pint_pandas.testsuite.test_pandas_extensiontests.TestPintArray.test_invert",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_بيانات_فرام_اكسيسور": "pint_pandas.testsuite.test_pandas_interface.TestDataFrameAccessor",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_بيانات_فرام_اكسيسور_تيست_فهرس_مينتينيد": "pint_pandas.testsuite.test_pandas_interface.TestDataFrameAccessor.test_index_maintained",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_بينت_اري_كوانتيتي": "pint_pandas.testsuite.test_pandas_interface.TestPintArrayQuantity",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_بينت_اري_كوانتيتي_تيست_بينتاري_كريتيون": "pint_pandas.testsuite.test_pandas_interface.TestPintArrayQuantity.test_pintarray_creation",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_بينت_اري_كوانتيتي_تيست_بينتاري_وبيراتيونس": "pint_pandas.testsuite.test_pandas_interface.TestPintArrayQuantity.test_pintarray_operations",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_بينت_اري_كوانتيتي_تيست_ميسماتشيد_ديمينسيونس": "pint_pandas.testsuite.test_pandas_interface.TestPintArrayQuantity.test_mismatched_dimensions",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_بينت_اري_كوانتيتي_تيست_نومبي_بيانات": "pint_pandas.testsuite.test_pandas_interface.TestPintArrayQuantity.test_numpy_data",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_سيريس_اكسيسورس": "pint_pandas.testsuite.test_pandas_interface.TestSeriesAccessors",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_سيريس_اكسيسورس_تيست_سيريس_بروبيرتي_اكسيسورس": "pint_pandas.testsuite.test_pandas_interface.TestSeriesAccessors.test_series_property_accessors",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_سيريس_اكسيسورس_تيست_سيريس_سكالار_بروبيرتي_اكسيسورس": "pint_pandas.testsuite.test_pandas_interface.TestSeriesAccessors.test_series_scalar_property_accessors",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_سيريس_اكسيسورس_تيست_سيريس_سكالار_ميثود_اكسيسورس": "pint_pandas.testsuite.test_pandas_interface.TestSeriesAccessors.test_series_scalar_method_accessors",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_سيريس_اكسيسورس_تيست_سيريس_ميثود_اكسيسورس": "pint_pandas.testsuite.test_pandas_interface.TestSeriesAccessors.test_series_method_accessors",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_سيريس_اكسيسورس_تيست_سيريس_ينبلاك_ميثود_اكسيسورس": "pint_pandas.testsuite.test_pandas_interface.TestSeriesAccessors.test_series_inplace_method_accessors",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_سيريس_اكسيسورس_تيست_كونفيرت_وبجيكت_دتيب": "pint_pandas.testsuite.test_pandas_interface.TestSeriesAccessors.test_convert_object_dtype",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_وسير_ينتيرفاك": "pint_pandas.testsuite.test_pandas_interface.TestUserInterface",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_وسير_ينتيرفاك_تيست_اريثميتيك": "pint_pandas.testsuite.test_pandas_interface.TestUserInterface.test_arithmetic",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_وسير_ينتيرفاك_تيست_جلب_ونديرلينج_بيانات": "pint_pandas.testsuite.test_pandas_interface.TestUserInterface.test_get_underlying_data",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_وسير_ينتيرفاك_تيست_دف_وبيراتيونس": "pint_pandas.testsuite.test_pandas_interface.TestUserInterface.test_df_operations",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_وسير_ينتيرفاك_تيست_ديكوانتيفي": "pint_pandas.testsuite.test_pandas_interface.TestUserInterface.test_dequantify",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_وسير_ينتيرفاك_تيست_ديكوانتيفي_سينجليرو": "pint_pandas.testsuite.test_pandas_interface.TestUserInterface.test_dequantify_singlerow",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_وسير_ينتيرفاك_تيست_راوندتريب_سينجليرو": "pint_pandas.testsuite.test_pandas_interface.TestUserInterface.test_roundtrip_singlerow",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_وسير_ينتيرفاك_تيست_قدّر": "pint_pandas.testsuite.test_pandas_interface.TestUserInterface.test_quantify",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_وسير_ينتيرفاك_تيست_قدّر_سينجليرو": "pint_pandas.testsuite.test_pandas_interface.TestUserInterface.test_quantify_singlerow",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_وسير_ينتيرفاك_تيست_ينيتياليساتيون": "pint_pandas.testsuite.test_pandas_interface.TestUserInterface.test_initialisation",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_اري_فونكتيون": "pint_pandas.testsuite.test_issues.TestArrayFunction",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_اري_فونكتيون_تيست_يسوي_108": "pint_pandas.testsuite.test_issues.TestArrayFunction.test_issue108",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_اري_فونكتيون_تيست_يسوي_255": "pint_pandas.testsuite.test_issues.TestArrayFunction.test_issue255",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_127": "pint_pandas.testsuite.test_issues.test_issue_127",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_137": "pint_pandas.testsuite.test_issues.TestIssue137",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_137_تيست_ميكسيد_دف": "pint_pandas.testsuite.test_issues.TestIssue137.test_mixed_df",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_137_تيست_يفال": "pint_pandas.testsuite.test_issues.TestIssue137.test_eval",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_165": "pint_pandas.testsuite.test_issues.TestIssue165",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_165_تيست_فورك_نداري_ليك": "pint_pandas.testsuite.test_issues.TestIssue165.test_force_ndarray_like",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_174": "pint_pandas.testsuite.test_issues.TestIssue174",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_174_تيست_مجموع": "pint_pandas.testsuite.test_issues.TestIssue174.test_sum",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_194": "pint_pandas.testsuite.test_issues.test_issue_194",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_202": "pint_pandas.testsuite.test_issues.TestIssue202",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_202_تيست_ديكوانتيفي_دوبليكات_كول_ناميس": "pint_pandas.testsuite.test_issues.TestIssue202.test_dequantify_duplicate_col_names",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_21": "pint_pandas.testsuite.test_issues.TestIssue21",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_217": "pint_pandas.testsuite.test_issues.TestIssue217",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_217_تيست_راوندتريب": "pint_pandas.testsuite.test_issues.TestIssue217.test_roundtrip",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_21_تيست_وفسيت_كونكات": "pint_pandas.testsuite.test_issues.TestIssue21.test_offset_concat",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_225": "pint_pandas.testsuite.test_issues.TestIssue225",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_225_تيست_راوندتريب": "pint_pandas.testsuite.test_issues.TestIssue225.test_roundtrip",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_246": "pint_pandas.testsuite.test_issues.TestIssue246",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_246_تيست_يسوي_246": "pint_pandas.testsuite.test_issues.TestIssue246.test_issue246",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_247": "pint_pandas.testsuite.test_issues.TestIssue247",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_267": "pint_pandas.testsuite.test_issues.TestIssue267",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_267_تيست_ميسينج_قيم": "pint_pandas.testsuite.test_issues.TestIssue267.test_missing_values",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_285": "pint_pandas.testsuite.test_issues.TestIssue285",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_285_تيست_يسوي_285": "pint_pandas.testsuite.test_issues.TestIssue285.test_issue285",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_297": "pint_pandas.testsuite.test_issues.test_issue_297",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_305": "pint_pandas.testsuite.test_issues.test_issue_305",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_68": "pint_pandas.testsuite.test_issues.TestIssue68",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_68_تيست_اسيجنمينت_أضف_يمبتي": "pint_pandas.testsuite.test_issues.TestIssue68.test_assignment_add_empty",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_71": "pint_pandas.testsuite.test_issues.test_issue_71",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_80": "pint_pandas.testsuite.test_issues.TestIssue80",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_80_تيست_ديف": "pint_pandas.testsuite.test_issues.TestIssue80.test_div",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_80_تيست_ريدوكتيونس": "pint_pandas.testsuite.test_issues.TestIssue80.test_reductions",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_86": "pint_pandas.testsuite.test_issues.test_issue_86",
    "بينت_بانداس_تيستسويت_تيست_يسويس_تيست_يسوي_88": "pint_pandas.testsuite.test_issues.test_issue_88",
    "بينت_بانداس_شو_فيرسيونس": "pint_pandas.show_versions",
}

PINT_PANDAS_CONSTS = {
    "بينت_بانداس_بينت_اري_NO_UNIT": "pint_pandas.pint_array.NO_UNIT",
    "بينت_بانداس_بينت_اري_افتراضي_سوبدتيب": "pint_pandas.pint_array.DEFAULT_SUBDTYPE",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_NO_UNIT": "pint_pandas.testsuite.test_pandas_interface.NO_UNIT",
    "بينت_بانداس_تيستسويت_تيست_بانداس_ينتيرفاك_تيست_بينت_اري_كوانتيتي_FORCE_نداري": "pint_pandas.testsuite.test_pandas_interface.TestPintArrayQuantity.FORCE_NDARRAY",
}

IMPORT_MODULES = ['pint_pandas', 'pint_pandas.pint_array', 'pint_pandas.testsuite.test_issues', 'pint_pandas.testsuite.test_pandas_extensiontests', 'pint_pandas.testsuite.test_pandas_interface']
IMPORT_CHECK = r"(?<![\w.])(?:pint_pandas)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PINT_PANDAS_HELP = [
    "# pint_pandas - مكتبة pint_pandas للغة APL",
]

_PINT_PANDAS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pint_pandas_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PINT_PANDAS_CONSTS:
        return PINT_PANDAS_CONSTS[word]
    if word in PINT_PANDAS_FUNCS:
        return PINT_PANDAS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PINT_PANDAS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PINT_PANDAS_TOKEN.sub(_pint_pandas_replace, text)
