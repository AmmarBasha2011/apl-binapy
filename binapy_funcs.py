"""مولّد تلقائياً — مكتبة binapy لـ APL.

مكتبة binapy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية binapy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BINAPY_FUNCS = {
    "بينابي_بارسينج_بيكل_إلى_بيكل": "binapy.parsing.pickle.to_pickle",
    "بينابي_بارسينج_بيكل_فروم_بيكل": "binapy.parsing.pickle.from_pickle",
    "بينابي_بارسينج_جسون_إلى_جسون": "binapy.parsing.json.to_json",
    "بينابي_بارسينج_جسون_فروم_جسون": "binapy.parsing.json.from_json",
    "بينابي_بينابي_بينا_بي": "binapy.binapy.BinaPy",
    "بينابي_بينابي_بينا_بي_إلى": "binapy.binapy.BinaPy.to",
    "بينابي_بينابي_بينا_بي_إلى_بيناري_نص": "binapy.binapy.BinaPy.to_binary_string",
    "بينابي_بينابي_بينا_بي_إلى_صحيح": "binapy.binapy.BinaPy.to_int",
    "بينابي_بينابي_بينا_بي_اسي": "binapy.binapy.BinaPy.ascii",
    "بينابي_بينابي_بينا_بي_الفانوميريك": "binapy.binapy.BinaPy.alphanumeric",
    "بينابي_بينابي_بينا_بي_بارس_فروم": "binapy.binapy.BinaPy.parse_from",
    "بينابي_بينابي_بينا_بي_تشيك": "binapy.binapy.BinaPy.check",
    "بينابي_بينابي_بينا_بي_تشيك_كل": "binapy.binapy.BinaPy.check_all",
    "بينابي_بينابي_بينا_بي_حرف_عند": "binapy.binapy.BinaPy.char_at",
    "بينابي_بينابي_بينا_بي_ديكود_فروم": "binapy.binapy.BinaPy.decode_from",
    "بينابي_بينابي_بينا_بي_ري_طابق": "binapy.binapy.BinaPy.re_match",
    "بينابي_بينابي_بينا_بي_ريجيستير_يكستينسيون": "binapy.binapy.BinaPy.register_extension",
    "بينابي_بينابي_بينا_بي_سيرياليز_إلى": "binapy.binapy.BinaPy.serialize_to",
    "بينابي_بينابي_بينا_بي_عشوائي": "binapy.binapy.BinaPy.random",
    "بينابي_بينابي_بينا_بي_عشوائي_بيتس": "binapy.binapy.BinaPy.random_bits",
    "بينابي_بينابي_بينا_بي_فروم_بيناري_نص": "binapy.binapy.BinaPy.from_binary_string",
    "بينابي_بينابي_بينا_بي_فروم_صحيح": "binapy.binapy.BinaPy.from_int",
    "بينابي_بينابي_بينا_بي_قسّم": "binapy.binapy.BinaPy.split",
    "بينابي_بينابي_بينا_بي_قسّم_عند": "binapy.binapy.BinaPy.split_at",
    "بينابي_بينابي_بينا_بي_كوت_عند": "binapy.binapy.BinaPy.cut_at",
    "بينابي_بينابي_بينا_بي_نص": "binapy.binapy.BinaPy.text",
    "بينابي_بينابي_بينا_بي_ورلساف": "binapy.binapy.BinaPy.urlsafe",
    "بينابي_بينابي_بينا_بي_ينكود_إلى": "binapy.binapy.BinaPy.encode_to",
    "بينابي_بينابي_بينابي_بارسير": "binapy.binapy.binapy_parser",
    "بينابي_بينابي_بينابي_تشيكير": "binapy.binapy.binapy_checker",
    "بينابي_بينابي_بينابي_ديكودير": "binapy.binapy.binapy_decoder",
    "بينابي_بينابي_بينابي_سيرياليزير": "binapy.binapy.binapy_serializer",
    "بينابي_بينابي_بينابي_ينكودير": "binapy.binapy.binapy_encoder",
    "بينابي_بينابي_ينفاليد_يكستينسيون_ميثود_خطأ": "binapy.binapy.InvalidExtensionMethodError",
    "بينابي_كومبريسيون_زليب_ديكومبريس_ديفلات": "binapy.compression.zlib.decompress_deflate",
    "بينابي_كومبريسيون_زليب_ديكومبريس_زليب": "binapy.compression.zlib.decompress_zlib",
    "بينابي_كومبريسيون_زليب_كومبريس_ديفلات": "binapy.compression.zlib.compress_deflate",
    "بينابي_كومبريسيون_زليب_كومبريس_زليب": "binapy.compression.zlib.compress_zlib",
    "بينابي_هاشينج_شا_سالتيد_شا_هاش": "binapy.hashing.sha.salted_sha_hash",
    "بينابي_هاشينج_شا_شا_بروتوكول": "binapy.hashing.sha.ShaProtocol",
    "بينابي_هاشينج_شا_شا_بروتوكول_ديجيست": "binapy.hashing.sha.ShaProtocol.digest",
    "بينابي_هاشينج_شا_شا_هاش": "binapy.hashing.sha.sha_hash",
    "بينابي_هاشينج_شا_هل_سالتيد_شا_هاش": "binapy.hashing.sha.is_salted_sha_hash",
    "بينابي_هاشينج_شا_هل_شا_هاش": "binapy.hashing.sha.is_sha_hash",
    "بينابي_هاشينج_شاك_سالتيد_شاك_هاش": "binapy.hashing.shake.salted_shake_hash",
    "بينابي_هاشينج_شاك_شاك_بروتوكول": "binapy.hashing.shake.ShakeProtocol",
    "بينابي_هاشينج_شاك_شاك_بروتوكول_ديجيست": "binapy.hashing.shake.ShakeProtocol.digest",
    "بينابي_هاشينج_شاك_شاك_هاش": "binapy.hashing.shake.shake_hash",
    "بينابي_ينكودينج_أساس_64_ديكود_ب_32": "binapy.encoding.base64.decode_b32",
    "بينابي_ينكودينج_أساس_64_ديكود_ب_64": "binapy.encoding.base64.decode_b64",
    "بينابي_ينكودينج_أساس_64_ديكود_ب_64_و": "binapy.encoding.base64.decode_b64u",
    "بينابي_ينكودينج_أساس_64_هل_ب_64": "binapy.encoding.base64.is_b64",
    "بينابي_ينكودينج_أساس_64_هل_ب_64_و": "binapy.encoding.base64.is_b64u",
    "بينابي_ينكودينج_أساس_64_ينكود_ب_32": "binapy.encoding.base64.encode_b32",
    "بينابي_ينكودينج_أساس_64_ينكود_ب_64": "binapy.encoding.base64.encode_b64",
    "بينابي_ينكودينج_أساس_64_ينكود_ب_64_و": "binapy.encoding.base64.encode_b64u",
    "بينابي_ينكودينج_دومب_ديكود_كايسار": "binapy.encoding.dumb.decode_caesar",
    "بينابي_ينكودينج_دومب_ينكود_كايسار": "binapy.encoding.dumb.encode_caesar",
    "بينابي_ينكودينج_هيكس_ديكود_هيكس": "binapy.encoding.hex.decode_hex",
    "بينابي_ينكودينج_هيكس_هل_هيكس": "binapy.encoding.hex.is_hex",
    "بينابي_ينكودينج_هيكس_ينكود_هيكس": "binapy.encoding.hex.encode_hex",
    "بينابي_ينكودينج_ورل_ورل_ديكود": "binapy.encoding.url.url_decode",
    "بينابي_ينكودينج_ورل_ورل_ينكود": "binapy.encoding.url.url_encode",
}

BINAPY_CONSTS = {
}

IMPORT_MODULES = ['binapy', 'binapy.binapy', 'binapy.compression.zlib', 'binapy.encoding.base64', 'binapy.encoding.dumb', 'binapy.encoding.hex', 'binapy.encoding.url', 'binapy.hashing.sha', 'binapy.hashing.shake', 'binapy.parsing.json', 'binapy.parsing.pickle']
IMPORT_CHECK = r"(?<![\w.])(?:binapy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BINAPY_HELP = [
    "# binapy - مكتبة binapy للغة APL",
]

_BINAPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _binapy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BINAPY_CONSTS:
        return BINAPY_CONSTS[word]
    if word in BINAPY_FUNCS:
        return BINAPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BINAPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BINAPY_TOKEN.sub(_binapy_replace, text)
