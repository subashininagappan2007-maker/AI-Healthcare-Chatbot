from PIL import Image


def analyze_image(image):

    img = Image.open(image)

    width, height = img.size

    return {

        "Condition": "Medical image received",

        "Severity": "Unknown",

        "Kid Mode": "I can see your image. I need an AI medical model to analyze it.",

        "Recommendation": "Please wait while the AI checks your image."

    }