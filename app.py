import streamlit as st
from PIL import Image

from report_analyzer import extract_text, analyze_report


st.set_page_config(
    page_title="AI Healthcare Assistant",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 AI Healthcare Assistant")

st.subheader("📤 Upload Medical Report")

uploaded_file = st.file_uploader(
    "Choose your blood report image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.subheader("🖼️ Uploaded Report")

    st.image(
        image,
        caption="Your Medical Report",
        width=500
    )

    st.subheader("📄 Extracted Report Text")

    text = extract_text(image)

    if text:
        st.write(text)
    else:
        st.warning(
            "No text could be extracted from the report."
        )

    st.subheader("🔬 Blood Report Analysis")

    report_result = analyze_report(text)

    if report_result:

        for key, value in report_result.items():
            st.write(
                f"**{key} :** {value}"
            )

    else:

        st.warning(
            "No medical values were detected."
        )