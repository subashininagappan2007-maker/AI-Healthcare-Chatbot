from response_generator import generate_response
from translator import translate_text
from disease_predictor import predict_disease
from health_score import calculate_health_score


class HealthAssistant:

    def __init__(self):

        self.report = None

    def load_report(self, report):

        self.report = report

    def ask(self,
            question,
            mode="simple",
            language="English"):

        if self.report is None:

            return "Please upload a medical report first."

        question = question.lower()

        # Disease
        if "disease" in question or "problem" in question:

            diseases = predict_disease(self.report)

            if not diseases:

                text = "No possible disease patterns were detected."

            else:

                text = ""

                for disease in diseases:

                    text += f"""
Disease:
{disease['Disease']}

Reason:
{disease['Reason']}

Recommendation:
{disease['Recommendation']}

"""

        # Score
        elif "score" in question:

            score = calculate_health_score(self.report)

            text = f"""
Health Score : {score['Score']}/100

Status : {score['Status']}

Issues :

{', '.join(score['Issues'])}
"""

        else:

            text = generate_response(
                self.report,
                mode
            )

        return translate_text(
            text,
            language
        )