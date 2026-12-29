Last updated: 2026-12-08

# مكتبة smurff للغة APL

مكتبة smurff للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `smurff`.

## التثبيت

```
عمار مكتبة تحميل smurff
```

أو من داخل مشروعك:

```apl
استورد smurff
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `smurff`، فلازم تكون متسطبة:

```
pip install smurff
```

## الكلمات اللي بتضيفها

**106 عنصراً عربياً** (الدوال: 106، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سمورف_بريبار_ماك_ترين_تيست` | `smurff.prepare.make_train_test` | دالة |
| `سمورف_بريبار_ماك_سبارس` | `smurff.prepare.make_sparse` | دالة |
| `سمورف_بريديكت_بريديكت_سيسيون` | `smurff.predict.PredictSession` | دالة |
| `سمورف_بريديكت_بريديكت_سيسيون_بريديكت` | `smurff.predict.PredictSession.predict` | دالة |
| `سمورف_بريديكت_بريديكت_سيسيون_بريديكت_سبارس` | `smurff.predict.PredictSession.predict_sparse` | دالة |
| `سمورف_بريديكت_بريديكت_سيسيون_بريديكت_كل` | `smurff.predict.PredictSession.predict_all` | دالة |
| `سمورف_بريديكت_بريديكت_سيسيون_بوست_مو_لامبدا` | `smurff.predict.PredictSession.postMuLambda` | دالة |
| `سمورف_بريديكت_عينة` | `smurff.predict.Sample` | دالة |
| `سمورف_بريديكت_عينة_بريديكت` | `smurff.predict.Sample.predict` | دالة |
| `سمورف_بريديكت_عينة_بوست_مو_لامبدا` | `smurff.predict.Sample.postMuLambda` | دالة |
| `سمورف_بريديكت_عينة_لوكوب_موديس` | `smurff.predict.Sample.lookup_modes` | دالة |
| `سمورف_بريديكت_عينة_لوكوب_نمط` | `smurff.predict.Sample.lookup_mode` | دالة |
| `سمورف_ترينسيسيون_ترين_سيسيون` | `smurff.trainsession.TrainSession` | دالة |
| `سمورف_ترينسيسيون_ترين_سيسيون_أضف_بروباجاتيد_بوستيريور` | `smurff.trainsession.TrainSession.addPropagatedPosterior` | دالة |
| `سمورف_ترينسيسيون_ترين_سيسيون_أضف_بيانات` | `smurff.trainsession.TrainSession.addData` | دالة |
| `سمورف_ترينسيسيون_ترين_سيسيون_أضف_ترين_اند_تيست` | `smurff.trainsession.TrainSession.addTrainAndTest` | دالة |
| `سمورف_ترينسيسيون_ترين_سيسيون_أضف_سيد_معلومات` | `smurff.trainsession.TrainSession.addSideInfo` | دالة |
| `سمورف_ترينسيسيون_ترين_سيسيون_ستيب` | `smurff.trainsession.TrainSession.step` | دالة |
| `سمورف_ترينسيسيون_ترين_سيسيون_شغّل` | `smurff.trainsession.TrainSession.run` | دالة |
| `سمورف_ترينسيسيون_ترين_سيسيون_ضبط_ترين` | `smurff.trainsession.TrainSession.setTrain` | دالة |
| `سمورف_ترينسيسيون_ترين_سيسيون_ماك_بريديكت_سيسيون` | `smurff.trainsession.TrainSession.makePredictSession` | دالة |
| `سمورف_ترينسيسيون_ترين_سيسيون_ينيت` | `smurff.trainsession.TrainSession.init` | دالة |
| `سمورف_جينيرات_جين_تينسور` | `smurff.generate.gen_tensor` | دالة |
| `سمورف_جينيرات_جين_ماتريكس` | `smurff.generate.gen_matrix` | دالة |
| `سمورف_داتاسيتس_حمّل_تشيمبل` | `smurff.datasets.load_chembl` | دالة |
| `سمورف_داتاسيتس_حمّل_واحد` | `smurff.datasets.load_one` | دالة |
| `سمورف_سينتير_افج_سبارس_روس` | `smurff.center.avg_sparse_rows` | دالة |
| `سمورف_سينتير_افج_سبارس_كولس` | `smurff.center.avg_sparse_cols` | دالة |
| `سمورف_سينتير_ستد` | `smurff.center.std` | دالة |
| `سمورف_سينتير_ستد_سبارس_روس` | `smurff.center.std_sparse_rows` | دالة |
| `سمورف_سينتير_ستد_سبارس_كولس` | `smurff.center.std_sparse_cols` | دالة |
| `سمورف_سينتير_سكال` | `smurff.center.scale` | دالة |
| `سمورف_سينتير_سكال_سبارس_روس` | `smurff.center.scale_sparse_rows` | دالة |
| `سمورف_سينتير_سكال_سبارس_كولس` | `smurff.center.scale_sparse_cols` | دالة |
| `سمورف_سينتير_سينتير` | `smurff.center.center` | دالة |
| `سمورف_سينتير_سينتير_اند_سكال` | `smurff.center.center_and_scale` | دالة |
| `سمورف_سينتير_سينتير_سبارس_روس` | `smurff.center.center_sparse_rows` | دالة |
| `سمورف_سينتير_سينتير_سبارس_كولس` | `smurff.center.center_sparse_cols` | دالة |
| `سمورف_سينتير_متوسط` | `smurff.center.mean` | دالة |
| `سمورف_غلاف_بيثون_سيسيون` | `smurff.wrapper.PythonSession` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_أضف_بروباجاتيد_بوستيريور` | `smurff.wrapper.PythonSession.addPropagatedPosterior` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_أضف_بيانات` | `smurff.wrapper.PythonSession.addData` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_أضف_سيد_معلومات` | `smurff.wrapper.PythonSession.addSideInfo` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_جلب_N_سامبليس` | `smurff.wrapper.PythonSession.getNSamples` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_جلب_بورنين` | `smurff.wrapper.PythonSession.getBurnin` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_جلب_تيست_بريديكتيونس` | `smurff.wrapper.PythonSession.getTestPredictions` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_جلب_تيست_سامبليس` | `smurff.wrapper.PythonSession.getTestSamples` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_جلب_رمس_افج` | `smurff.wrapper.PythonSession.getRmseAvg` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_جلب_ساف_اسم` | `smurff.wrapper.PythonSession.getSaveName` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_جلب_ستاتوس` | `smurff.wrapper.PythonSession.getStatus` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ستيب` | `smurff.wrapper.PythonSession.step` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ضبط_N_سامبليس` | `smurff.wrapper.PythonSession.setNSamples` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ضبط_بريور_أنواع` | `smurff.wrapper.PythonSession.setPriorTypes` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ضبط_بورنين` | `smurff.wrapper.PythonSession.setBurnin` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ضبط_ترين` | `smurff.wrapper.PythonSession.setTrain` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ضبط_تشيكبوينت_فريق` | `smurff.wrapper.PythonSession.setCheckpointFreq` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ضبط_تيست` | `smurff.wrapper.PythonSession.setTest` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ضبط_ثريشولد` | `smurff.wrapper.PythonSession.setThreshold` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ضبط_ريستور_اسم` | `smurff.wrapper.PythonSession.setRestoreName` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ضبط_ساف_اسم` | `smurff.wrapper.PythonSession.setSaveName` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ضبط_ساف_فريق` | `smurff.wrapper.PythonSession.setSaveFreq` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ضبط_عشوائي_سيد` | `smurff.wrapper.PythonSession.setRandomSeed` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ضبط_فيربوس` | `smurff.wrapper.PythonSession.setVerbose` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ضبط_نوم_ثريدس` | `smurff.wrapper.PythonSession.setNumThreads` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ضبط_نوم_لاتينت` | `smurff.wrapper.PythonSession.setNumLatent` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ينتيروبتيد` | `smurff.wrapper.PythonSession.interrupted` | دالة |
| `سمورف_غلاف_بيثون_سيسيون_ينيت` | `smurff.wrapper.PythonSession.init` | دالة |
| `سمورف_غلاف_سبارس_تينسور` | `smurff.wrapper.SparseTensor` | دالة |
| `سمورف_غلاف_ستاتوس_عنصر` | `smurff.wrapper.StatusItem` | دالة |
| `سمورف_غلاف_نتيجة_عنصر` | `smurff.wrapper.ResultItem` | دالة |
| `سمورف_غلاف_نويس_إعداد` | `smurff.wrapper.NoiseConfig` | دالة |
| `سمورف_كمدلين_اقرأ_بيانات` | `smurff.cmdline.read_data` | دالة |
| `سمورف_كمدلين_اقرأ_قائمة` | `smurff.cmdline.read_list` | دالة |
| `سمورف_كمدلين_اقرأ_يني` | `smurff.cmdline.read_ini` | دالة |
| `سمورف_كمدلين_مين` | `smurff.cmdline.main` | دالة |
| `سمورف_ماتريكس_يو_اقرأ_دينس_عشري_64` | `smurff.matrix_io.read_dense_float64` | دالة |
| `سمورف_ماتريكس_يو_اقرأ_دينس_عشري_64_تينسور_اس_ماتريكس` | `smurff.matrix_io.read_dense_float64_tensor_as_matrix` | دالة |
| `سمورف_ماتريكس_يو_اقرأ_سبارس_بيناري_ماتريكس` | `smurff.matrix_io.read_sparse_binary_matrix` | دالة |
| `سمورف_ماتريكس_يو_اقرأ_سبارس_عشري_64` | `smurff.matrix_io.read_sparse_float64` | دالة |
| `سمورف_ماتريكس_يو_اقرأ_سبارس_عشري_64_تينسور_اس_ماتريكس` | `smurff.matrix_io.read_sparse_float64_tensor_as_matrix` | دالة |
| `سمورف_ماتريكس_يو_اقرأ_كسف` | `smurff.matrix_io.read_csv` | دالة |
| `سمورف_ماتريكس_يو_اقرأ_ماتريكس` | `smurff.matrix_io.read_matrix` | دالة |
| `سمورف_ماتريكس_يو_اكتب_دينس_عشري_64` | `smurff.matrix_io.write_dense_float64` | دالة |
| `سمورف_ماتريكس_يو_اكتب_دينس_عشري_64_ماتريكس_اس_تينسور` | `smurff.matrix_io.write_dense_float64_matrix_as_tensor` | دالة |
| `سمورف_ماتريكس_يو_اكتب_سبارس_بيناري_ماتريكس` | `smurff.matrix_io.write_sparse_binary_matrix` | دالة |
| `سمورف_ماتريكس_يو_اكتب_سبارس_عشري_64` | `smurff.matrix_io.write_sparse_float64` | دالة |
| `سمورف_ماتريكس_يو_اكتب_سبارس_عشري_64_ماتريكس_اس_تينسور` | `smurff.matrix_io.write_sparse_float64_matrix_as_tensor` | دالة |
| `سمورف_ماتريكس_يو_اكتب_كسف` | `smurff.matrix_io.write_csv` | دالة |
| `سمورف_ماتريكس_يو_اكتب_ماتريكس` | `smurff.matrix_io.write_matrix` | دالة |
| `سمورف_ماتريكس_يو_مي_موريت` | `smurff.matrix_io.my_mmwrite` | دالة |
| `سمورف_نتيجة_بريديكتيون` | `smurff.result.Prediction` | دالة |
| `سمورف_نتيجة_بريديكتيون_أضف_عينة` | `smurff.result.Prediction.add_sample` | دالة |
| `سمورف_نتيجة_بريديكتيون_فروم_تيست_ماتريكس` | `smurff.result.Prediction.fromTestMatrix` | دالة |
| `سمورف_نتيجة_بريديكتيون_متوسط` | `smurff.result.Prediction.average` | دالة |
| `سمورف_نتيجة_كالك_اوك` | `smurff.result.calc_auc` | دالة |
| `سمورف_نتيجة_كالك_رمس` | `smurff.result.calc_rmse` | دالة |
| `سمورف_هيلبير_ادابتيف_نويس` | `smurff.helper.AdaptiveNoise` | دالة |
| `سمورف_هيلبير_بروبيت_نويس` | `smurff.helper.ProbitNoise` | دالة |
| `سمورف_هيلبير_تيمب_سافينام` | `smurff.helper.temp_savename` | دالة |
| `سمورف_هيلبير_ثابت_نويس` | `smurff.helper.FixedNoise` | دالة |
| `سمورف_هيلبير_جد` | `smurff.helper.find` | دالة |
| `سمورف_هيلبير_سامبليد_نويس` | `smurff.helper.SampledNoise` | دالة |
| `سمورف_هيلبير_سبارس_تينسور` | `smurff.helper.SparseTensor` | دالة |
| `سمورف_هيلبير_سبارس_تينسور_إلى_ماتريكس` | `smurff.helper.SparseTensor.toMatrix` | دالة |
| `سمورف_هيلبير_سبارس_تينسور_إلى_نتيجة` | `smurff.helper.SparseTensor.toResult` | دالة |
| `سمورف_هيلبير_سبارس_تينسور_كوردس` | `smurff.helper.SparseTensor.coords` | دالة |
