import pytesseract
from PIL import Image
import re


pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_text(image):

    text = pytesseract.image_to_string(image)

    return text



def analyze_report(text):

    result = {}

    # Remove extra spaces
    text = text.replace("\n", " ")

    
    # Hemoglobin
    hb = re.search(
        r"(hemoglobin|haemoglobin)\s*[:\-]?\s*(\d+\.?\d*)",
        text,
        re.I
    )


    if hb:

        value = float(hb.group(2))

        result["Hemoglobin"] = value


        if value < 12:
            result["Hemoglobin Status"] = (
                "Low - Possible anemia"
            )

        elif value <= 16:
            result["Hemoglobin Status"] = (
                "Normal"
            )

        else:
            result["Hemoglobin Status"] = (
                "High"
            )


    # WBC
    wbc = re.search(
        r"(wbc|white blood cell)\s*[:\-]?\s*(\d+)",
        text,
        re.I
    )


    if wbc:

        value = int(wbc.group(2))

        result["WBC"] = value


        if value < 4000:

            result["WBC Status"] = (
                "Low - Weak immunity possibility"
            )

        elif value <= 11000:

            result["WBC Status"] = (
                "Normal"
            )

        else:

            result["WBC Status"] = (
                "High - Possible infection"
            )


    return result