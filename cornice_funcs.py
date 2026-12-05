"""مولّد تلقائياً — مكتبة cornice لـ APL.

مكتبة cornice للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cornice، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CORNICE_FUNCS = {
    "كورنيك_بيراميدهوك_أضف_نوسنيف_هيدير": "cornice.pyramidhook.add_nosniff_header",
    "كورنيك_بيراميدهوك_ابلي_فيلتيرس": "cornice.pyramidhook.apply_filters",
    "كورنيك_بيراميدهوك_جلب_فالباك_عرض": "cornice.pyramidhook.get_fallback_view",
    "كورنيك_بيراميدهوك_ريجيستير_ريساورك_عروض": "cornice.pyramidhook.register_resource_views",
    "كورنيك_بيراميدهوك_ريجيستير_سيرفيك_عروض": "cornice.pyramidhook.register_service_views",
    "كورنيك_بيراميدهوك_هاندل_يكسيبتيونس": "cornice.pyramidhook.handle_exceptions",
    "كورنيك_بيراميدهوك_وراب_ريكويست": "cornice.pyramidhook.wrap_request",
    "كورنيك_ريساورك_أضف_ريساورك": "cornice.resource.add_resource",
    "كورنيك_ريساورك_أضف_عرض": "cornice.resource.add_view",
    "كورنيك_ريساورك_ريساورك": "cornice.resource.resource",
    "كورنيك_ريساورك_عرض": "cornice.resource.view",
    "كورنيك_رينديرير_JSON_خطأ": "cornice.renderer.JSONError",
    "كورنيك_رينديرير_بايتات_ادابتير": "cornice.renderer.bytes_adapter",
    "كورنيك_رينديرير_كورنيك_رينديرير": "cornice.renderer.CorniceRenderer",
    "كورنيك_رينديرير_كورنيك_رينديرير_ريندير": "cornice.renderer.CorniceRenderer.render",
    "كورنيك_رينديرير_كورنيك_رينديرير_ريندير_يرورس": "cornice.renderer.CorniceRenderer.render_errors",
    "كورنيك_سيتوب_لوكاليزاتيون": "cornice.setup_localization",
    "كورنيك_سيرفيك_امسح_سيرفيسيس": "cornice.service.clear_services",
    "كورنيك_سيرفيك_جلب_سيرفيسيس": "cornice.service.get_services",
    "كورنيك_سيرفيك_ديكورات_عرض": "cornice.service.decorate_view",
    "كورنيك_سيرفيك_سيرفيك": "cornice.service.Service",
    "كورنيك_سيرفيك_سيرفيك_أضف_عرض": "cornice.service.Service.add_view",
    "كورنيك_سيرفيك_سيرفيك_احذف": "cornice.service.Service.delete",
    "كورنيك_سيرفيك_سيرفيك_افتراضي_خطأ_هاندلير": "cornice.service.Service.default_error_handler",
    "كورنيك_سيرفيك_سيرفيك_باتش": "cornice.service.Service.patch",
    "كورنيك_سيرفيك_سيرفيك_بوت": "cornice.service.Service.put",
    "كورنيك_سيرفيك_سيرفيك_بوست": "cornice.service.Service.post",
    "كورنيك_سيرفيك_سيرفيك_جلب": "cornice.service.Service.get",
    "كورنيك_سيرفيك_سيرفيك_جلب_ارجومينتس": "cornice.service.Service.get_arguments",
    "كورنيك_سيرفيك_سيرفيك_جلب_اكسيبتابل": "cornice.service.Service.get_acceptable",
    "كورنيك_سيرفيك_سيرفيك_جلب_فاليداتورس": "cornice.service.Service.get_validators",
    "كورنيك_سيرفيك_سيرفيك_جلب_كونتينتيبيس": "cornice.service.Service.get_contenttypes",
    "كورنيك_سيرفيك_سيرفيك_خيارات": "cornice.service.Service.options",
    "كورنيك_سيرفيك_سيرفيك_صفّي_ارجومينتليست": "cornice.service.Service.filter_argumentlist",
    "كورنيك_سيرفيك_سيرفيك_كورس_أقصى_اج_فور": "cornice.service.Service.cors_max_age_for",
    "كورنيك_سيرفيك_سيرفيك_كورس_سوبورت_كريدينتيالس_فور": "cornice.service.Service.cors_support_credentials_for",
    "كورنيك_سيرفيك_سيرفيك_كورس_سوبورتيد_هيديرس_فور": "cornice.service.Service.cors_supported_headers_for",
    "كورنيك_سيرفيك_سيرفيك_كورس_وريجينس_فور": "cornice.service.Service.cors_origins_for",
    "كورنيك_سيرفيك_سيرفيك_مزخرف": "cornice.service.Service.decorator",
    "كورنيك_ضبط_لوكاليزير_فور_لانجواجيس": "cornice.set_localizer_for_languages",
    "كورنيك_فاليداتورس_يكستراكت_كستروكت": "cornice.validators.extract_cstruct",
    "كورنيك_كورس_ابلي_كورس_بوست_ريكويست": "cornice.cors.apply_cors_post_request",
    "كورنيك_كورس_جلب_كورس_بريفليغت_عرض": "cornice.cors.get_cors_preflight_view",
    "كورنيك_كورس_جلب_كورس_فاليداتور": "cornice.cors.get_cors_validator",
    "كورنيك_كورس_ينسور_وريجين": "cornice.cors.ensure_origin",
    "كورنيك_وتيل_إلى_قائمة": "cornice.util.to_list",
    "كورنيك_وتيل_طابق_اكسيبت_هيدير": "cornice.util.match_accept_header",
    "كورنيك_وتيل_طابق_كونتينت_نوع_هيدير": "cornice.util.match_content_type_header",
    "كورنيك_وتيل_فونك_اسم": "cornice.util.func_name",
    "كورنيك_وتيل_كورينت_سيرفيك": "cornice.util.current_service",
    "كورنيك_وتيل_كونتينت_نوع_محمول": "cornice.util.ContentTypePredicate",
    "كورنيك_وتيل_كونتينت_نوع_محمول_فاش": "cornice.util.ContentTypePredicate.phash",
    "كورنيك_وتيل_كونتينت_نوع_محمول_نص": "cornice.util.ContentTypePredicate.text",
    "كورنيك_وتيل_كونتينت_نوع_مطابقات": "cornice.util.content_type_matches",
    "كورنيك_وتيل_هل_نص": "cornice.util.is_string",
    "كورنيك_وتيل_يكستراكت_جسون_بيانات": "cornice.util.extract_json_data",
    "كورنيك_وتيل_يكستراكت_فورم_ورلينكوديد_بيانات": "cornice.util.extract_form_urlencoded_data",
    "كورنيك_يرورس_يرورس": "cornice.errors.Errors",
    "كورنيك_يرورس_يرورس_أضف": "cornice.errors.Errors.add",
    "كورنيك_يرورس_يرورس_فروم_جسون": "cornice.errors.Errors.from_json",
    "كورنيك_يرورس_يرورس_فروم_قائمة": "cornice.errors.Errors.from_list",
    "كورنيك_ينكلوديم": "cornice.includeme",
}

CORNICE_CONSTS = {
    "كورنيك_NO_بيرميسيون_ريكويريد": "cornice.NO_PERMISSION_REQUIRED",
    "كورنيك_بيراميدهوك_NO_بيرميسيون_ريكويريد": "cornice.pyramidhook.NO_PERMISSION_REQUIRED",
}

IMPORT_MODULES = ['cornice', 'cornice.cors', 'cornice.errors', 'cornice.pyramidhook', 'cornice.renderer', 'cornice.resource', 'cornice.service', 'cornice.util', 'cornice.validators']
IMPORT_CHECK = r"(?<![\w.])(?:cornice)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CORNICE_HELP = [
    "# cornice - مكتبة cornice للغة APL",
]

_CORNICE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cornice_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CORNICE_CONSTS:
        return CORNICE_CONSTS[word]
    if word in CORNICE_FUNCS:
        return CORNICE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CORNICE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CORNICE_TOKEN.sub(_cornice_replace, text)
