Last updated: 2026-12-25

# مكتبة femupy للغة APL

مكتبة femupy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `femupy`.

## التثبيت

```
عمار مكتبة تحميل femupy
```

أو من داخل مشروعك:

```apl
استورد femupy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `femupy`، فلازم تكون متسطبة:

```
pip install femupy
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 38، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_مين_MAC_ماتريكس` | `femupy.main.MAC_matrix` | دالة |
| `مكتبة_مين_اري_بلوت` | `femupy.main.array_plot` | دالة |
| `مكتبة_مين_بريبار_FMAC_ينبوت` | `femupy.main.prepare_FMAC_input` | دالة |
| `مكتبة_مين_دياج_MAC_ماتريكس` | `femupy.main.diag_MAC_matrix` | دالة |
| `مكتبة_مين_رتّب_حسب_دياجونال` | `femupy.main.sort_by_diagonal` | دالة |
| `مكتبة_مين_سوروجات_موديل` | `femupy.main.SurrogateModel` | دالة |
| `مكتبة_مين_سوروجات_موديل_أضف_بيانات` | `femupy.main.SurrogateModel.add_data` | دالة |
| `مكتبة_مين_سوروجات_موديل_افتراضي_باراميتيرس` | `femupy.main.SurrogateModel.default_parameters` | دالة |
| `مكتبة_مين_سوروجات_موديل_بريديكت` | `femupy.main.SurrogateModel.predict` | دالة |
| `مكتبة_مين_سوروجات_موديل_بريديكت_افتراضي` | `femupy.main.SurrogateModel.predict_default` | دالة |
| `مكتبة_مين_سوروجات_موديل_بلوت_سينسيتيفيتيس` | `femupy.main.SurrogateModel.plot_sensitivities` | دالة |
| `مكتبة_مين_سوروجات_موديل_ترين` | `femupy.main.SurrogateModel.train` | دالة |
| `مكتبة_مين_سوروجات_موديل_جينيرات_سامبليس` | `femupy.main.SurrogateModel.generate_samples` | دالة |
| `مكتبة_مين_سوروجات_موديل_كروس_فاليدات` | `femupy.main.SurrogateModel.cross_validate` | دالة |
| `مكتبة_مين_سوروجات_موديل_كومبوت_سينسيتيفيتيس` | `femupy.main.SurrogateModel.compute_sensitivities` | دالة |
| `مكتبة_مين_سيناريو` | `femupy.main.Scenario` | دالة |
| `مكتبة_مين_سيناريو_أضف_ويغتس` | `femupy.main.Scenario.add_weights` | دالة |
| `مكتبة_مين_سيناريو_بريديكت_مودال_بروبيرتيس` | `femupy.main.Scenario.predict_modal_properties` | دالة |
| `مكتبة_مين_سيناريو_بلوت_FMAC` | `femupy.main.Scenario.plot_FMAC` | دالة |
| `مكتبة_مين_سيناريو_بلوت_MAC` | `femupy.main.Scenario.plot_MAC` | دالة |
| `مكتبة_مين_طابق_موديس` | `femupy.main.match_modes` | دالة |
| `مكتبة_مين_كروس_فاليداتيون` | `femupy.main.CrossValidation` | دالة |
| `مكتبة_مين_كروس_فاليداتيون_بلوت` | `femupy.main.CrossValidation.plot` | دالة |
| `مكتبة_مين_كومبوت_دوت_برودوكتس` | `femupy.main.compute_dot_products` | دالة |
| `مكتبة_مين_كومبوت_وبجيكتيف_فونكتيون` | `femupy.main.compute_objective_function` | دالة |
| `مكتبة_مين_كومبوت_يرورس` | `femupy.main.compute_errors` | دالة |
| `مكتبة_مين_كونفيدينك_ماتريكس` | `femupy.main.confidence_matrix` | دالة |
| `مكتبة_مين_ميسوريمينت` | `femupy.main.Measurement` | دالة |
| `مكتبة_مين_ميسوريمينت_اوتو_MAC` | `femupy.main.Measurement.AutoMAC` | دالة |
| `مكتبة_مين_ميسوريمينت_بلوت_اوتو_MAC` | `femupy.main.Measurement.plot_AutoMAC` | دالة |
| `مكتبة_مين_نورماليز_اند_فليب_يجينفيكتورس` | `femupy.main.normalize_and_flip_eigenvectors` | دالة |
| `مكتبة_مين_نورماليز_يجينفيكتورس` | `femupy.main.normalize_eigenvectors` | دالة |
| `مكتبة_مين_وبتيميساتيون_سيرتش` | `femupy.main.OptimisationSearch` | دالة |
| `مكتبة_مين_وبتيميساتيون_سيرتش_بلوت_باراميتير_سكاتير` | `femupy.main.OptimisationSearch.plot_parameter_scatter` | دالة |
| `مكتبة_مين_وبتيميساتيون_سيرتش_بلوت_باراميتير_يفولوتيون` | `femupy.main.OptimisationSearch.plot_parameter_evolution` | دالة |
| `مكتبة_مين_وبتيميساتيون_سيرتش_بلوت_باريتو_فرونت` | `femupy.main.OptimisationSearch.plot_pareto_front` | دالة |
| `مكتبة_مين_وبتيميساتيون_سيرتش_بلوت_كونفيرجينك` | `femupy.main.OptimisationSearch.plot_convergence` | دالة |
| `مكتبة_مين_وبتيميساتيون_سيرتش_شغّل` | `femupy.main.OptimisationSearch.run` | دالة |
