"""مولّد تلقائياً — مكتبة wink_sdk_ping لـ APL.

مكتبة wink_sdk_ping للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wink_sdk_ping، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WINK_SDK_PING_FUNCS = {
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي": "wink_sdk_ping.api.acl_api.ACLApi",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_احذف_ادمين_هيلو": "wink_sdk_ping.api.acl_api.ACLApi.delete_admin_hello",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_احذف_ادمين_هيلو_ويث_هتب_معلومات": "wink_sdk_ping.api.acl_api.ACLApi.delete_admin_hello_with_http_info",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_احذف_ادمين_هيلو_ويثاوت_بريلود_كونتينت": "wink_sdk_ping.api.acl_api.ACLApi.delete_admin_hello_without_preload_content",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_احذف_هيلو": "wink_sdk_ping.api.acl_api.ACLApi.delete_hello",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_احذف_هيلو_ويث_هتب_معلومات": "wink_sdk_ping.api.acl_api.ACLApi.delete_hello_with_http_info",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_احذف_هيلو_ويثاوت_بريلود_كونتينت": "wink_sdk_ping.api.acl_api.ACLApi.delete_hello_without_preload_content",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_باتش_ادمين_هيلو": "wink_sdk_ping.api.acl_api.ACLApi.patch_admin_hello",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_باتش_ادمين_هيلو_ويث_هتب_معلومات": "wink_sdk_ping.api.acl_api.ACLApi.patch_admin_hello_with_http_info",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_باتش_ادمين_هيلو_ويثاوت_بريلود_كونتينت": "wink_sdk_ping.api.acl_api.ACLApi.patch_admin_hello_without_preload_content",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_باتش_هيلو": "wink_sdk_ping.api.acl_api.ACLApi.patch_hello",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_باتش_هيلو_ويث_هتب_معلومات": "wink_sdk_ping.api.acl_api.ACLApi.patch_hello_with_http_info",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_باتش_هيلو_ويثاوت_بريلود_كونتينت": "wink_sdk_ping.api.acl_api.ACLApi.patch_hello_without_preload_content",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_بوت_ادمين_هيلو": "wink_sdk_ping.api.acl_api.ACLApi.put_admin_hello",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_بوت_ادمين_هيلو_ويث_هتب_معلومات": "wink_sdk_ping.api.acl_api.ACLApi.put_admin_hello_with_http_info",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_بوت_ادمين_هيلو_ويثاوت_بريلود_كونتينت": "wink_sdk_ping.api.acl_api.ACLApi.put_admin_hello_without_preload_content",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_بوت_هيلو": "wink_sdk_ping.api.acl_api.ACLApi.put_hello",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_بوت_هيلو_ويث_هتب_معلومات": "wink_sdk_ping.api.acl_api.ACLApi.put_hello_with_http_info",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_بوت_هيلو_ويثاوت_بريلود_كونتينت": "wink_sdk_ping.api.acl_api.ACLApi.put_hello_without_preload_content",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_بوست_ادمين_هيلو": "wink_sdk_ping.api.acl_api.ACLApi.post_admin_hello",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_بوست_ادمين_هيلو_ويث_هتب_معلومات": "wink_sdk_ping.api.acl_api.ACLApi.post_admin_hello_with_http_info",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_بوست_ادمين_هيلو_ويثاوت_بريلود_كونتينت": "wink_sdk_ping.api.acl_api.ACLApi.post_admin_hello_without_preload_content",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_بوست_هيلو": "wink_sdk_ping.api.acl_api.ACLApi.post_hello",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_بوست_هيلو_ويث_هتب_معلومات": "wink_sdk_ping.api.acl_api.ACLApi.post_hello_with_http_info",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_بوست_هيلو_ويثاوت_بريلود_كونتينت": "wink_sdk_ping.api.acl_api.ACLApi.post_hello_without_preload_content",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_جلب_ادمين_هيلو": "wink_sdk_ping.api.acl_api.ACLApi.get_admin_hello",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_جلب_ادمين_هيلو_ويث_هتب_معلومات": "wink_sdk_ping.api.acl_api.ACLApi.get_admin_hello_with_http_info",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_جلب_ادمين_هيلو_ويثاوت_بريلود_كونتينت": "wink_sdk_ping.api.acl_api.ACLApi.get_admin_hello_without_preload_content",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_جلب_هيلو": "wink_sdk_ping.api.acl_api.ACLApi.get_hello",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_جلب_هيلو_ويث_هتب_معلومات": "wink_sdk_ping.api.acl_api.ACLApi.get_hello_with_http_info",
    "وينك_سدك_بينج_ابي_اكل_ابي_ACL_ابي_جلب_هيلو_ويثاوت_بريلود_كونتينت": "wink_sdk_ping.api.acl_api.ACLApi.get_hello_without_preload_content",
    "وينك_سدك_بينج_ابي_بينج_ابي_بينج_ابي": "wink_sdk_ping.api.ping_api.PingApi",
    "وينك_سدك_بينج_ابي_بينج_ابي_بينج_ابي_بينج": "wink_sdk_ping.api.ping_api.PingApi.ping",
    "وينك_سدك_بينج_ابي_بينج_ابي_بينج_ابي_بينج_ويث_هتب_معلومات": "wink_sdk_ping.api.ping_api.PingApi.ping_with_http_info",
    "وينك_سدك_بينج_ابي_بينج_ابي_بينج_ابي_بينج_ويثاوت_بريلود_كونتينت": "wink_sdk_ping.api.ping_api.PingApi.ping_without_preload_content",
    "وينك_سدك_بينج_ابي_ريسبونس_ابي_ريسبونس": "wink_sdk_ping.api_response.ApiResponse",
    "وينك_سدك_بينج_ابي_كلينت_ابي_كلينت": "wink_sdk_ping.api_client.ApiClient",
    "وينك_سدك_بينج_ابي_كلينت_ابي_كلينت_استدعاء_ابي": "wink_sdk_ping.api_client.ApiClient.call_api",
    "وينك_سدك_بينج_ابي_كلينت_ابي_كلينت_بارام_سيرياليز": "wink_sdk_ping.api_client.ApiClient.param_serialize",
    "وينك_سدك_بينج_ابي_كلينت_ابي_كلينت_باراميتيرس_إلى_توبليس": "wink_sdk_ping.api_client.ApiClient.parameters_to_tuples",
    "وينك_سدك_بينج_ابي_كلينت_ابي_كلينت_باراميتيرس_إلى_ورل_كويري": "wink_sdk_ping.api_client.ApiClient.parameters_to_url_query",
    "وينك_سدك_بينج_ابي_كلينت_ابي_كلينت_جلب_افتراضي": "wink_sdk_ping.api_client.ApiClient.get_default",
    "وينك_سدك_بينج_ابي_كلينت_ابي_كلينت_حدّث_بارامس_فور_اوث": "wink_sdk_ping.api_client.ApiClient.update_params_for_auth",
    "وينك_سدك_بينج_ابي_كلينت_ابي_كلينت_ديسيرياليز": "wink_sdk_ping.api_client.ApiClient.deserialize",
    "وينك_سدك_بينج_ابي_كلينت_ابي_كلينت_ريسبونس_ديسيرياليز": "wink_sdk_ping.api_client.ApiClient.response_deserialize",
    "وينك_سدك_بينج_ابي_كلينت_ابي_كلينت_سانيتيز_فور_سيرياليزاتيون": "wink_sdk_ping.api_client.ApiClient.sanitize_for_serialization",
    "وينك_سدك_بينج_ابي_كلينت_ابي_كلينت_سيليكت_هيدير_اكسيبت": "wink_sdk_ping.api_client.ApiClient.select_header_accept",
    "وينك_سدك_بينج_ابي_كلينت_ابي_كلينت_سيليكت_هيدير_كونتينت_نوع": "wink_sdk_ping.api_client.ApiClient.select_header_content_type",
    "وينك_سدك_بينج_ابي_كلينت_ابي_كلينت_ضبط_افتراضي": "wink_sdk_ping.api_client.ApiClient.set_default",
    "وينك_سدك_بينج_ابي_كلينت_ابي_كلينت_ضبط_افتراضي_هيدير": "wink_sdk_ping.api_client.ApiClient.set_default_header",
    "وينك_سدك_بينج_ابي_كلينت_ابي_كلينت_فيليس_باراميتيرس": "wink_sdk_ping.api_client.ApiClient.files_parameters",
    "وينك_سدك_بينج_ريست_REST_ريسبونس": "wink_sdk_ping.rest.RESTResponse",
    "وينك_سدك_بينج_ريست_REST_ريسبونس_اقرأ": "wink_sdk_ping.rest.RESTResponse.read",
    "وينك_سدك_بينج_ريست_REST_ريسبونس_جيثيدير": "wink_sdk_ping.rest.RESTResponse.getheader",
    "وينك_سدك_بينج_ريست_REST_ريسبونس_جيثيديرس": "wink_sdk_ping.rest.RESTResponse.getheaders",
    "وينك_سدك_بينج_ريست_REST_كلينت_وبجيكت": "wink_sdk_ping.rest.RESTClientObject",
    "وينك_سدك_بينج_ريست_REST_كلينت_وبجيكت_ريكويست": "wink_sdk_ping.rest.RESTClientObject.request",
    "وينك_سدك_بينج_ريست_هل_سوكس_بروكسي_ورل": "wink_sdk_ping.rest.is_socks_proxy_url",
    "وينك_سدك_بينج_كونفيجوراتيون_API_مفتاح_اوث_سيتينج": "wink_sdk_ping.configuration.APIKeyAuthSetting",
    "وينك_سدك_بينج_كونفيجوراتيون_HTTP_سيجناتور_اوث_سيتينج": "wink_sdk_ping.configuration.HTTPSignatureAuthSetting",
    "وينك_سدك_بينج_كونفيجوراتيون_O_اوث_2_اوث_سيتينج": "wink_sdk_ping.configuration.OAuth2AuthSetting",
    "وينك_سدك_بينج_كونفيجوراتيون_اوث_سيتينجس": "wink_sdk_ping.configuration.AuthSettings",
    "وينك_سدك_بينج_كونفيجوراتيون_باسيك_اوث_سيتينج": "wink_sdk_ping.configuration.BasicAuthSetting",
    "وينك_سدك_بينج_كونفيجوراتيون_بيرير_اوث_سيتينج": "wink_sdk_ping.configuration.BearerAuthSetting",
    "وينك_سدك_بينج_كونفيجوراتيون_بيرير_فورمات_اوث_سيتينج": "wink_sdk_ping.configuration.BearerFormatAuthSetting",
    "وينك_سدك_بينج_كونفيجوراتيون_جينيريك_اوث_سيتينج": "wink_sdk_ping.configuration.GenericAuthSetting",
    "وينك_سدك_بينج_كونفيجوراتيون_كونفيجوراتيون": "wink_sdk_ping.configuration.Configuration",
    "وينك_سدك_بينج_كونفيجوراتيون_كونفيجوراتيون_إلى_ديبوج_ريبورت": "wink_sdk_ping.configuration.Configuration.to_debug_report",
    "وينك_سدك_بينج_كونفيجوراتيون_كونفيجوراتيون_اوث_سيتينجس": "wink_sdk_ping.configuration.Configuration.auth_settings",
    "وينك_سدك_بينج_كونفيجوراتيون_كونفيجوراتيون_جلب_ابي_مفتاح_ويث_بريفيكس": "wink_sdk_ping.configuration.Configuration.get_api_key_with_prefix",
    "وينك_سدك_بينج_كونفيجوراتيون_كونفيجوراتيون_جلب_افتراضي": "wink_sdk_ping.configuration.Configuration.get_default",
    "وينك_سدك_بينج_كونفيجوراتيون_كونفيجوراتيون_جلب_افتراضي_انسخ": "wink_sdk_ping.configuration.Configuration.get_default_copy",
    "وينك_سدك_بينج_كونفيجوراتيون_كونفيجوراتيون_جلب_باسيك_اوث_توكين": "wink_sdk_ping.configuration.Configuration.get_basic_auth_token",
    "وينك_سدك_بينج_كونفيجوراتيون_كونفيجوراتيون_جلب_هوست_سيتينجس": "wink_sdk_ping.configuration.Configuration.get_host_settings",
    "وينك_سدك_بينج_كونفيجوراتيون_كونفيجوراتيون_جلب_هوست_فروم_سيتينجس": "wink_sdk_ping.configuration.Configuration.get_host_from_settings",
    "وينك_سدك_بينج_كونفيجوراتيون_كونفيجوراتيون_ضبط_افتراضي": "wink_sdk_ping.configuration.Configuration.set_default",
    "وينك_سدك_بينج_كونفيجوراتيون_هوست_سيتينج": "wink_sdk_ping.configuration.HostSetting",
    "وينك_سدك_بينج_كونفيجوراتيون_هوست_سيتينج_فاريابل": "wink_sdk_ping.configuration.HostSettingVariable",
    "وينك_سدك_بينج_موديلس_بينج_400_ريسبونس_بينج_400_ريسبونس": "wink_sdk_ping.models.ping400_response.Ping400Response",
    "وينك_سدك_بينج_موديلس_بينج_400_ريسبونس_بينج_400_ريسبونس_إلى_جسون": "wink_sdk_ping.models.ping400_response.Ping400Response.to_json",
    "وينك_سدك_بينج_موديلس_بينج_400_ريسبونس_بينج_400_ريسبونس_إلى_قاموس": "wink_sdk_ping.models.ping400_response.Ping400Response.to_dict",
    "وينك_سدك_بينج_موديلس_بينج_400_ريسبونس_بينج_400_ريسبونس_إلى_نص": "wink_sdk_ping.models.ping400_response.Ping400Response.to_str",
    "وينك_سدك_بينج_موديلس_بينج_400_ريسبونس_بينج_400_ريسبونس_اكتوال_ينستانك_موست_فاليدات_ونيوف": "wink_sdk_ping.models.ping400_response.Ping400Response.actual_instance_must_validate_oneof",
    "وينك_سدك_بينج_موديلس_بينج_400_ريسبونس_بينج_400_ريسبونس_فروم_جسون": "wink_sdk_ping.models.ping400_response.Ping400Response.from_json",
    "وينك_سدك_بينج_موديلس_بينج_400_ريسبونس_بينج_400_ريسبونس_فروم_قاموس": "wink_sdk_ping.models.ping400_response.Ping400Response.from_dict",
    "وينك_سدك_بينج_موديلس_جلب_هيلو_400_ريسبونس_جلب_هيلو_400_ريسبونس": "wink_sdk_ping.models.get_hello400_response.GetHello400Response",
    "وينك_سدك_بينج_موديلس_جلب_هيلو_400_ريسبونس_جلب_هيلو_400_ريسبونس_إلى_جسون": "wink_sdk_ping.models.get_hello400_response.GetHello400Response.to_json",
    "وينك_سدك_بينج_موديلس_جلب_هيلو_400_ريسبونس_جلب_هيلو_400_ريسبونس_إلى_قاموس": "wink_sdk_ping.models.get_hello400_response.GetHello400Response.to_dict",
    "وينك_سدك_بينج_موديلس_جلب_هيلو_400_ريسبونس_جلب_هيلو_400_ريسبونس_إلى_نص": "wink_sdk_ping.models.get_hello400_response.GetHello400Response.to_str",
    "وينك_سدك_بينج_موديلس_جلب_هيلو_400_ريسبونس_جلب_هيلو_400_ريسبونس_اكتوال_ينستانك_موست_فاليدات_ونيوف": "wink_sdk_ping.models.get_hello400_response.GetHello400Response.actual_instance_must_validate_oneof",
    "وينك_سدك_بينج_موديلس_جلب_هيلو_400_ريسبونس_جلب_هيلو_400_ريسبونس_فروم_جسون": "wink_sdk_ping.models.get_hello400_response.GetHello400Response.from_json",
    "وينك_سدك_بينج_موديلس_جلب_هيلو_400_ريسبونس_جلب_هيلو_400_ريسبونس_فروم_قاموس": "wink_sdk_ping.models.get_hello400_response.GetHello400Response.from_dict",
    "وينك_سدك_بينج_موديلس_جينيريك_خطأ_ميساج_جينيريك_خطأ_ميساج": "wink_sdk_ping.models.generic_error_message.GenericErrorMessage",
    "وينك_سدك_بينج_موديلس_جينيريك_خطأ_ميساج_جينيريك_خطأ_ميساج_إلى_جسون": "wink_sdk_ping.models.generic_error_message.GenericErrorMessage.to_json",
    "وينك_سدك_بينج_موديلس_جينيريك_خطأ_ميساج_جينيريك_خطأ_ميساج_إلى_قاموس": "wink_sdk_ping.models.generic_error_message.GenericErrorMessage.to_dict",
    "وينك_سدك_بينج_موديلس_جينيريك_خطأ_ميساج_جينيريك_خطأ_ميساج_إلى_نص": "wink_sdk_ping.models.generic_error_message.GenericErrorMessage.to_str",
    "وينك_سدك_بينج_موديلس_جينيريك_خطأ_ميساج_جينيريك_خطأ_ميساج_فروم_جسون": "wink_sdk_ping.models.generic_error_message.GenericErrorMessage.from_json",
    "وينك_سدك_بينج_موديلس_جينيريك_خطأ_ميساج_جينيريك_خطأ_ميساج_فروم_قاموس": "wink_sdk_ping.models.generic_error_message.GenericErrorMessage.from_dict",
    "وينك_سدك_بينج_يكسيبتيونس_ابي_اتريبوت_خطأ": "wink_sdk_ping.exceptions.ApiAttributeError",
    "وينك_سدك_بينج_يكسيبتيونس_ابي_استثناء": "wink_sdk_ping.exceptions.ApiException",
    "وينك_سدك_بينج_يكسيبتيونس_ابي_استثناء_فروم_ريسبونس": "wink_sdk_ping.exceptions.ApiException.from_response",
    "وينك_سدك_بينج_يكسيبتيونس_ابي_قيمة_خطأ": "wink_sdk_ping.exceptions.ApiValueError",
    "وينك_سدك_بينج_يكسيبتيونس_ابي_مفتاح_خطأ": "wink_sdk_ping.exceptions.ApiKeyError",
    "وينك_سدك_بينج_يكسيبتيونس_ابي_نوع_خطأ": "wink_sdk_ping.exceptions.ApiTypeError",
    "وينك_سدك_بينج_يكسيبتيونس_افتح_ابي_استثناء": "wink_sdk_ping.exceptions.OpenApiException",
    "وينك_سدك_بينج_يكسيبتيونس_باد_ريكويست_استثناء": "wink_sdk_ping.exceptions.BadRequestException",
    "وينك_سدك_بينج_يكسيبتيونس_ريندير_مسار": "wink_sdk_ping.exceptions.render_path",
    "وينك_سدك_بينج_يكسيبتيونس_سيرفيك_استثناء": "wink_sdk_ping.exceptions.ServiceException",
    "وينك_سدك_بينج_يكسيبتيونس_فوربيدين_استثناء": "wink_sdk_ping.exceptions.ForbiddenException",
    "وينك_سدك_بينج_يكسيبتيونس_كونفليكت_استثناء": "wink_sdk_ping.exceptions.ConflictException",
    "وينك_سدك_بينج_يكسيبتيونس_نوت_فاوند_استثناء": "wink_sdk_ping.exceptions.NotFoundException",
    "وينك_سدك_بينج_يكسيبتيونس_وناوثوريزيد_استثناء": "wink_sdk_ping.exceptions.UnauthorizedException",
    "وينك_سدك_بينج_يكسيبتيونس_ونبروسيسابل_ينتيتي_استثناء": "wink_sdk_ping.exceptions.UnprocessableEntityException",
}

WINK_SDK_PING_CONSTS = {
}

IMPORT_MODULES = ['wink_sdk_ping', 'wink_sdk_ping.api.acl_api', 'wink_sdk_ping.api.ping_api', 'wink_sdk_ping.api_client', 'wink_sdk_ping.api_response', 'wink_sdk_ping.configuration', 'wink_sdk_ping.exceptions', 'wink_sdk_ping.models.generic_error_message', 'wink_sdk_ping.models.get_hello400_response', 'wink_sdk_ping.models.ping400_response', 'wink_sdk_ping.rest']
IMPORT_CHECK = r"(?<![\w.])(?:wink_sdk_ping)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WINK_SDK_PING_HELP = [
    "# wink_sdk_ping - مكتبة wink_sdk_ping للغة APL",
]

_WINK_SDK_PING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wink_sdk_ping_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WINK_SDK_PING_CONSTS:
        return WINK_SDK_PING_CONSTS[word]
    if word in WINK_SDK_PING_FUNCS:
        return WINK_SDK_PING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WINK_SDK_PING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WINK_SDK_PING_TOKEN.sub(_wink_sdk_ping_replace, text)
