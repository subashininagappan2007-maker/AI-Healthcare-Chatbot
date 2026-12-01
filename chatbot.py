from llm import ask_llm


class MedicalChatbot:

    def __init__(self):
        self.report_text = ""

    def load_report(self, report_text):
        self.report_text = report_text

    def chat(self, question, mode="Normal", language="English"):

        prompt = f"""
You are a simple medical report assistant.

Medical Report:
{self.report_text}

User Question:
{question}

Rules:
- Use the report information.
- Explain in very simple English.
- Do not diagnose diseases.
- Do not invent medical values.
- If the report does not contain the answer, say that the report does not provide enough information.
"""

        answer = ask_llm(
            self.report_text,
            question
        )

        return answer