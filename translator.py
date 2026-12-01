from transformers import pipeline

# -------------------------------------------------
# Supported languages
# -------------------------------------------------

SUPPORTED_LANGUAGES = {
    "english": "eng_Latn",
    "tamil": "tam_Taml",
    "hindi": "hin_Deva",
    "telugu": "tel_Telu",
    "malayalam": "mal_Mlym",
    "kannada": "kan_Knda",
    "bengali": "ben_Beng",
    "marathi": "mar_Deva",
    "gujarati": "guj_Gujr",
    "punjabi": "pan_Guru",
    "urdu": "urd_Arab",
    "nepali": "npi_Deva",
    "arabic": "arb_Arab",
    "french": "fra_Latn",
    "german": "deu_Latn",
    "spanish": "spa_Latn",
    "italian": "ita_Latn",
    "portuguese": "por_Latn",
    "russian": "rus_Cyrl",
    "chinese": "zho_Hans",
    "japanese": "jpn_Jpan",
    "korean": "kor_Hang"
}


# -------------------------------------------------
# Get languages
# -------------------------------------------------

def get_supported_languages():

    return SUPPORTED_LANGUAGES


# -------------------------------------------------
# Translation model
# -------------------------------------------------

translator = pipeline(
    "translation",
    model="facebook/nllb-200-distilled-600M"
)


# -------------------------------------------------
# Translate text
# -------------------------------------------------

def translate_text(text, target_language):

    if not text:
        return ""

    target_language = target_language.lower()

    if target_language not in SUPPORTED_LANGUAGES:

        return text

    target_code = SUPPORTED_LANGUAGES[target_language]

    if target_language == "english":

        return text

    try:

        result = translator(
            text,
            src_lang="eng_Latn",
            tgt_lang=target_code,
            max_length=512
        )

        return result[0]["translation_text"]

    except Exception as e:

        return f"Translation error: {str(e)}"