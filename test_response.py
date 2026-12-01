from response_generator import generate_response

report = {
    "Hemoglobin": 10.5,
    "Hemoglobin Status": "Low",
    "WBC": 13000,
    "WBC Status": "High"
}

print("=" * 50)
print("SIMPLE MODE")
print("=" * 50)
print(generate_response(report, "Simple"))

print("=" * 50)
print("KID MODE")
print("=" * 50)
print(generate_response(report, "Kid"))

print("=" * 50)
print("DOCTOR MODE")
print("=" * 50)
print(generate_response(report, "Doctor"))

print("=" * 50)
print("ELDERLY MODE")
print("=" * 50)
print(generate_response(report, "Elderly"))