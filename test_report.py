from PIL import Image
from report_analyzer import extract_text, analyze_report


image = Image.open("sample_report.jpg")


text = extract_text(image)


print("----- OCR TEXT -----")
print(text)


result = analyze_report(text)


print("----- ANALYSIS -----")

for key,value in result.items():
    print(key,":",value)