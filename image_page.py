import streamlit as st
from image_analyzer import analyze_image

st.title("📷 AI Medical Image Analyzer")

uploaded = st.file_uploader(
    "Upload a medical image",
    type=["png","jpg","jpeg"]
)

if uploaded:

    st.image(uploaded)

    result = analyze_image(uploaded)

    st.subheader("AI Result")

    st.write("Condition:", result["Condition"])

    st.write("Severity:", result["Severity"])

    st.write(result["Kid Explanation"])

    st.success(result["Recommendation"])