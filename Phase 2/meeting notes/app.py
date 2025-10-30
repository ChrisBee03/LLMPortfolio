import streamlit as st
import requests

st.set_page_config(page_title="Meeting Notes Extractor")

st.title("📝 CJ Meeting Assistance")

audio_file = st.file_uploader("Upload your meeting audio file", type=["mp3", "wav"])

if audio_file:
    st.info("Processing file... This might take a while.")
    files = {'file': audio_file}
    response = requests.post("http://localhost:8000/upload-audio/", files=files)

    if response.status_code == 200:
        data = response.json()
        st.subheader("📋 Extracted Notes & Action Items")
        st.markdown(data["summary"])
    else:
        st.error("Something went wrong while processing the audio.")