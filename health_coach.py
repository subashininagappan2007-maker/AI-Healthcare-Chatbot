def generate_health_tips(report):

    tips = []

    if report.get("Hemoglobin Status") == "Low":
        tips.append({
            "Problem": "Low Hemoglobin",
            "Foods": [
                "Spinach",
                "Lentils",
                "Beans",
                "Dates",
                "Lean meat"
            ],
            "Advice": "Iron-rich foods may help. Discuss treatment with your doctor."
        })

    if report.get("WBC Status") == "High":
        tips.append({
            "Problem": "High WBC",
            "Foods": [
                "Fresh fruits",
                "Vegetables",
                "Water"
            ],
            "Advice": "Rest well and consult a doctor if symptoms persist."
        })

    if not tips:
        tips.append({
            "Problem": "No major issue detected",
            "Foods": [
                "Balanced diet"
            ],
            "Advice": "Continue regular health check-ups."
        })

    return tips