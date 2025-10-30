# main.py
from fastapi import FastAPI, Request
from pydantic import BaseModel
from typing import List, Literal
import requests

app = FastAPI()

class Message(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str

class ChatRequest(BaseModel):
    model: str
    messages: List[Message]
    stream: bool = False


from fastapi.responses import JSONResponse

@app.post("/chat")
def chat_endpoint(chat_request: ChatRequest):
    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json=chat_request.dict()
        )
        return response.json()
    except Exception as e:
        return JSONResponse(content={"message": {"content": f"⚠️ Error: {str(e)}"}}, status_code=500)
