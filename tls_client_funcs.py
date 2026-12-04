"""مولّد تلقائياً — مكتبة tls_client لـ APL.

مكتبة tls_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tls_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TLS_CLIENT_FUNCS = {
    "تلس_كلينت_اسينك_سيسيونس_اسينك_سيسيون": "tls_client.async_sessions.AsyncSession",
    "تلس_كلينت_اسينك_سيسيونس_اسينك_سيسيون_أغلق": "tls_client.async_sessions.AsyncSession.close",
    "تلس_كلينت_اسينك_سيسيونس_اسينك_سيسيون_احذف": "tls_client.async_sessions.AsyncSession.delete",
    "تلس_كلينت_اسينك_سيسيونس_اسينك_سيسيون_باتش": "tls_client.async_sessions.AsyncSession.patch",
    "تلس_كلينت_اسينك_سيسيونس_اسينك_سيسيون_بوت": "tls_client.async_sessions.AsyncSession.put",
    "تلس_كلينت_اسينك_سيسيونس_اسينك_سيسيون_بوست": "tls_client.async_sessions.AsyncSession.post",
    "تلس_كلينت_اسينك_سيسيونس_اسينك_سيسيون_جلب": "tls_client.async_sessions.AsyncSession.get",
    "تلس_كلينت_اسينك_سيسيونس_اسينك_سيسيون_خيارات": "tls_client.async_sessions.AsyncSession.options",
    "تلس_كلينت_اسينك_سيسيونس_اسينك_سيسيون_رأس": "tls_client.async_sessions.AsyncSession.head",
    "تلس_كلينت_اسينك_سيسيونس_اسينك_سيسيون_يكسيكوت_ريكويست": "tls_client.async_sessions.AsyncSession.execute_request",
    "تلس_كلينت_ريسبونس_بويلد_ريسبونس": "tls_client.response.build_response",
    "تلس_كلينت_ريسبونس_ريسبونس": "tls_client.response.Response",
    "تلس_كلينت_ريسبونس_ريسبونس_جسون": "tls_client.response.Response.json",
    "تلس_كلينت_ستروكتوريس_كاس_ينسينسيتيف_قاموس": "tls_client.structures.CaseInsensitiveDict",
    "تلس_كلينت_ستروكتوريس_كاس_ينسينسيتيف_قاموس_انسخ": "tls_client.structures.CaseInsensitiveDict.copy",
    "تلس_كلينت_ستروكتوريس_كاس_ينسينسيتيف_قاموس_لوير_عناصر": "tls_client.structures.CaseInsensitiveDict.lower_items",
    "تلس_كلينت_سيسيونس_سيسيون": "tls_client.sessions.Session",
    "تلس_كلينت_سيسيونس_سيسيون_أغلق": "tls_client.sessions.Session.close",
    "تلس_كلينت_سيسيونس_سيسيون_احذف": "tls_client.sessions.Session.delete",
    "تلس_كلينت_سيسيونس_سيسيون_باتش": "tls_client.sessions.Session.patch",
    "تلس_كلينت_سيسيونس_سيسيون_بوت": "tls_client.sessions.Session.put",
    "تلس_كلينت_سيسيونس_سيسيون_بوست": "tls_client.sessions.Session.post",
    "تلس_كلينت_سيسيونس_سيسيون_جلب": "tls_client.sessions.Session.get",
    "تلس_كلينت_سيسيونس_سيسيون_خيارات": "tls_client.sessions.Session.options",
    "تلس_كلينت_سيسيونس_سيسيون_رأس": "tls_client.sessions.Session.head",
    "تلس_كلينت_سيسيونس_سيسيون_يكسيكوت_ريكويست": "tls_client.sessions.Session.execute_request",
    "تلس_كلينت_كفي_ديستروي_سيسيون": "tls_client.cffi.destroySession",
    "تلس_كلينت_كفي_ريكويست": "tls_client.cffi.request",
    "تلس_كلينت_كفي_فري_ميموري": "tls_client.cffi.freeMemory",
    "تلس_كلينت_كفي_ليبراري_فيلينام": "tls_client.cffi.library_filename",
    "تلس_كلينت_كوكيس_إنشاء_كوكي": "tls_client.cookies.create_cookie",
    "تلس_كلينت_كوكيس_احذف_كوكي_حسب_اسم": "tls_client.cookies.remove_cookie_by_name",
    "تلس_كلينت_كوكيس_جلب_كوكي_هيدير": "tls_client.cookies.get_cookie_header",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار": "tls_client.cookies.RequestsCookieJar",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار_انسخ": "tls_client.cookies.RequestsCookieJar.copy",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار_جلب": "tls_client.cookies.RequestsCookieJar.get",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار_جلب_بوليسي": "tls_client.cookies.RequestsCookieJar.get_policy",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار_جلب_قاموس": "tls_client.cookies.RequestsCookieJar.get_dict",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار_حدّث": "tls_client.cookies.RequestsCookieJar.update",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار_ضبط": "tls_client.cookies.RequestsCookieJar.set",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار_ضبط_كوكي": "tls_client.cookies.RequestsCookieJar.set_cookie",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار_عناصر": "tls_client.cookies.RequestsCookieJar.items",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار_قائمة_باثس": "tls_client.cookies.RequestsCookieJar.list_paths",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار_قائمة_دومينس": "tls_client.cookies.RequestsCookieJar.list_domains",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار_قيم": "tls_client.cookies.RequestsCookieJar.values",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار_مفاتيح": "tls_client.cookies.RequestsCookieJar.keys",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار_مولتيبل_دومينس": "tls_client.cookies.RequestsCookieJar.multiple_domains",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار_يتيرفالويس": "tls_client.cookies.RequestsCookieJar.itervalues",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار_يتيركيس": "tls_client.cookies.RequestsCookieJar.iterkeys",
    "تلس_كلينت_كوكيس_ريكويستس_كوكي_جار_يتيريتيمس": "tls_client.cookies.RequestsCookieJar.iteritems",
    "تلس_كلينت_كوكيس_كوكي_كونفليكت_خطأ": "tls_client.cookies.CookieConflictError",
    "تلس_كلينت_كوكيس_كوكيجار_فروم_قاموس": "tls_client.cookies.cookiejar_from_dict",
    "تلس_كلينت_كوكيس_موك_ريسبونس": "tls_client.cookies.MockResponse",
    "تلس_كلينت_كوكيس_موك_ريسبونس_جيثيديرس": "tls_client.cookies.MockResponse.getheaders",
    "تلس_كلينت_كوكيس_موك_ريسبونس_معلومات": "tls_client.cookies.MockResponse.info",
    "تلس_كلينت_كوكيس_موك_ريكويست": "tls_client.cookies.MockRequest",
    "تلس_كلينت_كوكيس_موك_ريكويست_أضف_ونريديريكتيد_هيدير": "tls_client.cookies.MockRequest.add_unredirected_header",
    "تلس_كلينت_كوكيس_موك_ريكويست_جلب_جديد_هيديرس": "tls_client.cookies.MockRequest.get_new_headers",
    "تلس_كلينت_كوكيس_موك_ريكويست_جلب_فول_ورل": "tls_client.cookies.MockRequest.get_full_url",
    "تلس_كلينت_كوكيس_موك_ريكويست_جلب_نوع": "tls_client.cookies.MockRequest.get_type",
    "تلس_كلينت_كوكيس_موك_ريكويست_جلب_هوست": "tls_client.cookies.MockRequest.get_host",
    "تلس_كلينت_كوكيس_موك_ريكويست_جلب_هيدير": "tls_client.cookies.MockRequest.get_header",
    "تلس_كلينت_كوكيس_موك_ريكويست_جلب_وريجين_ريق_هوست": "tls_client.cookies.MockRequest.get_origin_req_host",
    "تلس_كلينت_كوكيس_موك_ريكويست_هل_ونفيريفيابل": "tls_client.cookies.MockRequest.is_unverifiable",
    "تلس_كلينت_كوكيس_موك_ريكويست_يملك_هيدير": "tls_client.cookies.MockRequest.has_header",
    "تلس_كلينت_كوكيس_ميرج_كوكيس": "tls_client.cookies.merge_cookies",
    "تلس_كلينت_كوكيس_يكستراكت_كوكيس_إلى_جار": "tls_client.cookies.extract_cookies_to_jar",
    "تلس_كلينت_مولتيبارت_تشوس_باونداري": "tls_client.multipart.choose_boundary",
    "تلس_كلينت_مولتيبارت_ينكود_مولتيبارت": "tls_client.multipart.encode_multipart",
    "تلس_كلينت_يكسيبتيونس_TLS_كلينت_استثناء": "tls_client.exceptions.TLSClientException",
    "تلس_كلينت_يكسيبتيونس_تو_كثير_ريديريكتس": "tls_client.exceptions.TooManyRedirects",
    "تلس_كلينت_يكسيبتيونس_ونسوبورتيد_بلاتفورم_خطأ": "tls_client.exceptions.UnsupportedPlatformError",
}

TLS_CLIENT_CONSTS = {
    "تلس_كلينت_سيسيونس_MAX_ريديريكتس": "tls_client.sessions.MAX_REDIRECTS",
    "تلس_كلينت_كفي_ديبيندينسيس_DIR": "tls_client.cffi.DEPENDENCIES_DIR",
}

IMPORT_MODULES = ['tls_client', 'tls_client.async_sessions', 'tls_client.cffi', 'tls_client.cookies', 'tls_client.exceptions', 'tls_client.multipart', 'tls_client.response', 'tls_client.sessions', 'tls_client.structures']
IMPORT_CHECK = r"(?<![\w.])(?:tls_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TLS_CLIENT_HELP = [
    "# tls_client - مكتبة tls_client للغة APL",
]

_TLS_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tls_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TLS_CLIENT_CONSTS:
        return TLS_CLIENT_CONSTS[word]
    if word in TLS_CLIENT_FUNCS:
        return TLS_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TLS_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TLS_CLIENT_TOKEN.sub(_tls_client_replace, text)
