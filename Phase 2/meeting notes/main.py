from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import whisper
import tempfile
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load Whisper model locally
model = whisper.load_model("base")

@app.post("/upload-audio/")
async def upload_audio(file: UploadFile = File(...)):
    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    # Transcribe with Whisper
    result = model.transcribe(tmp_path)
    transcript = result["text"]

    # Prompt for Mistral
    prompt = f"""
Transcript:
{transcript}

Instructions:
1. Summarize the meeting.
2. List key discussion points.
3. Extract action items with assignees and deadlines if mentioned.
"""

    # Call Ollama's Mistral model locally
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": False
        }
    )

    summary = response.json()["response"]
    return {"summary": summary}
