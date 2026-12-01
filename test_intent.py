from intent_engine import detect_intent

questions = [

    "Why is my hemoglobin low?",

    "Explain WBC",

    "What food should I eat?",

    "Should I see a doctor?",

    "Explain like a kid",

    "Translate to Japanese",

    "Give my report summary"

]

for q in questions:

    print(q)

    print("Intent :", detect_intent(q))

    print("----------------------")