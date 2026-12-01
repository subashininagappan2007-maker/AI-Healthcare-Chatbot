def predict_disease(report):

    predictions = []

    # Hemoglobin
    if report.get("Hemoglobin Status") == "Low":
        predictions.append({
            "Disease": "Anemia",
            "Reason": "Low hemoglobin level detected.",
            "Recommendation": "Consult a doctor and eat iron-rich foods."
        })

    elif report.get("Hemoglobin Status") == "High":
        predictions.append({
            "Disease": "Polycythemia",
            "Reason": "High hemoglobin level detected.",
            "Recommendation": "Further medical evaluation is recommended."
        })

    # WBC
    if report.get("WBC Status") == "High":
        predictions.append({
            "Disease": "Possible Infection",
            "Reason": "High white blood cell count.",
            "Recommendation": "A doctor may recommend additional tests."
        })

    elif report.get("WBC Status") == "Low":
        predictions.append({
            "Disease": "Low Immunity",
            "Reason": "Low white blood cell count.",
            "Recommendation": "Consult a healthcare professional."
        })

    return predictions