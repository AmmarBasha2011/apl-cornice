# مكتبة cornice للغة APL

مكتبة cornice للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cornice`.

## التثبيت

```
عمار مكتبة تحميل cornice
```

أو من داخل مشروعك:

```apl
استورد cornice
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cornice`، فلازم تكون متسطبة:

```
pip install cornice
```

## الكلمات اللي بتضيفها

**64 عنصراً عربياً** (الدوال: 62، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كورنيك_بيراميدهوك_أضف_نوسنيف_هيدير` | `cornice.pyramidhook.add_nosniff_header` | دالة |
| `كورنيك_بيراميدهوك_ابلي_فيلتيرس` | `cornice.pyramidhook.apply_filters` | دالة |
| `كورنيك_بيراميدهوك_جلب_فالباك_عرض` | `cornice.pyramidhook.get_fallback_view` | دالة |
| `كورنيك_بيراميدهوك_ريجيستير_ريساورك_عروض` | `cornice.pyramidhook.register_resource_views` | دالة |
| `كورنيك_بيراميدهوك_ريجيستير_سيرفيك_عروض` | `cornice.pyramidhook.register_service_views` | دالة |
| `كورنيك_بيراميدهوك_هاندل_يكسيبتيونس` | `cornice.pyramidhook.handle_exceptions` | دالة |
| `كورنيك_بيراميدهوك_وراب_ريكويست` | `cornice.pyramidhook.wrap_request` | دالة |
| `كورنيك_ريساورك_أضف_ريساورك` | `cornice.resource.add_resource` | دالة |
| `كورنيك_ريساورك_أضف_عرض` | `cornice.resource.add_view` | دالة |
| `كورنيك_ريساورك_ريساورك` | `cornice.resource.resource` | دالة |
| `كورنيك_ريساورك_عرض` | `cornice.resource.view` | دالة |
| `كورنيك_رينديرير_JSON_خطأ` | `cornice.renderer.JSONError` | دالة |
| `كورنيك_رينديرير_بايتات_ادابتير` | `cornice.renderer.bytes_adapter` | دالة |
| `كورنيك_رينديرير_كورنيك_رينديرير` | `cornice.renderer.CorniceRenderer` | دالة |
| `كورنيك_رينديرير_كورنيك_رينديرير_ريندير` | `cornice.renderer.CorniceRenderer.render` | دالة |
| `كورنيك_رينديرير_كورنيك_رينديرير_ريندير_يرورس` | `cornice.renderer.CorniceRenderer.render_errors` | دالة |
| `كورنيك_سيتوب_لوكاليزاتيون` | `cornice.setup_localization` | دالة |
| `كورنيك_سيرفيك_امسح_سيرفيسيس` | `cornice.service.clear_services` | دالة |
| `كورنيك_سيرفيك_جلب_سيرفيسيس` | `cornice.service.get_services` | دالة |
| `كورنيك_سيرفيك_ديكورات_عرض` | `cornice.service.decorate_view` | دالة |
| `كورنيك_سيرفيك_سيرفيك` | `cornice.service.Service` | دالة |
| `كورنيك_سيرفيك_سيرفيك_أضف_عرض` | `cornice.service.Service.add_view` | دالة |
| `كورنيك_سيرفيك_سيرفيك_احذف` | `cornice.service.Service.delete` | دالة |
| `كورنيك_سيرفيك_سيرفيك_افتراضي_خطأ_هاندلير` | `cornice.service.Service.default_error_handler` | دالة |
| `كورنيك_سيرفيك_سيرفيك_باتش` | `cornice.service.Service.patch` | دالة |
| `كورنيك_سيرفيك_سيرفيك_بوت` | `cornice.service.Service.put` | دالة |
| `كورنيك_سيرفيك_سيرفيك_بوست` | `cornice.service.Service.post` | دالة |
| `كورنيك_سيرفيك_سيرفيك_جلب` | `cornice.service.Service.get` | دالة |
| `كورنيك_سيرفيك_سيرفيك_جلب_ارجومينتس` | `cornice.service.Service.get_arguments` | دالة |
| `كورنيك_سيرفيك_سيرفيك_جلب_اكسيبتابل` | `cornice.service.Service.get_acceptable` | دالة |
| `كورنيك_سيرفيك_سيرفيك_جلب_فاليداتورس` | `cornice.service.Service.get_validators` | دالة |
| `كورنيك_سيرفيك_سيرفيك_جلب_كونتينتيبيس` | `cornice.service.Service.get_contenttypes` | دالة |
| `كورنيك_سيرفيك_سيرفيك_خيارات` | `cornice.service.Service.options` | دالة |
| `كورنيك_سيرفيك_سيرفيك_صفّي_ارجومينتليست` | `cornice.service.Service.filter_argumentlist` | دالة |
| `كورنيك_سيرفيك_سيرفيك_كورس_أقصى_اج_فور` | `cornice.service.Service.cors_max_age_for` | دالة |
| `كورنيك_سيرفيك_سيرفيك_كورس_سوبورت_كريدينتيالس_فور` | `cornice.service.Service.cors_support_credentials_for` | دالة |
| `كورنيك_سيرفيك_سيرفيك_كورس_سوبورتيد_هيديرس_فور` | `cornice.service.Service.cors_supported_headers_for` | دالة |
| `كورنيك_سيرفيك_سيرفيك_كورس_وريجينس_فور` | `cornice.service.Service.cors_origins_for` | دالة |
| `كورنيك_سيرفيك_سيرفيك_مزخرف` | `cornice.service.Service.decorator` | دالة |
| `كورنيك_ضبط_لوكاليزير_فور_لانجواجيس` | `cornice.set_localizer_for_languages` | دالة |
| `كورنيك_فاليداتورس_يكستراكت_كستروكت` | `cornice.validators.extract_cstruct` | دالة |
| `كورنيك_كورس_ابلي_كورس_بوست_ريكويست` | `cornice.cors.apply_cors_post_request` | دالة |
| `كورنيك_كورس_جلب_كورس_بريفليغت_عرض` | `cornice.cors.get_cors_preflight_view` | دالة |
| `كورنيك_كورس_جلب_كورس_فاليداتور` | `cornice.cors.get_cors_validator` | دالة |
| `كورنيك_كورس_ينسور_وريجين` | `cornice.cors.ensure_origin` | دالة |
| `كورنيك_وتيل_إلى_قائمة` | `cornice.util.to_list` | دالة |
| `كورنيك_وتيل_طابق_اكسيبت_هيدير` | `cornice.util.match_accept_header` | دالة |
| `كورنيك_وتيل_طابق_كونتينت_نوع_هيدير` | `cornice.util.match_content_type_header` | دالة |
| `كورنيك_وتيل_فونك_اسم` | `cornice.util.func_name` | دالة |
| `كورنيك_وتيل_كورينت_سيرفيك` | `cornice.util.current_service` | دالة |
| `كورنيك_وتيل_كونتينت_نوع_محمول` | `cornice.util.ContentTypePredicate` | دالة |
| `كورنيك_وتيل_كونتينت_نوع_محمول_فاش` | `cornice.util.ContentTypePredicate.phash` | دالة |
| `كورنيك_وتيل_كونتينت_نوع_محمول_نص` | `cornice.util.ContentTypePredicate.text` | دالة |
| `كورنيك_وتيل_كونتينت_نوع_مطابقات` | `cornice.util.content_type_matches` | دالة |
| `كورنيك_وتيل_هل_نص` | `cornice.util.is_string` | دالة |
| `كورنيك_وتيل_يكستراكت_جسون_بيانات` | `cornice.util.extract_json_data` | دالة |
| `كورنيك_وتيل_يكستراكت_فورم_ورلينكوديد_بيانات` | `cornice.util.extract_form_urlencoded_data` | دالة |
| `كورنيك_يرورس_يرورس` | `cornice.errors.Errors` | دالة |
| `كورنيك_يرورس_يرورس_أضف` | `cornice.errors.Errors.add` | دالة |
| `كورنيك_يرورس_يرورس_فروم_جسون` | `cornice.errors.Errors.from_json` | دالة |
| `كورنيك_يرورس_يرورس_فروم_قائمة` | `cornice.errors.Errors.from_list` | دالة |
| `كورنيك_ينكلوديم` | `cornice.includeme` | دالة |
| `كورنيك_NO_بيرميسيون_ريكويريد` | `cornice.NO_PERMISSION_REQUIRED` | ثابت |
| `كورنيك_بيراميدهوك_NO_بيرميسيون_ريكويريد` | `cornice.pyramidhook.NO_PERMISSION_REQUIRED` | ثابت |
