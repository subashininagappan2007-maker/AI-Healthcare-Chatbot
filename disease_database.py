# AI Healthcare Assistant
# Module 2 - Disease Knowledge Database


diseases = {


    "wound": {

        "simple_explanation": """
Your skin is like a protective cover for your body.

A wound means your skin is cut, scratched, or damaged.

Small wounds can heal when they are cleaned and protected.
""",

        "severity": """
🟢 Mild:
Small cut, little pain, small bleeding.

🟡 Medium:
Deep cut, swelling, more pain.

🔴 Serious:
Heavy bleeding, pus, infection, or fever.
""",

        "care": """
Clean the wound gently.

Cover it with a clean bandage.

Do not touch the wound with dirty hands.
""",

        "doctor_visit": """
Visit a doctor if:

- Bleeding does not stop
- The wound is very deep
- Pus or infection appears
- Pain becomes severe
"""
    },


    "diabetes": {

        "simple_explanation": """
Diabetes means the sugar level in your blood becomes higher than normal.

Your body has difficulty controlling blood sugar.
""",

        "severity": """
🟢 Controlled:
Sugar level is maintained properly.

🟡 Warning:
Sugar level is often high.

🔴 Serious:
High sugar can affect body organs.
""",

        "care": """
Eat healthy food.

Exercise regularly.

Check sugar levels.

Take medicines as advised by doctors.
""",

        "doctor_visit": """
Visit a doctor if:

- Sugar level is very high
- You feel very weak
- You have unusual symptoms
"""
    },


    "fracture": {

        "simple_explanation": """
A fracture means a bone is broken.

Bones are like strong support structures inside your body.
A fall or accident can crack or break them.
""",

        "severity": """
🟢 Mild:
Small crack in the bone.

🟡 Medium:
Broken bone needs medical support.

🔴 Serious:
Bone is badly broken or moved from its position.
""",

        "care": """
Do not move the injured area too much.

Keep the area supported.

Take medical advice.
""",

        "doctor_visit": """
Visit a doctor if:

- You cannot move the body part
- Severe pain exists
- Swelling increases
- Bone shape looks abnormal
"""
    },


    "fever": {

        "simple_explanation": """
Fever means your body temperature becomes higher than normal.

It usually happens when your body fights germs.
""",

        "severity": """
🟢 Mild:
Small increase in temperature.

🟡 Medium:
Fever continues for many days.

🔴 Serious:
Very high fever with weakness.
""",

        "care": """
Drink enough water.

Take proper rest.

Check your temperature regularly.
""",

        "doctor_visit": """
Visit a doctor if:

- Fever is very high
- Fever continues for many days
- You feel very weak
"""
    },


    "burn": {

        "simple_explanation": """
A burn happens when your skin is hurt by heat,
fire, chemicals, electricity, or hot liquids.
""",

        "severity": """
🟢 Mild:
Only the outer skin is affected.

🟡 Medium:
Pain and blisters appear.

🔴 Serious:
Deep skin damage or large burn area.
""",

        "care": """
Cool the burned area with clean running water.

Do not break blisters.

Keep the area clean.
""",

        "doctor_visit": """
Visit a doctor if:

- Burn is deep
- Burn area is large
- Burn happens on face or important body parts
"""
    }

}



def get_disease_info(question):

    question = question.lower()


    keywords = {

        "wound": [
            "wound",
            "cut",
            "injury",
            "scratch",
            "bleeding"
        ],


        "diabetes": [
            "diabetes",
            "sugar",
            "blood sugar"
        ],


        "fracture": [
            "fracture",
            "broken bone",
            "bone break",
            "fell",
            "accident"
        ],


        "fever": [
            "fever",
            "temperature",
            "high temperature"
        ],


        "burn": [
            "burn",
            "hot water",
            "fire",
            "heat"
        ]

    }


    for disease, words in keywords.items():

        for word in words:

            if word in question:

                return diseases[disease]


    return None