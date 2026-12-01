def convert_to_kid_mode(text):

    if not text:
        return "I could not understand the report."

    replacements = {
        "hemoglobin": "a part of your blood that carries oxygen",
        "white blood cells": "tiny cells that help your body fight germs",
        "wbc": "tiny cells that help your body fight germs",
        "platelets": "tiny blood parts that help stop bleeding",
        "red blood cells": "tiny blood cells that carry oxygen",
        "anemia": "when your blood does not have enough healthy oxygen-carrying cells",
        "hypertension": "blood moving through your body with more force than normal",
        "creatinine": "a waste substance that your kidneys remove from your blood",
        "glucose": "the sugar in your blood that gives your body energy",
        "cholesterol": "a type of fat found in your blood",
        "infection": "when harmful germs are growing in your body",
        "inflammation": "when your body reacts to something that may be causing harm"
    }

    simple_text = text

    for medical_word, simple_meaning in replacements.items():
        simple_text = simple_text.replace(
            medical_word,
            simple_meaning
        )

    return simple_text