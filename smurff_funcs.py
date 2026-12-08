"""مولّد تلقائياً — مكتبة smurff لـ APL.

مكتبة smurff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية smurff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SMURFF_FUNCS = {
    "سمورف_بريبار_ماك_ترين_تيست": "smurff.prepare.make_train_test",
    "سمورف_بريبار_ماك_سبارس": "smurff.prepare.make_sparse",
    "سمورف_بريديكت_بريديكت_سيسيون": "smurff.predict.PredictSession",
    "سمورف_بريديكت_بريديكت_سيسيون_بريديكت": "smurff.predict.PredictSession.predict",
    "سمورف_بريديكت_بريديكت_سيسيون_بريديكت_سبارس": "smurff.predict.PredictSession.predict_sparse",
    "سمورف_بريديكت_بريديكت_سيسيون_بريديكت_كل": "smurff.predict.PredictSession.predict_all",
    "سمورف_بريديكت_بريديكت_سيسيون_بوست_مو_لامبدا": "smurff.predict.PredictSession.postMuLambda",
    "سمورف_بريديكت_عينة": "smurff.predict.Sample",
    "سمورف_بريديكت_عينة_بريديكت": "smurff.predict.Sample.predict",
    "سمورف_بريديكت_عينة_بوست_مو_لامبدا": "smurff.predict.Sample.postMuLambda",
    "سمورف_بريديكت_عينة_لوكوب_موديس": "smurff.predict.Sample.lookup_modes",
    "سمورف_بريديكت_عينة_لوكوب_نمط": "smurff.predict.Sample.lookup_mode",
    "سمورف_ترينسيسيون_ترين_سيسيون": "smurff.trainsession.TrainSession",
    "سمورف_ترينسيسيون_ترين_سيسيون_أضف_بروباجاتيد_بوستيريور": "smurff.trainsession.TrainSession.addPropagatedPosterior",
    "سمورف_ترينسيسيون_ترين_سيسيون_أضف_بيانات": "smurff.trainsession.TrainSession.addData",
    "سمورف_ترينسيسيون_ترين_سيسيون_أضف_ترين_اند_تيست": "smurff.trainsession.TrainSession.addTrainAndTest",
    "سمورف_ترينسيسيون_ترين_سيسيون_أضف_سيد_معلومات": "smurff.trainsession.TrainSession.addSideInfo",
    "سمورف_ترينسيسيون_ترين_سيسيون_ستيب": "smurff.trainsession.TrainSession.step",
    "سمورف_ترينسيسيون_ترين_سيسيون_شغّل": "smurff.trainsession.TrainSession.run",
    "سمورف_ترينسيسيون_ترين_سيسيون_ضبط_ترين": "smurff.trainsession.TrainSession.setTrain",
    "سمورف_ترينسيسيون_ترين_سيسيون_ماك_بريديكت_سيسيون": "smurff.trainsession.TrainSession.makePredictSession",
    "سمورف_ترينسيسيون_ترين_سيسيون_ينيت": "smurff.trainsession.TrainSession.init",
    "سمورف_جينيرات_جين_تينسور": "smurff.generate.gen_tensor",
    "سمورف_جينيرات_جين_ماتريكس": "smurff.generate.gen_matrix",
    "سمورف_داتاسيتس_حمّل_تشيمبل": "smurff.datasets.load_chembl",
    "سمورف_داتاسيتس_حمّل_واحد": "smurff.datasets.load_one",
    "سمورف_سينتير_افج_سبارس_روس": "smurff.center.avg_sparse_rows",
    "سمورف_سينتير_افج_سبارس_كولس": "smurff.center.avg_sparse_cols",
    "سمورف_سينتير_ستد": "smurff.center.std",
    "سمورف_سينتير_ستد_سبارس_روس": "smurff.center.std_sparse_rows",
    "سمورف_سينتير_ستد_سبارس_كولس": "smurff.center.std_sparse_cols",
    "سمورف_سينتير_سكال": "smurff.center.scale",
    "سمورف_سينتير_سكال_سبارس_روس": "smurff.center.scale_sparse_rows",
    "سمورف_سينتير_سكال_سبارس_كولس": "smurff.center.scale_sparse_cols",
    "سمورف_سينتير_سينتير": "smurff.center.center",
    "سمورف_سينتير_سينتير_اند_سكال": "smurff.center.center_and_scale",
    "سمورف_سينتير_سينتير_سبارس_روس": "smurff.center.center_sparse_rows",
    "سمورف_سينتير_سينتير_سبارس_كولس": "smurff.center.center_sparse_cols",
    "سمورف_سينتير_متوسط": "smurff.center.mean",
    "سمورف_غلاف_بيثون_سيسيون": "smurff.wrapper.PythonSession",
    "سمورف_غلاف_بيثون_سيسيون_أضف_بروباجاتيد_بوستيريور": "smurff.wrapper.PythonSession.addPropagatedPosterior",
    "سمورف_غلاف_بيثون_سيسيون_أضف_بيانات": "smurff.wrapper.PythonSession.addData",
    "سمورف_غلاف_بيثون_سيسيون_أضف_سيد_معلومات": "smurff.wrapper.PythonSession.addSideInfo",
    "سمورف_غلاف_بيثون_سيسيون_جلب_N_سامبليس": "smurff.wrapper.PythonSession.getNSamples",
    "سمورف_غلاف_بيثون_سيسيون_جلب_بورنين": "smurff.wrapper.PythonSession.getBurnin",
    "سمورف_غلاف_بيثون_سيسيون_جلب_تيست_بريديكتيونس": "smurff.wrapper.PythonSession.getTestPredictions",
    "سمورف_غلاف_بيثون_سيسيون_جلب_تيست_سامبليس": "smurff.wrapper.PythonSession.getTestSamples",
    "سمورف_غلاف_بيثون_سيسيون_جلب_رمس_افج": "smurff.wrapper.PythonSession.getRmseAvg",
    "سمورف_غلاف_بيثون_سيسيون_جلب_ساف_اسم": "smurff.wrapper.PythonSession.getSaveName",
    "سمورف_غلاف_بيثون_سيسيون_جلب_ستاتوس": "smurff.wrapper.PythonSession.getStatus",
    "سمورف_غلاف_بيثون_سيسيون_ستيب": "smurff.wrapper.PythonSession.step",
    "سمورف_غلاف_بيثون_سيسيون_ضبط_N_سامبليس": "smurff.wrapper.PythonSession.setNSamples",
    "سمورف_غلاف_بيثون_سيسيون_ضبط_بريور_أنواع": "smurff.wrapper.PythonSession.setPriorTypes",
    "سمورف_غلاف_بيثون_سيسيون_ضبط_بورنين": "smurff.wrapper.PythonSession.setBurnin",
    "سمورف_غلاف_بيثون_سيسيون_ضبط_ترين": "smurff.wrapper.PythonSession.setTrain",
    "سمورف_غلاف_بيثون_سيسيون_ضبط_تشيكبوينت_فريق": "smurff.wrapper.PythonSession.setCheckpointFreq",
    "سمورف_غلاف_بيثون_سيسيون_ضبط_تيست": "smurff.wrapper.PythonSession.setTest",
    "سمورف_غلاف_بيثون_سيسيون_ضبط_ثريشولد": "smurff.wrapper.PythonSession.setThreshold",
    "سمورف_غلاف_بيثون_سيسيون_ضبط_ريستور_اسم": "smurff.wrapper.PythonSession.setRestoreName",
    "سمورف_غلاف_بيثون_سيسيون_ضبط_ساف_اسم": "smurff.wrapper.PythonSession.setSaveName",
    "سمورف_غلاف_بيثون_سيسيون_ضبط_ساف_فريق": "smurff.wrapper.PythonSession.setSaveFreq",
    "سمورف_غلاف_بيثون_سيسيون_ضبط_عشوائي_سيد": "smurff.wrapper.PythonSession.setRandomSeed",
    "سمورف_غلاف_بيثون_سيسيون_ضبط_فيربوس": "smurff.wrapper.PythonSession.setVerbose",
    "سمورف_غلاف_بيثون_سيسيون_ضبط_نوم_ثريدس": "smurff.wrapper.PythonSession.setNumThreads",
    "سمورف_غلاف_بيثون_سيسيون_ضبط_نوم_لاتينت": "smurff.wrapper.PythonSession.setNumLatent",
    "سمورف_غلاف_بيثون_سيسيون_ينتيروبتيد": "smurff.wrapper.PythonSession.interrupted",
    "سمورف_غلاف_بيثون_سيسيون_ينيت": "smurff.wrapper.PythonSession.init",
    "سمورف_غلاف_سبارس_تينسور": "smurff.wrapper.SparseTensor",
    "سمورف_غلاف_ستاتوس_عنصر": "smurff.wrapper.StatusItem",
    "سمورف_غلاف_نتيجة_عنصر": "smurff.wrapper.ResultItem",
    "سمورف_غلاف_نويس_إعداد": "smurff.wrapper.NoiseConfig",
    "سمورف_كمدلين_اقرأ_بيانات": "smurff.cmdline.read_data",
    "سمورف_كمدلين_اقرأ_قائمة": "smurff.cmdline.read_list",
    "سمورف_كمدلين_اقرأ_يني": "smurff.cmdline.read_ini",
    "سمورف_كمدلين_مين": "smurff.cmdline.main",
    "سمورف_ماتريكس_يو_اقرأ_دينس_عشري_64": "smurff.matrix_io.read_dense_float64",
    "سمورف_ماتريكس_يو_اقرأ_دينس_عشري_64_تينسور_اس_ماتريكس": "smurff.matrix_io.read_dense_float64_tensor_as_matrix",
    "سمورف_ماتريكس_يو_اقرأ_سبارس_بيناري_ماتريكس": "smurff.matrix_io.read_sparse_binary_matrix",
    "سمورف_ماتريكس_يو_اقرأ_سبارس_عشري_64": "smurff.matrix_io.read_sparse_float64",
    "سمورف_ماتريكس_يو_اقرأ_سبارس_عشري_64_تينسور_اس_ماتريكس": "smurff.matrix_io.read_sparse_float64_tensor_as_matrix",
    "سمورف_ماتريكس_يو_اقرأ_كسف": "smurff.matrix_io.read_csv",
    "سمورف_ماتريكس_يو_اقرأ_ماتريكس": "smurff.matrix_io.read_matrix",
    "سمورف_ماتريكس_يو_اكتب_دينس_عشري_64": "smurff.matrix_io.write_dense_float64",
    "سمورف_ماتريكس_يو_اكتب_دينس_عشري_64_ماتريكس_اس_تينسور": "smurff.matrix_io.write_dense_float64_matrix_as_tensor",
    "سمورف_ماتريكس_يو_اكتب_سبارس_بيناري_ماتريكس": "smurff.matrix_io.write_sparse_binary_matrix",
    "سمورف_ماتريكس_يو_اكتب_سبارس_عشري_64": "smurff.matrix_io.write_sparse_float64",
    "سمورف_ماتريكس_يو_اكتب_سبارس_عشري_64_ماتريكس_اس_تينسور": "smurff.matrix_io.write_sparse_float64_matrix_as_tensor",
    "سمورف_ماتريكس_يو_اكتب_كسف": "smurff.matrix_io.write_csv",
    "سمورف_ماتريكس_يو_اكتب_ماتريكس": "smurff.matrix_io.write_matrix",
    "سمورف_ماتريكس_يو_مي_موريت": "smurff.matrix_io.my_mmwrite",
    "سمورف_نتيجة_بريديكتيون": "smurff.result.Prediction",
    "سمورف_نتيجة_بريديكتيون_أضف_عينة": "smurff.result.Prediction.add_sample",
    "سمورف_نتيجة_بريديكتيون_فروم_تيست_ماتريكس": "smurff.result.Prediction.fromTestMatrix",
    "سمورف_نتيجة_بريديكتيون_متوسط": "smurff.result.Prediction.average",
    "سمورف_نتيجة_كالك_اوك": "smurff.result.calc_auc",
    "سمورف_نتيجة_كالك_رمس": "smurff.result.calc_rmse",
    "سمورف_هيلبير_ادابتيف_نويس": "smurff.helper.AdaptiveNoise",
    "سمورف_هيلبير_بروبيت_نويس": "smurff.helper.ProbitNoise",
    "سمورف_هيلبير_تيمب_سافينام": "smurff.helper.temp_savename",
    "سمورف_هيلبير_ثابت_نويس": "smurff.helper.FixedNoise",
    "سمورف_هيلبير_جد": "smurff.helper.find",
    "سمورف_هيلبير_سامبليد_نويس": "smurff.helper.SampledNoise",
    "سمورف_هيلبير_سبارس_تينسور": "smurff.helper.SparseTensor",
    "سمورف_هيلبير_سبارس_تينسور_إلى_ماتريكس": "smurff.helper.SparseTensor.toMatrix",
    "سمورف_هيلبير_سبارس_تينسور_إلى_نتيجة": "smurff.helper.SparseTensor.toResult",
    "سمورف_هيلبير_سبارس_تينسور_كوردس": "smurff.helper.SparseTensor.coords",
}

SMURFF_CONSTS = {
}

IMPORT_MODULES = ['smurff', 'smurff.center', 'smurff.cmdline', 'smurff.datasets', 'smurff.generate', 'smurff.helper', 'smurff.matrix_io', 'smurff.predict', 'smurff.prepare', 'smurff.result', 'smurff.smurff', 'smurff.trainsession', 'smurff.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:smurff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SMURFF_HELP = [
    "# smurff - مكتبة smurff للغة APL",
]

_SMURFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _smurff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SMURFF_CONSTS:
        return SMURFF_CONSTS[word]
    if word in SMURFF_FUNCS:
        return SMURFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SMURFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SMURFF_TOKEN.sub(_smurff_replace, text)
