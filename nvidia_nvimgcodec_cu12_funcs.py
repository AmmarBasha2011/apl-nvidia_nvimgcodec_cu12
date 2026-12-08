"""مولّد تلقائياً — مكتبة nvidia_nvimgcodec_cu12 لـ APL.

مكتبة nvidia للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nvidia، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NVIDIA_NVIMGCODEC_CU12_FUNCS = {
    "نفيديا_نفيمجكوديك_نف_يماج_كوديك_ديبريكاتيد_بيثون_وارنينج": "nvidia.nvimgcodec.NvImageCodecDeprecatedPythonWarning",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_باكيند": "nvidia.nvimgcodec.nvimgcodec_impl.Backend",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_باكيند_كيند": "nvidia.nvimgcodec.nvimgcodec_impl.BackendKind",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_تشروما_سوبسامبلينج": "nvidia.nvimgcodec.nvimgcodec_impl.ChromaSubsampling",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_جبيج_2_ك_بروج_وردير": "nvidia.nvimgcodec.nvimgcodec_impl.Jpeg2kProgOrder",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_جبيج_2_ك_بيتستريم_نوع": "nvidia.nvimgcodec.nvimgcodec_impl.Jpeg2kBitstreamType",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_جبيج_2_ك_ينكود_بارامس": "nvidia.nvimgcodec.nvimgcodec_impl.Jpeg2kEncodeParams",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_جبيج_ينكود_بارامس": "nvidia.nvimgcodec.nvimgcodec_impl.JpegEncodeParams",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_حمّل_هينت_بوليسي": "nvidia.nvimgcodec.nvimgcodec_impl.LoadHintPolicy",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_ديكود_بارامس": "nvidia.nvimgcodec.nvimgcodec_impl.DecodeParams",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_ديكودير": "nvidia.nvimgcodec.nvimgcodec_impl.Decoder",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_ديكودير_اقرأ": "nvidia.nvimgcodec.nvimgcodec_impl.Decoder.read",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_ديكودير_جلب_ميتاداتا": "nvidia.nvimgcodec.nvimgcodec_impl.Decoder.get_metadata",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_ديكودير_ديكود": "nvidia.nvimgcodec.nvimgcodec_impl.Decoder.decode",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_ريجيون": "nvidia.nvimgcodec.nvimgcodec_impl.Region",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_عينة_فورمات": "nvidia.nvimgcodec.nvimgcodec_impl.SampleFormat",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_كواليتي_نوع": "nvidia.nvimgcodec.nvimgcodec_impl.QualityType",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_كود_تدفق": "nvidia.nvimgcodec.nvimgcodec_impl.CodeStream",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_كود_تدفق_جلب_سوب_كود_تدفق": "nvidia.nvimgcodec.nvimgcodec_impl.CodeStream.get_sub_code_stream",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_كود_تدفق_عرض": "nvidia.nvimgcodec.nvimgcodec_impl.CodeStreamView",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_كولور_سبيك": "nvidia.nvimgcodec.nvimgcodec_impl.ColorSpec",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_ميتاداتا": "nvidia.nvimgcodec.nvimgcodec_impl.Metadata",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_ميتاداتا_فورمات": "nvidia.nvimgcodec.nvimgcodec_impl.MetadataFormat",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_ميتاداتا_كيند": "nvidia.nvimgcodec.nvimgcodec_impl.MetadataKind",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_ميتاداتا_نوع": "nvidia.nvimgcodec.nvimgcodec_impl.MetadataType",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_يماج": "nvidia.nvimgcodec.nvimgcodec_impl.Image",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_يماج_إلى_دلباك": "nvidia.nvimgcodec.nvimgcodec_impl.Image.to_dlpack",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_يماج_بوفير_كيند": "nvidia.nvimgcodec.nvimgcodec_impl.ImageBufferKind",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_يماج_كبو": "nvidia.nvimgcodec.nvimgcodec_impl.Image.cpu",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_يماج_كودا": "nvidia.nvimgcodec.nvimgcodec_impl.Image.cuda",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_ينكود_بارامس": "nvidia.nvimgcodec.nvimgcodec_impl.EncodeParams",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_ينكودير": "nvidia.nvimgcodec.nvimgcodec_impl.Encoder",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_ينكودير_اكتب": "nvidia.nvimgcodec.nvimgcodec_impl.Encoder.write",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_ينكودير_ينكود": "nvidia.nvimgcodec.nvimgcodec_impl.Encoder.encode",
}

NVIDIA_NVIMGCODEC_CU12_CONSTS = {
    "نفيديا_نفيمجكوديك_نفيمجكوديك_ديفيك_CPU_ONLY": "nvidia.nvimgcodec.NVIMGCODEC_DEVICE_CPU_ONLY",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_ديفيك_كورينت": "nvidia.nvimgcodec.NVIMGCODEC_DEVICE_CURRENT",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_نفيمجكوديك_ديفيك_CPU_ONLY": "nvidia.nvimgcodec.nvimgcodec_impl.NVIMGCODEC_DEVICE_CPU_ONLY",
    "نفيديا_نفيمجكوديك_نفيمجكوديك_يمبل_نفيمجكوديك_ديفيك_كورينت": "nvidia.nvimgcodec.nvimgcodec_impl.NVIMGCODEC_DEVICE_CURRENT",
}

IMPORT_MODULES = ['nvidia', 'nvidia.nvimgcodec', 'nvidia.nvimgcodec.nvimgcodec_impl']
IMPORT_CHECK = r"(?<![\w.])(?:nvidia)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NVIDIA_NVIMGCODEC_CU12_HELP = [
    "# nvidia_nvimgcodec_cu12 - مكتبة nvidia للغة APL",
]

_NVIDIA_NVIMGCODEC_CU12_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nvidia_nvimgcodec_cu12_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NVIDIA_NVIMGCODEC_CU12_CONSTS:
        return NVIDIA_NVIMGCODEC_CU12_CONSTS[word]
    if word in NVIDIA_NVIMGCODEC_CU12_FUNCS:
        return NVIDIA_NVIMGCODEC_CU12_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NVIDIA_NVIMGCODEC_CU12_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NVIDIA_NVIMGCODEC_CU12_TOKEN.sub(_nvidia_nvimgcodec_cu12_replace, text)
