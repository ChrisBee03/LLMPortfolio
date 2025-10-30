import os
from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List, Optional
from dotenv import load_dotenv
from langchain.document_loaders import PyPDFLoader, TextLoader, Docx2txtLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.llms import Ollama
from langchain.vectorstores import Chroma
from langchain.chains import RetrievalQA
import tempfile
import shutil
import config

# Load environment variables
load_dotenv()

app = FastAPI(title="Document Q&A Chatbot")

# Configuration from config.py
UPLOAD_DIR = config.UPLOAD_DIR
CHROMA_DB_DIR = config.CHROMA_DB_DIR
nosql_db = {}

# Create necessary directories
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(CHROMA_DB_DIR, exist_ok=True)

class QueryRequest(BaseModel):
    question: str
    chat_history: Optional[List[dict]] = []

class DocumentUpload(BaseModel):
    file_path: str

# Initialize components
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=config.CHUNK_SIZE,
    chunk_overlap=config.CHUNK_OVERLAP,
    length_function=len,
)

# Initialize Ollama embeddings
embeddings = OllamaEmbeddings(
    model=config.EMBEDDING_MODEL,
    base_url=config.OLLAMA_BASE_URL
)

@app.on_event("startup")
async def startup_event():
    # Initialize any required components here
    pass

def get_file_loader(file_path: str):
    """Get the appropriate file loader based on file extension"""
    if file_path.endswith('.pdf'):
        return PyPDFLoader(file_path)
    elif file_path.endswith('.txt'):
        return TextLoader(file_path)
    elif file_path.endswith(('.doc', '.docx')):
        return Docx2txtLoader(file_path)
    else:
        raise ValueError(f"Unsupported file type: {file_path}")

