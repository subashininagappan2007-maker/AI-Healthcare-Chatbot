from health_score import calculate_health_score

sample = {
    "Hemoglobin": 10.5,
    "Hemoglobin Status": "Low",
    "WBC": 13000,
    "WBC Status": "High"
}

result = calculate_health_score(sample)

print(result)