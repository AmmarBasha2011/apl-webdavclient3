"""مولّد تلقائياً — مكتبة webdavclient3 لـ APL.

مكتبة webdav3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية webdav3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WEBDAVCLIENT3_FUNCS = {
    "ويبداف_3_كلينت_جلب_خيارات": "webdav3.client.get_options",
    "ويبداف_3_كلينت_ريساورك": "webdav3.client.Resource",
    "ويبداف_3_كلينت_ريساورك_اقرأ": "webdav3.client.Resource.read",
    "ويبداف_3_كلينت_ريساورك_اقرأ_اسينك": "webdav3.client.Resource.read_async",
    "ويبداف_3_كلينت_ريساورك_اقرأ_فروم": "webdav3.client.Resource.read_from",
    "ويبداف_3_كلينت_ريساورك_اكتب": "webdav3.client.Resource.write",
    "ويبداف_3_كلينت_ريساورك_اكتب_إلى": "webdav3.client.Resource.write_to",
    "ويبداف_3_كلينت_ريساورك_اكتب_اسينك": "webdav3.client.Resource.write_async",
    "ويبداف_3_كلينت_ريساورك_انسخ": "webdav3.client.Resource.copy",
    "ويبداف_3_كلينت_ريساورك_بوبليش": "webdav3.client.Resource.publish",
    "ويبداف_3_كلينت_ريساورك_تشيك": "webdav3.client.Resource.check",
    "ويبداف_3_كلينت_ريساورك_جلب_بروبيرتي": "webdav3.client.Resource.get_property",
    "ويبداف_3_كلينت_ريساورك_رينام": "webdav3.client.Resource.rename",
    "ويبداف_3_كلينت_ريساورك_ضبط_بروبيرتي": "webdav3.client.Resource.set_property",
    "ويبداف_3_كلينت_ريساورك_كلين": "webdav3.client.Resource.clean",
    "ويبداف_3_كلينت_ريساورك_معلومات": "webdav3.client.Resource.info",
    "ويبداف_3_كلينت_ريساورك_موف": "webdav3.client.Resource.move",
    "ويبداف_3_كلينت_ريساورك_هل_دير": "webdav3.client.Resource.is_dir",
    "ويبداف_3_كلينت_ريساورك_ونبوبليش": "webdav3.client.Resource.unpublish",
    "ويبداف_3_كلينت_قفل_كلينت": "webdav3.client.LockClient",
    "ويبداف_3_كلينت_قفل_كلينت_جلب_هيديرس": "webdav3.client.LockClient.get_headers",
    "ويبداف_3_كلينت_كلينت": "webdav3.client.Client",
    "ويبداف_3_كلينت_كلينت_انسخ": "webdav3.client.Client.copy",
    "ويبداف_3_كلينت_كلينت_بوش": "webdav3.client.Client.push",
    "ويبداف_3_كلينت_كلينت_بول": "webdav3.client.Client.pull",
    "ويبداف_3_كلينت_كلينت_تزامن": "webdav3.client.Client.sync",
    "ويبداف_3_كلينت_كلينت_تشيك": "webdav3.client.Client.check",
    "ويبداف_3_كلينت_كلينت_جلب_بروبيرتي": "webdav3.client.Client.get_property",
    "ويبداف_3_كلينت_كلينت_جلب_فول_مسار": "webdav3.client.Client.get_full_path",
    "ويبداف_3_كلينت_كلينت_جلب_هيديرس": "webdav3.client.Client.get_headers",
    "ويبداف_3_كلينت_كلينت_جلب_ورل": "webdav3.client.Client.get_url",
    "ويبداف_3_كلينت_كلينت_دونلود": "webdav3.client.Client.download",
    "ويبداف_3_كلينت_كلينت_دونلود_اسينك": "webdav3.client.Client.download_async",
    "ويبداف_3_كلينت_كلينت_دونلود_تزامن": "webdav3.client.Client.download_sync",
    "ويبداف_3_كلينت_كلينت_دونلود_تكرار": "webdav3.client.Client.download_iter",
    "ويبداف_3_كلينت_كلينت_دونلود_ديريكتوري": "webdav3.client.Client.download_directory",
    "ويبداف_3_كلينت_كلينت_دونلود_فروم": "webdav3.client.Client.download_from",
    "ويبداف_3_كلينت_كلينت_دونلود_ملف": "webdav3.client.Client.download_file",
    "ويبداف_3_كلينت_كلينت_ريساورك": "webdav3.client.Client.resource",
    "ويبداف_3_كلينت_كلينت_ضبط_بروبيرتي": "webdav3.client.Client.set_property",
    "ويبداف_3_كلينت_كلينت_ضبط_بروبيرتي_باتش": "webdav3.client.Client.set_property_batch",
    "ويبداف_3_كلينت_كلينت_فاليد": "webdav3.client.Client.valid",
    "ويبداف_3_كلينت_كلينت_فري": "webdav3.client.Client.free",
    "ويبداف_3_كلينت_كلينت_قائمة": "webdav3.client.Client.list",
    "ويبداف_3_كلينت_كلينت_قفل": "webdav3.client.Client.lock",
    "ويبداف_3_كلينت_كلينت_كلين": "webdav3.client.Client.clean",
    "ويبداف_3_كلينت_كلينت_معلومات": "webdav3.client.Client.info",
    "ويبداف_3_كلينت_كلينت_مكدير": "webdav3.client.Client.mkdir",
    "ويبداف_3_كلينت_كلينت_موف": "webdav3.client.Client.move",
    "ويبداف_3_كلينت_كلينت_هل_دير": "webdav3.client.Client.is_dir",
    "ويبداف_3_كلينت_كلينت_هل_لوكال_مور_ريسينت": "webdav3.client.Client.is_local_more_recent",
    "ويبداف_3_كلينت_كلينت_وبلود": "webdav3.client.Client.upload",
    "ويبداف_3_كلينت_كلينت_وبلود_إلى": "webdav3.client.Client.upload_to",
    "ويبداف_3_كلينت_كلينت_وبلود_اسينك": "webdav3.client.Client.upload_async",
    "ويبداف_3_كلينت_كلينت_وبلود_تزامن": "webdav3.client.Client.upload_sync",
    "ويبداف_3_كلينت_كلينت_وبلود_تكرار": "webdav3.client.Client.upload_iter",
    "ويبداف_3_كلينت_كلينت_وبلود_ديريكتوري": "webdav3.client.Client.upload_directory",
    "ويبداف_3_كلينت_كلينت_وبلود_ملف": "webdav3.client.Client.upload_file",
    "ويبداف_3_كلينت_كلينت_يكسيكوت_ريكويست": "webdav3.client.Client.execute_request",
    "ويبداف_3_كلينت_ليستدير": "webdav3.client.listdir",
    "ويبداف_3_كلينت_وراب_كونيكتيون_خطأ": "webdav3.client.wrap_connection_error",
    "ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس": "webdav3.client.WebDavXmlUtils",
    "ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_إنشاء_جلب_بروبيرتي_ريكويست_كونتينت": "webdav3.client.WebDavXmlUtils.create_get_property_request_content",
    "ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_إنشاء_ضبط_بروبيرتي_باتش_ريكويست_كونتينت": "webdav3.client.WebDavXmlUtils.create_set_property_batch_request_content",
    "ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_إنشاء_فري_سباك_ريكويست_كونتينت": "webdav3.client.WebDavXmlUtils.create_free_space_request_content",
    "ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_بارس_جلب_بروبيرتي_ريسبونس": "webdav3.client.WebDavXmlUtils.parse_get_property_response",
    "ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_بارس_جلب_قائمة_ريسبونس": "webdav3.client.WebDavXmlUtils.parse_get_list_response",
    "ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_بارس_جلب_قائمة_معلومات_ريسبونس": "webdav3.client.WebDavXmlUtils.parse_get_list_info_response",
    "ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_بارس_فري_سباك_ريسبونس": "webdav3.client.WebDavXmlUtils.parse_free_space_response",
    "ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_بارس_معلومات_ريسبونس": "webdav3.client.WebDavXmlUtils.parse_info_response",
    "ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_بارس_هل_دير_ريسبونس": "webdav3.client.WebDavXmlUtils.parse_is_dir_response",
    "ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_جلب_معلومات_فروم_ريسبونس": "webdav3.client.WebDavXmlUtils.get_info_from_response",
    "ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_يتري_إلى_نص": "webdav3.client.WebDavXmlUtils.etree_to_string",
    "ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_يكستراكت_ريسبونس_فور_مسار": "webdav3.client.WebDavXmlUtils.extract_response_for_path",
    "ويبداف_3_كونيكتيون_كونيكتيون_سيتينجس": "webdav3.connection.ConnectionSettings",
    "ويبداف_3_كونيكتيون_كونيكتيون_سيتينجس_فاليد": "webdav3.connection.ConnectionSettings.valid",
    "ويبداف_3_كونيكتيون_كونيكتيون_سيتينجس_هل_فاليد": "webdav3.connection.ConnectionSettings.is_valid",
    "ويبداف_3_كونيكتيون_ويب_DAV_سيتينجس": "webdav3.connection.WebDAVSettings",
    "ويبداف_3_كونيكتيون_ويب_DAV_سيتينجس_هل_فاليد": "webdav3.connection.WebDAVSettings.is_valid",
    "ويبداف_3_ورن_ورن": "webdav3.urn.Urn",
    "ويبداف_3_ورن_ورن_بارينت": "webdav3.urn.Urn.parent",
    "ويبداف_3_ورن_ورن_فيلينام": "webdav3.urn.Urn.filename",
    "ويبداف_3_ورن_ورن_كوت": "webdav3.urn.Urn.quote",
    "ويبداف_3_ورن_ورن_كومبار_مسار": "webdav3.urn.Urn.compare_path",
    "ويبداف_3_ورن_ورن_مسار": "webdav3.urn.Urn.path",
    "ويبداف_3_ورن_ورن_نورماليز_مسار": "webdav3.urn.Urn.normalize_path",
    "ويبداف_3_ورن_ورن_نيستينج_ليفيل": "webdav3.urn.Urn.nesting_level",
    "ويبداف_3_ورن_ورن_هل_دير": "webdav3.urn.Urn.is_dir",
    "ويبداف_3_يكسيبتيونس_خيار_نوت_فاليد": "webdav3.exceptions.OptionNotValid",
    "ويبداف_3_يكسيبتيونس_ريساورك_لوكيد": "webdav3.exceptions.ResourceLocked",
    "ويبداف_3_يكسيبتيونس_ريسبونس_خطأ_كود": "webdav3.exceptions.ResponseErrorCode",
    "ويبداف_3_يكسيبتيونس_ريموت_بارينت_نوت_فاوند": "webdav3.exceptions.RemoteParentNotFound",
    "ويبداف_3_يكسيبتيونس_ريموت_ريساورك_نوت_فاوند": "webdav3.exceptions.RemoteResourceNotFound",
    "ويبداف_3_يكسيبتيونس_سيرتيفيكات_نوت_فاليد": "webdav3.exceptions.CertificateNotValid",
    "ويبداف_3_يكسيبتيونس_كونيكتيون_استثناء": "webdav3.exceptions.ConnectionException",
    "ويبداف_3_يكسيبتيونس_لوكال_ريساورك_نوت_فاوند": "webdav3.exceptions.LocalResourceNotFound",
    "ويبداف_3_يكسيبتيونس_ميثود_نوت_سوبورتيد": "webdav3.exceptions.MethodNotSupported",
    "ويبداف_3_يكسيبتيونس_نو_كونيكتيون": "webdav3.exceptions.NoConnection",
    "ويبداف_3_يكسيبتيونس_نوت_فاليد": "webdav3.exceptions.NotValid",
    "ويبداف_3_يكسيبتيونس_نوت_فاوند": "webdav3.exceptions.NotFound",
    "ويبداف_3_يكسيبتيونس_نوت_كونيكتيون": "webdav3.exceptions.NotConnection",
    "ويبداف_3_يكسيبتيونس_نوت_يناوغ_سباك": "webdav3.exceptions.NotEnoughSpace",
    "ويبداف_3_يكسيبتيونس_ويب_داف_استثناء": "webdav3.exceptions.WebDavException",
}

WEBDAVCLIENT3_CONSTS = {
}

IMPORT_MODULES = ['webdav3', 'webdav3.client', 'webdav3.connection', 'webdav3.exceptions', 'webdav3.urn']
IMPORT_CHECK = r"(?<![\w.])(?:webdav3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WEBDAVCLIENT3_HELP = [
    "# webdavclient3 - مكتبة webdav3 للغة APL",
]

_WEBDAVCLIENT3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _webdavclient3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WEBDAVCLIENT3_CONSTS:
        return WEBDAVCLIENT3_CONSTS[word]
    if word in WEBDAVCLIENT3_FUNCS:
        return WEBDAVCLIENT3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WEBDAVCLIENT3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WEBDAVCLIENT3_TOKEN.sub(_webdavclient3_replace, text)
