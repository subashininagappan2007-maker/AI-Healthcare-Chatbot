from health_assistant import HealthAssistant

report = {
    "Hemoglobin": 10.5,
    "Hemoglobin Status": "Low",
    "WBC": 13000,
    "WBC Status": "High"
}

assistant = HealthAssistant()
assistant.load_report(report)

print("===== Simple =====")
print(assistant.ask("Explain my report"))

print("\n===== Disease =====")
print(assistant.ask("What disease is predicted?"))

print("\n===== Score =====")
print(assistant.ask("What is my health score?"))

print("\n===== Kid Mode =====")
print(assistant.ask(
    "Explain",
    mode="kid"
))

print("\n===== Tamil =====")
print(assistant.ask(
    "Explain",
    mode="simple",
    language="Tamil"
))