from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from PIL import Image
import torch
from transformers import BlipProcessor, BlipForConditionalGeneration, BlipForQuestionAnswering
import os
from typing import Optional
import io

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Initialize the model and processor
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
CAPTION_MODEL_NAME = "Salesforce/blip-image-captioning-base"
QA_MODEL_NAME = "Salesforce/blip-vqa-base"

print("Loading models...")
print(f"Device: {DEVICE}")

try:
    # Load captioning model
    caption_processor = BlipProcessor.from_pretrained(CAPTION_MODEL_NAME)
    caption_model = BlipForConditionalGeneration.from_pretrained(CAPTION_MODEL_NAME)
    caption_model = caption_model.to(DEVICE)
    
    # Load VQA model
    qa_processor = BlipProcessor.from_pretrained(QA_MODEL_NAME)
    qa_model = BlipForQuestionAnswering.from_pretrained(QA_MODEL_NAME)
    qa_model = qa_model.to(DEVICE)
    
    print("✓ Models loaded successfully!")
except Exception as e:
    print(f"Error loading models: {e}")
    print("Please ensure you have a stable internet connection for the first run.")
    raise

async def process_image_text(image: UploadFile, text: Optional[str] = None):
    # Read and process the image
    image_data = await image.read()
    image_pil = Image.open(io.BytesIO(image_data)).convert('RGB')
    
    # Determine if we're doing captioning or Q&A
    if text and text.strip():
        # Visual Question Answering
        inputs = qa_processor(image_pil, text.strip(), return_tensors="pt").to(DEVICE)
        
        with torch.no_grad():
            out = qa_model.generate(**inputs, max_new_tokens=30)
        
        answer = qa_processor.decode(out[0], skip_special_tokens=True)
        return answer
    else:
        # Image Captioning
        inputs = caption_processor(image_pil, return_tensors="pt").to(DEVICE)
        
        with torch.no_grad():
            out = caption_model.generate(**inputs, max_new_tokens=50)
        
        caption = caption_processor.decode(out[0], skip_special_tokens=True)
        return caption

@app.post("/api/query")
async def process_query(
    image: UploadFile = File(...),
    text: Optional[str] = Form(None)
):
    try:
        response = await process_image_text(image, text)
        return {"response": response}
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print(f"Error processing query: {error_details}")
        return {"error": str(e), "details": error_details}

@app.get("/", response_class=HTMLResponse)
async def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Multi-Modal Assistant</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }
            .container { 
                max-width: 800px; 
                margin: 0 auto; 
                background: white;
                border-radius: 20px;
                padding: 40px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            }
            h1 { 
                color: #333; 
                margin-bottom: 30px;
                text-align: center;
                font-size: 2.5em;
            }
            .upload-area {
                border: 3px dashed #667eea;
                border-radius: 15px;
                padding: 40px;
                text-align: center;
                margin-bottom: 20px;
                transition: all 0.3s ease;
                cursor: pointer;
            }
            .upload-area:hover {
                border-color: #764ba2;
                background: #f8f9ff;
            }
            #preview { 
                max-width: 100%; 
                max-height: 400px; 
                border-radius: 10px;
                margin-top: 20px;
                box-shadow: 0 5px 15px rgba(0,0,0,0.2);
            }
            input[type="text"] {
                width: 100%;
                padding: 15px;
                border: 2px solid #e0e0e0;
                border-radius: 10px;
                font-size: 16px;
                margin-bottom: 20px;
                transition: border 0.3s ease;
            }
            input[type="text"]:focus {
                outline: none;
                border-color: #667eea;
            }
            button { 
                width: 100%;
                padding: 15px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 18px;
                font-weight: bold;
                cursor: pointer;
                transition: transform 0.2s ease;
            }
            button:hover { 
                transform: translateY(-2px);
                box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
            }
            button:active {
                transform: translateY(0);
            }
            button:disabled {
                opacity: 0.6;
                cursor: not-allowed;
            }
            #response { 
                margin-top: 30px;
                padding: 20px;
                background: #f8f9ff;
                border-left: 4px solid #667eea;
                border-radius: 10px;
                min-height: 60px;
                font-size: 16px;
                line-height: 1.6;
            }
            .loading {
                display: inline-block;
                width: 20px;
                height: 20px;
                border: 3px solid #f3f3f3;
                border-top: 3px solid #667eea;
                border-radius: 50%;
                animation: spin 1s linear infinite;
            }
            @keyframes spin {
                0% { transform: rotate(0deg); }
                100% { transform: rotate(360deg); }
            }
            input[type="file"] {
                display: none;
            }
            .file-label {
                color: #667eea;
                font-size: 18px;
                font-weight: bold;
            }
            .info {
                background: #e3f2fd;
                padding: 10px;
                border-radius: 5px;
                margin-bottom: 20px;
                font-size: 14px;
                color: #1976d2;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🤖 Multi-Modal AI Assistant</h1>
            <div class="info">
                💡 <strong>Tip:</strong> Leave the question field empty for automatic image description, or ask a specific question about the image!
            </div>
            <div class="upload-area" onclick="document.getElementById('imageInput').click()">
                <input type="file" id="imageInput" accept="image/*">
                <div class="file-label">📸 Click to upload an image</div>
                <img id="preview" style="display: none;">
            </div>
            <div>
                <input type="text" id="questionInput" placeholder="Ask a question about the image (optional)...">
            </div>
            <button id="analyzeBtn" onclick="processQuery()">✨ Analyze Image</button>
            <div id="response">Upload an image and click "Analyze Image" to get started!</div>
        </div>

        <script>
            const imageInput = document.getElementById('imageInput');
            const preview = document.getElementById('preview');
            const questionInput = document.getElementById('questionInput');
            const responseDiv = document.getElementById('response');
            const analyzeBtn = document.getElementById('analyzeBtn');

            imageInput.addEventListener('change', function(e) {
                const file = e.target.files[0];
                if (file) {
                    const reader = new FileReader();
                    reader.onload = function(e) {
                        preview.src = e.target.result;
                        preview.style.display = 'block';
                    }
                    reader.readAsDataURL(file);
                }
            });

            async function processQuery() {
                const file = imageInput.files[0];
                if (!file) {
                    alert('Please select an image first');
                    return;
                }

                const formData = new FormData();
                formData.append('image', file);
                if (questionInput.value) {
                    formData.append('text', questionInput.value);
                }

                analyzeBtn.disabled = true;
                responseDiv.innerHTML = '<div class="loading"></div> Processing your request...';
                
                try {
                    const response = await fetch('/api/query', {
                        method: 'POST',
                        body: formData
                    });
                    const data = await response.json();
                    if (data.error) {
                        responseDiv.innerHTML = '❌ <strong>Error:</strong> ' + data.error;
                        if (data.details) {
                            console.error('Error details:', data.details);
                        }
                    } else {
                        responseDiv.innerHTML = '💡 <strong>Answer:</strong> ' + data.response;
                    }
                } catch (error) {
                    responseDiv.innerHTML = '❌ <strong>Error:</strong> ' + error.message;
                } finally {
                    analyzeBtn.disabled = false;
                }
            }
        </script>
    </body>
    </html>
    """

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
