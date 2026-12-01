from rag import MedicalRAG

report = """
Hemoglobin: 10.5 g/dL (Low)

WBC: 13000 cells/uL (High)

Creatinine: 1.1 mg/dL (Normal)

Platelets: 250000 /uL (Normal)
"""

rag = MedicalRAG()

rag.load_report(report)

print(rag.retrieve("Why is my hemoglobin low?"))

print("------------------------")

print(rag.retrieve("What is my WBC?"))