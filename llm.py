from transformers import pipeline

print("Loading AI model...")

generator = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5B-Instruct",
    device_map="auto"
)

print("AI model loaded successfully.")


def ask_llm(context, question):

    prompt = f"""
You are MediGuide AI, a medical report explanation assistant.

IMPORTANT RULES:

1. Use the medical report information provided below.
2. Do not invent test results.
3. Do not diagnose diseases.
4. Do not claim that a particular disease is confirmed.
5. If the report does not provide enough information, say:
   "This report does not provide enough information to determine that."
6. Explain medical terms using simple language.
7. Keep the answer short and easy to understand.
8. For serious concerns, recommend consulting a healthcare professional.

Medical Report:
{context}

User Question:
{question}

Answer:
"""

    response = generator(
        prompt,
        max_new_tokens=120,
        do_sample=False
    )

    generated = response[0]["generated_text"]

    if "Answer:" in generated:
        answer = generated.split("Answer:", 1)[1].strip()
    else:
        answer = generated.strip()

    return answer