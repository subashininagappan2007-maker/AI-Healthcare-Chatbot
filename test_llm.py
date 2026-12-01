from llm import ask_llm

context = """
Hemoglobin: 10.2 g/dL
Status: Low

WBC: 12000 cells/uL
Status: High

Platelets: 250000 /uL
Status: Normal
"""

question = "Why is my hemoglobin low?"

print("Starting AI...")
print()

answer = ask_llm(context, question)

print("AI RESPONSE:")
print(answer)