@app.post("/upload/")
async def upload_document(file: UploadFile = File(...)):
    """Upload a document for processing"""
    try:
        # Save the uploaded file
        file_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Process the document
        loader = get_file_loader(file_path)
        documents = loader.load()
        
        # Split documents into chunks
        texts = text_splitter.split_documents(documents)
        
        # Create vector store
        vectordb = Chroma.from_documents(
            documents=texts,
            embedding=embeddings,
            persist_directory=CHROMA_DB_DIR
        )
        
        # Store the vector store in memory
        nosql_db["vectordb"] = vectordb
        
        return {"status": "success", "message": f"Document '{file.filename}' processed successfully"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/query/")
async def query_document(question: str = Form(...)):
    """Query the document with a question"""
    try:
        if "vectordb" not in nosql_db:
            raise HTTPException(status_code=400, detail="No document has been uploaded yet")
        
        if not question:
            raise HTTPException(status_code=400, detail="Question is required")
        
        # Initialize the QA chain with Ollama
        llm = Ollama(
            model=config.LLM_MODEL,
            base_url=config.OLLAMA_BASE_URL,
            temperature=0
        )
        qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=nosql_db["vectordb"].as_retriever(search_kwargs={"k": config.RETRIEVAL_K}),
            return_source_documents=True
        )
        
        # Get the response
        result = qa_chain({"query": question})
        
        return {
            "answer": result["result"],
            "source_documents": [
                {
                    "content": doc.page_content,
                    "metadata": doc.metadata
                } for doc in result["source_documents"]
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Serve the main HTML page"""
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>AI Document Assistant</title>
        <script src="https://unpkg.com/htmx.org@1.9.6"></script>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
                # background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
                display: flex;
                justify-content: center;
                align-items: center;
            }
            
            .container {
                width: 100%;
                max-width: 900px;
                background: white;
                border-radius: 20px;
                box-shadow: 0 20px 20px rgba(0, 0, 0, 0.3);
                overflow: hidden;
                animation: slideUp 0.5s ease-out;
            }
            
            @keyframes slideUp {
                from {
                    opacity: 0;
                    transform: translateY(30px);
                }
                to {
                    opacity: 1;
                    transform: translateY(0);
                }
            }
            
            .header {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 30px;
                text-align: center;
            }
            
            .header h1 {
                font-size: 28px;
                font-weight: 700;
                margin-bottom: 8px;
            }
            
            .header p {
                font-size: 14px;
                opacity: 0.9;
                font-weight: 300;
            }
            
            .file-upload-section {
                padding: 25px 30px;
                background: #f8f9fa;
                border-bottom: 1px solid #e9ecef;
            }
            
            .file-upload-wrapper {
                display: flex;
                gap: 15px;
                align-items: center;
                flex-wrap: wrap;
            }
            
            .file-input-wrapper {
                position: relative;
                flex: 1;
                min-width: 200px;
            }
            
            .file-input-wrapper input[type="file"] {
                position: absolute;
                opacity: 0;
                width: 100%;
                height: 100%;
                cursor: pointer;
            }
            
            .file-input-label {
                display: block;
                padding: 12px 20px;
                background: white;
                border: 2px dashed #667eea;
                border-radius: 10px;
                text-align: center;
                cursor: pointer;
                transition: all 0.3s ease;
                font-size: 14px;
                color: #667eea;
                font-weight: 500;
            }
            
            .file-input-label:hover {
                background: #f0f4ff;
                border-color: #764ba2;
            }
            
            .upload-btn {
                padding: 12px 30px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 14px;
                font-weight: 600;
                cursor: pointer;
                transition: all 0.3s ease;
                box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
            }
            
            .upload-btn:hover {
                transform: translateY(-2px);
                box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
            }
            
            .upload-btn:active {
                transform: translateY(0);
            }
            
            #upload-status {
                margin-top: 15px;
                padding: 12px;
                border-radius: 8px;
                font-size: 14px;
                display: none;
            }
            
            #upload-status.success {
                background: #d4edda;
                color: #155724;
                border: 1px solid #c3e6cb;
                display: block;
                animation: fadeIn 0.3s ease;
            }
            
            #upload-status.error {
                background: #f8d7da;
                color: #721c24;
                border: 1px solid #f5c6cb;
                display: block;
                animation: fadeIn 0.3s ease;
            }
            
            @keyframes fadeIn {
                from { opacity: 0; }
                to { opacity: 1; }
            }
            
            .chat-container {
                padding: 30px;
            }
            
            #chat-messages {
                height: 450px;
                overflow-y: auto;
                margin-bottom: 20px;
                padding: 15px;
                background: #f8f9fa;
                border-radius: 12px;
                scroll-behavior: smooth;
            }
            
            #chat-messages::-webkit-scrollbar {
                width: 8px;
            }
            
            #chat-messages::-webkit-scrollbar-track {
                background: #f1f1f1;
                border-radius: 10px;
            }
            
            #chat-messages::-webkit-scrollbar-thumb {
                background: #667eea;
                border-radius: 10px;
            }
            
            #chat-messages::-webkit-scrollbar-thumb:hover {
                background: #764ba2;
            }
            
            .message {
                margin: 15px 0;
                padding: 14px 18px;
                border-radius: 18px;
                max-width: 75%;
                word-wrap: break-word;
                animation: messageSlide 0.3s ease-out;
                line-height: 1.5;
                font-size: 14px;
            }
            
            @keyframes messageSlide {
                from {
                    opacity: 0;
                    transform: translateY(10px);
                }
                to {
                    opacity: 1;
                    transform: translateY(0);
                }
            }
            
            .user-message {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                margin-left: auto;
                border-bottom-right-radius: 4px;
                box-shadow: 0 2px 10px rgba(102, 126, 234, 0.3);
            }
            
            .bot-message {
                background: white;
                color: #2d3748;
                margin-right: auto;
                border-bottom-left-radius: 4px;
                box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
                border: 1px solid #e9ecef;
            }
            
            .loading-dots {
                display: inline-flex;
                gap: 4px;
            }
            
            .loading-dots span {
                width: 8px;
                height: 8px;
                background: #667eea;
                border-radius: 50%;
                animation: bounce 1.4s infinite ease-in-out both;
            }
            
            .loading-dots span:nth-child(1) { animation-delay: -0.32s; }
            .loading-dots span:nth-child(2) { animation-delay: -0.16s; }
            
            @keyframes bounce {
                0%, 80%, 100% { transform: scale(0); }
                40% { transform: scale(1); }
            }
            
            .input-container {
                display: flex;
                gap: 12px;
                align-items: center;
            }
            
            #question-input {
                flex: 1;
                padding: 14px 20px;
                border: 2px solid #e9ecef;
                border-radius: 25px;
                font-size: 14px;
                font-family: 'Inter', sans-serif;
                transition: all 0.3s ease;
                outline: none;
            }
            
            #question-input:focus {
                border-color: #667eea;
                box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
            }
            
            .send-btn {
                padding: 14px 28px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                border-radius: 25px;
                font-size: 14px;
                font-weight: 600;
                cursor: pointer;
                transition: all 0.3s ease;
                box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
            }
            
            .send-btn:hover {
                transform: translateY(-2px);
                box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
            }
            
            .send-btn:active {
                transform: translateY(0);
            }
            
            .send-btn:disabled {
                opacity: 0.6;
                cursor: not-allowed;
                transform: none;
            }
            
            .welcome-message {
                text-align: center;
                padding: 40px 20px;
                color: #6c757d;
            }
            
            .welcome-message svg {
                width: 64px;
                height: 64px;
                margin-bottom: 15px;
                opacity: 0.5;
            }
            
            @media (max-width: 768px) {
                .container {
                    border-radius: 0;
                }
                
                .header h1 {
                    font-size: 24px;
                }
                
                #chat-messages {
                    height: 350px;
                }
                
                .message {
                    max-width: 85%;
                }
                
                .file-upload-wrapper {
                    flex-direction: column;
                }
                
                .file-input-wrapper {
                    width: 100%;
                }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🤖 AI Document Assistant</h1>
                <p>Powered by Ollama - Your Private AI Companion</p>
            </div>
            
            <div class="file-upload-section">
                <form hx-encoding="multipart/form-data" hx-post="/upload/" hx-target="#upload-status" class="file-upload-wrapper">
                    <div class="file-input-wrapper">
                        <input type="file" name="file" id="file-input" accept=".pdf,.txt,.doc,.docx" required onchange="updateFileName(this)">
                        <label for="file-input" class="file-input-label" id="file-label">
                            📄 Choose a document (PDF, TXT, DOC, DOCX)
                        </label>
                    </div>
                    <button type="submit" class="upload-btn">Upload Document</button>
                </form>
                <div id="upload-status"></div>
            </div>
            
            <div class="chat-container">
                <div id="chat-messages">
                    <div class="welcome-message">
                        <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
                        </svg>
                        <h3 style="margin-bottom: 10px; color: #495057;">Welcome!</h3>
                        <p>Upload a document above and start asking questions about it.</p>
                    </div>
                </div>
                
                <form id="query-form" onsubmit="return handleSubmit(event)" class="input-container">
                    <input type="text" id="question-input" name="question" placeholder="Ask me anything about your document..." required>
                    <button type="submit" class="send-btn" id="send-btn">Send</button>
                </form>
            </div>
        </div>
        
        <script>
            // Update file name when selected
            function updateFileName(input) {
                const label = document.getElementById('file-label');
                if (input.files.length > 0) {
                    label.textContent = '📄 ' + input.files[0].name;
                    label.style.borderColor = '#28a745';
                    label.style.color = '#28a745';
                } else {
                    label.textContent = '📄 Choose a document (PDF, TXT, DOC, DOCX)';
                    label.style.borderColor = '#667eea';
                    label.style.color = '#667eea';
                }
            }
            
            // Handle upload status
            document.body.addEventListener('htmx:afterRequest', function(evt) {
                if (evt.detail.target.id === 'upload-status') {
                    const statusDiv = document.getElementById('upload-status');
                    try {
                        const response = JSON.parse(evt.detail.xhr.response);
                        if (response.status === 'success') {
                            statusDiv.className = 'success';
                            statusDiv.textContent = '✓ ' + response.message;
                            
                            // Clear welcome message and show ready state
                            const chatMessages = document.getElementById('chat-messages');
                            chatMessages.innerHTML = '<div class="message bot-message">✨ Document uploaded successfully! Ask me anything about it.</div>';
                        } else {
                            statusDiv.className = 'error';
                            statusDiv.textContent = '✗ Upload failed';
                        }
                    } catch (e) {
                        statusDiv.className = 'error';
                        statusDiv.textContent = '✗ ' + evt.detail.xhr.responseText;
                    }
                    
                    // Auto-hide status after 5 seconds
                    setTimeout(() => {
                        statusDiv.style.display = 'none';
                    }, 5000);
                }
            });
            
            async function handleSubmit(event) {
                event.preventDefault();
                
                const questionInput = document.getElementById('question-input');
                const sendBtn = document.getElementById('send-btn');
                const question = questionInput.value.trim();
                const messages = document.getElementById('chat-messages');
                
                if (!question) return false;
                
                // Remove welcome message if present
                const welcomeMsg = messages.querySelector('.welcome-message');
                if (welcomeMsg) {
                    welcomeMsg.remove();
                }
                
                // Add user message
                messages.innerHTML += `<div class="message user-message">${escapeHtml(question)}</div>`;
                messages.scrollTop = messages.scrollHeight;
                
                // Clear input and disable button
                questionInput.value = '';
                sendBtn.disabled = true;
                sendBtn.textContent = 'Thinking...';
                
                // Show loading message with animated dots
                const loadingId = 'loading-' + Date.now();
                messages.innerHTML += `
                    <div class="message bot-message" id="${loadingId}">
                        <div class="loading-dots">
                            <span></span>
                            <span></span>
                            <span></span>
                        </div>
                    </div>
                `;
                messages.scrollTop = messages.scrollHeight;
                
                try {
                    // Send request
                    const formData = new FormData();
                    formData.append('question', question);
                    
                    const response = await fetch('/query/', {
                        method: 'POST',
                        body: formData
                    });
                    
                    // Remove loading message
                    const loadingElement = document.getElementById(loadingId);
                    if (loadingElement) loadingElement.remove();
                    
                    if (response.ok) {
                        const data = await response.json();
                        messages.innerHTML += `<div class="message bot-message">${escapeHtml(data.answer)}</div>`;
                    } else {
                        const error = await response.json();
                        messages.innerHTML += `
                            <div class="message bot-message" style="background-color: #fff3cd; border-color: #ffc107; color: #856404;">
                                ⚠️ ${escapeHtml(error.detail)}
                            </div>
                        `;
                    }
                } catch (error) {
                    const loadingElement = document.getElementById(loadingId);
                    if (loadingElement) loadingElement.remove();
                    messages.innerHTML += `
                        <div class="message bot-message" style="background-color: #f8d7da; border-color: #f5c6cb; color: #721c24;">
                            ❌ Error: ${escapeHtml(error.message)}
                        </div>
                    `;
                }
                
                // Re-enable button
                sendBtn.disabled = false;
                sendBtn.textContent = 'Send';
                
                messages.scrollTop = messages.scrollHeight;
                questionInput.focus();
                return false;
            }
            
            // Escape HTML to prevent XSS
            function escapeHtml(text) {
                const div = document.createElement('div');
                div.textContent = text;
                return div.innerHTML;
            }
            
            // Focus input on load
            window.addEventListener('load', () => {
                document.getElementById('question-input').focus();
            });
        </script>
    </body>
    </html>
    """

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
