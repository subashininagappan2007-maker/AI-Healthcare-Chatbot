def calculate_health_score(report):

    score = 100
    issues = []

    # Hemoglobin
    if report.get("Hemoglobin Status") == "Low":
        score -= 15
        issues.append("Low Hemoglobin")

    elif report.get("Hemoglobin Status") == "High":
        score -= 10
        issues.append("High Hemoglobin")

    # WBC
    if report.get("WBC Status") == "High":
        score -= 10
        issues.append("High WBC")

    elif report.get("WBC Status") == "Low":
        score -= 10
        issues.append("Low WBC")

    # Keep score within range
    score = max(0, min(score, 100))

    # Health category
    if score >= 90:
        status = "Excellent"
    elif score >= 75:
        status = "Good"
    elif score >= 50:
        status = "Needs Attention"
    else:
        status = "Critical"

    return {
        "Score": score,
        "Status": status,
        "Issues": issues
    }