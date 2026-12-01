def detect_intent(question):

    question = question.lower()

    intents = {

        "hemoglobin": [
            "hemoglobin",
            "hb",
            "red blood"
        ],

        "wbc": [
            "wbc",
            "white blood",
            "infection",
            "immune"
        ],

        "platelets": [
            "platelet",
            "bleeding",
            "clot"
        ],

        "food": [
            "food",
            "eat",
            "diet",
            "nutrition"
        ],

        "doctor": [
            "doctor",
            "hospital",
            "serious",
            "emergency"
        ],

        "summary": [
            "summary",
            "overall",
            "report"
        ],

        "score": [
            "score",
            "health score"
        ],

        "translate": [
            "translate",
            "language",
            "tamil",
            "hindi",
            "japanese",
            "spanish",
            "french"
        ],

        "kid": [
            "kid",
            "child",
            "5 years",
            "10 years"
        ]

    }

    for intent, words in intents.items():

        for word in words:

            if word in question:

                return intent

    return "unknown"