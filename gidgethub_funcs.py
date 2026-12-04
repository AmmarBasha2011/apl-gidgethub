"""مولّد تلقائياً — مكتبة gidgethub لـ APL.

مكتبة gidgethub للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gidgethub، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GIDGETHUB_FUNCS = {
    "جيدجيثوب_HTTP_استثناء": "gidgethub.HTTPException",
    "جيدجيثوب_ابس_جلب_جوت": "gidgethub.apps.get_jwt",
    "جيدجيثوب_ابس_جلب_ينستالاتيون_اكسيس_توكين": "gidgethub.apps.get_installation_access_token",
    "جيدجيثوب_ابك_جيت_هوب_API": "gidgethub.abc.GitHubAPI",
    "جيدجيثوب_ابك_جيت_هوب_API_احذف": "gidgethub.abc.GitHubAPI.delete",
    "جيدجيثوب_ابك_جيت_هوب_API_باتش": "gidgethub.abc.GitHubAPI.patch",
    "جيدجيثوب_ابك_جيت_هوب_API_بوت": "gidgethub.abc.GitHubAPI.put",
    "جيدجيثوب_ابك_جيت_هوب_API_بوست": "gidgethub.abc.GitHubAPI.post",
    "جيدجيثوب_ابك_جيت_هوب_API_جرافقل": "gidgethub.abc.GitHubAPI.graphql",
    "جيدجيثوب_ابك_جيت_هوب_API_جيتستاتوس": "gidgethub.abc.GitHubAPI.getstatus",
    "جيدجيثوب_ابك_جيت_هوب_API_جيتيتير": "gidgethub.abc.GitHubAPI.getiter",
    "جيدجيثوب_ابك_جيت_هوب_API_جيتيتيم": "gidgethub.abc.GitHubAPI.getitem",
    "جيدجيثوب_ابك_جيت_هوب_API_ماناج_معدل_حد": "gidgethub.abc.GitHubAPI.manage_rate_limit",
    "جيدجيثوب_ابك_جيت_هوب_API_نوم": "gidgethub.abc.GitHubAPI.sleep",
    "جيدجيثوب_ابك_جيت_هوب_API_هاندل_معدل_حد_خطأ": "gidgethub.abc.GitHubAPI.handle_rate_limit_error",
    "جيدجيثوب_اكتيونس_ادباث": "gidgethub.actions.addpath",
    "جيدجيثوب_اكتيونس_سيتينف": "gidgethub.actions.setenv",
    "جيدجيثوب_اكتيونس_كوماند": "gidgethub.actions.command",
    "جيدجيثوب_باد_جراف_QL_ريكويست": "gidgethub.BadGraphQLRequest",
    "جيدجيثوب_باد_ريكويست": "gidgethub.BadRequest",
    "جيدجيثوب_باد_ريكويست_ونكنون_خطأ": "gidgethub.BadRequestUnknownError",
    "جيدجيثوب_تورنادو_جيت_هوب_API": "gidgethub.tornado.GitHubAPI",
    "جيدجيثوب_تورنادو_جيت_هوب_API_نوم": "gidgethub.tornado.GitHubAPI.sleep",
    "جيدجيثوب_جراف_QL_استثناء": "gidgethub.GraphQLException",
    "جيدجيثوب_جراف_QL_اوثوريزاتيون_فيلور": "gidgethub.GraphQLAuthorizationFailure",
    "جيدجيثوب_جراف_QL_ريسبونس_نوع_خطأ": "gidgethub.GraphQLResponseTypeError",
    "جيدجيثوب_جيت_هوب_استثناء": "gidgethub.GitHubException",
    "جيدجيثوب_جيت_هوب_بروكين": "gidgethub.GitHubBroken",
    "جيدجيثوب_راوتينج_راوتير": "gidgethub.routing.Router",
    "جيدجيثوب_راوتينج_راوتير_أضف": "gidgethub.routing.Router.add",
    "جيدجيثوب_راوتينج_راوتير_ديسباتش": "gidgethub.routing.Router.dispatch",
    "جيدجيثوب_راوتينج_راوتير_ريجيستير": "gidgethub.routing.Router.register",
    "جيدجيثوب_راوتينج_راوتير_فيتش": "gidgethub.routing.Router.fetch",
    "جيدجيثوب_ريديريكتيون_استثناء": "gidgethub.RedirectionException",
    "جيدجيثوب_سانسيو_إنشاء_هيديرس": "gidgethub.sansio.create_headers",
    "جيدجيثوب_سانسيو_اكسيبت_فورمات": "gidgethub.sansio.accept_format",
    "جيدجيثوب_سانسيو_ديسيفير_ريسبونس": "gidgethub.sansio.decipher_response",
    "جيدجيثوب_سانسيو_فاليدات_يفينت": "gidgethub.sansio.validate_event",
    "جيدجيثوب_سانسيو_فورمات_ورل": "gidgethub.sansio.format_url",
    "جيدجيثوب_سانسيو_معدل_حد": "gidgethub.sansio.RateLimit",
    "جيدجيثوب_سانسيو_معدل_حد_فروم_هتب": "gidgethub.sansio.RateLimit.from_http",
    "جيدجيثوب_سانسيو_يفينت": "gidgethub.sansio.Event",
    "جيدجيثوب_سانسيو_يفينت_فروم_هتب": "gidgethub.sansio.Event.from_http",
    "جيدجيثوب_فاليداتيون_خطأ": "gidgethub.ValidationError",
    "جيدجيثوب_فاليداتيون_فيلور": "gidgethub.ValidationFailure",
    "جيدجيثوب_كويري_خطأ": "gidgethub.QueryError",
    "جيدجيثوب_معدل_حد_يكسيديد": "gidgethub.RateLimitExceeded",
    "جيدجيثوب_هتبكس_جيت_هوب_API": "gidgethub.httpx.GitHubAPI",
    "جيدجيثوب_هتبكس_جيت_هوب_API_نوم": "gidgethub.httpx.GitHubAPI.sleep",
    "جيدجيثوب_ينفاليد_فيلد": "gidgethub.InvalidField",
    "جيدجيثوب_يوهتب_جيت_هوب_API": "gidgethub.aiohttp.GitHubAPI",
    "جيدجيثوب_يوهتب_جيت_هوب_API_نوم": "gidgethub.aiohttp.GitHubAPI.sleep",
}

GIDGETHUB_CONSTS = {
    "جيدجيثوب_ابك_JSON_UTF_8_تشارسيت": "gidgethub.abc.JSON_UTF_8_CHARSET",
    "جيدجيثوب_ابك_JSON_كونتينت_TYPE": "gidgethub.abc.JSON_CONTENT_TYPE",
    "جيدجيثوب_ابك_UTF_8_تشارسيت": "gidgethub.abc.UTF_8_CHARSET",
    "جيدجيثوب_ابك_يتيرابل_KEY": "gidgethub.abc.ITERABLE_KEY",
    "جيدجيثوب_سانسيو_دومين": "gidgethub.sansio.DOMAIN",
    "جيدجيثوب_هتبكس_TYPE_تشيكينج": "gidgethub.httpx.TYPE_CHECKING",
}

IMPORT_MODULES = ['gidgethub', 'gidgethub.abc', 'gidgethub.actions', 'gidgethub.aiohttp', 'gidgethub.apps', 'gidgethub.httpx', 'gidgethub.routing', 'gidgethub.sansio', 'gidgethub.tornado']
IMPORT_CHECK = r"(?<![\w.])(?:gidgethub)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GIDGETHUB_HELP = [
    "# gidgethub - مكتبة gidgethub للغة APL",
]

_GIDGETHUB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gidgethub_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GIDGETHUB_CONSTS:
        return GIDGETHUB_CONSTS[word]
    if word in GIDGETHUB_FUNCS:
        return GIDGETHUB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GIDGETHUB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GIDGETHUB_TOKEN.sub(_gidgethub_replace, text)
