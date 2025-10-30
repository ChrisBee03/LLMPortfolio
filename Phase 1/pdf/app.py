
import streamlit as st
import pdfplumber
import requests
import os
from dotenv import load_dotenv

# Load .env file containing Hugging Face API token
load_dotenv()
HUGGINGFACE_API_TOKEN = os.getenv("HF_TOKEN")

# API Configuration
API_URL = "https://api-inference.huggingface.co/models/sshleifer/distilbart-cnn-12-6"
HEADERS = {"Authorization": f"Bearer {HUGGINGFACE_API_TOKEN}"}

# Streamlit page setup
st.set_page_config(page_title="PDF Summarizer", layout="centered")
st.title("📄 PDF Summarization Tool")

# Upload PDF
uploaded_file = st.file_uploader("Upload a PDF file", type="pdf")

# Extract text from PDF
def extract_text_from_pdf(pdf_file):
    text = ""
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

# Split text into manageable chunks for the model
def split_text(text, max_tokens=512):
    sentences = text.split(". ")
    chunks, chunk = [], ""
    for sentence in sentences:
        if len(chunk) + len(sentence) <= max_tokens:
            chunk += sentence + ". "
        else:
            chunks.append(chunk.strip())
            chunk = sentence + ". "
    if chunk:
        chunks.append(chunk.strip())
    return chunks

# Call Hugging Face Inference API
def summarize_with_huggingface_api(text):
    payload = {
        "inputs": text,
        "parameters": {"max_length": 150, "min_length": 40, "do_sample": False}
    }
    response = requests.post(API_URL, headers=HEADERS, json=payload)

    if response.status_code == 200:
        return response.json()[0]["summary_text"]
    else:
        st.error(f"API Error: {response.status_code} - {response.text}")
        return ""

# Process uploaded file
if uploaded_file:
    with st.spinner("Extracting text from PDF..."):
        full_text = extract_text_from_pdf(uploaded_file)

    if full_text:
        with st.spinner("Summarizing..."):
            chunks = split_text(full_text)
            summary = ""
            for chunk in chunks:
                summary += summarize_with_huggingface_api(chunk) + " "

        st.subheader("📝 Summary")
        st.write(summary.strip())
    else:
        st.warning("Could not extract any text from the PDF.")
