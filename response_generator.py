from disease_predictor import predict_disease
from health_score import calculate_health_score


def generate_response(report, mode="Simple"):
    """
    Generate AI explanation based on selected mode.
    Modes:
    - Simple
    - Kid
    - Doctor
    - Elderly
    """

    diseases = predict_disease(report)
    score = calculate_health_score(report)

    hb = report.get("Hemoglobin", "Unknown")
    hb_status = report.get("Hemoglobin Status", "Unknown")

    wbc = report.get("WBC", "Unknown")
    wbc_status = report.get("WBC Status", "Unknown")

    disease_names = ", ".join(
        [d["Disease"] for d in diseases]
    )

    if disease_names == "":
        disease_names = "No major disease pattern detected."

    if mode.lower() == "simple":

        return f"""
Hello!

I analyzed your medical report.

Hemoglobin : {hb} ({hb_status})

WBC : {wbc} ({wbc_status})

Possible Health Conditions:
{disease_names}

Health Score:
{score['Score']}/100

Status:
{score['Status']}

Recommendation:
Please consult a doctor for proper diagnosis if you have symptoms.

This AI explanation is only for educational purposes.
"""

    elif mode.lower() == "kid":

        return f"""
Hi Friend! 😊

Your blood is like a team of tiny superheroes.

❤️ Hemoglobin carries oxygen around your body.

Your superheroes are a little weak today.

🛡 White Blood Cells are like soldiers.

Some soldiers are working extra hard.

Don't worry!

Healthy food 🍎
Good sleep 😴
And visiting a doctor 👩‍⚕️
can help.

Your Health Score is {score['Score']}/100.
"""

    elif mode.lower() == "doctor":

        return f"""
Medical Report Summary

Hemoglobin : {hb}
Status : {hb_status}

WBC : {wbc}
Status : {wbc_status}

Predicted Conditions:
{disease_names}

Health Score:
{score['Score']}/100

Clinical correlation is advised.
This output is AI-assisted and should not replace clinical judgment.
"""

    elif mode.lower() == "elderly":

        return f"""
Dear User,

Your blood report shows a few changes.

Hemoglobin:
{hb_status}

White Blood Cells:
{wbc_status}

Health Score:
{score['Score']}/100

Please do not worry.

Many blood test changes can be managed with proper medical care.

Please visit your doctor for advice.
"""

    else:

        return "Mode not supported."