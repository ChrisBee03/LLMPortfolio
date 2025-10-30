# Architecture Documentation

## Table of Contents
1. [Problem Statement](#problem-statement)
2. [Solution Architecture](#solution-architecture)
3. [Code Structure](#code-structure)
4. [Data Flow](#data-flow)
5. [Technical Stack](#technical-stack)

---

## Problem Statement

### Background
Organizations and individuals often need to extract information from large documents quickly and efficiently. Traditional methods of searching through documents are:
- **Time-consuming**: Manual reading and searching takes significant effort
- **Error-prone**: Human oversight can miss critical information
- **Not scalable**: Difficult to handle multiple or large documents
- **Context-limited**: Simple keyword search doesn't understand semantic meaning

### Core Challenges

#### 1. **Document Understanding**
- Documents contain unstructured text data
- Information is scattered across multiple pages
- Context and relationships between concepts need to be preserved
- Multiple file formats (PDF, DOC, TXT) need to be supported

#### 2. **Privacy and Security**
- Sensitive documents cannot be sent to external APIs
- Data privacy regulations (GDPR, HIPAA) require local processing
- Organizations need complete control over their data

#### 3. **Cost and Accessibility**
- Commercial AI APIs are expensive for frequent use
- API rate limits restrict usage
- Internet dependency limits offline scenarios

#### 4. **Technical Complexity**
- Setting up LLM infrastructure is complex
- Vector databases and embeddings require expertise
- Integration between components is challenging

### User Requirements

**Primary Users**: Researchers, students, professionals, legal teams, medical practitioners

**Key Needs**:
- Upload documents in common formats
- Ask natural language questions about document content
- Receive accurate, contextual answers with source references
- Maintain complete data privacy
- Use without recurring costs
- Simple, intuitive interface

---

## Solution Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        Web Browser                          │
│                    (User Interface)                         │
└────────────────────┬────────────────────────────────────────┘
                     │ HTTP/HTMX
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                    FastAPI Application                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   Upload     │  │   Query      │  │   Static     │     │
│  │   Endpoint   │  │   Endpoint   │  │   Endpoint   │     │
│  └──────┬───────┘  └──────┬───────┘  └──────────────┘     │
└─────────┼──────────────────┼──────────────────────────────┘
          │                  │
          ▼                  ▼
┌─────────────────┐  ┌─────────────────────────────────────┐
│  Document       │  │     RAG Pipeline                    │
│  Processing     │  │  ┌──────────────────────────┐      │
│  ┌───────────┐  │  │  │  1. Query Embedding      │      │
│  │ Loaders   │  │  │  └──────────┬───────────────┘      │
│  │ - PDF     │  │  │             ▼                       │
│  │ - TXT     │  │  │  ┌──────────────────────────┐      │
│  │ - DOCX    │  │  │  │  2. Vector Search        │      │
│  └─────┬─────┘  │  │  └──────────┬───────────────┘      │
│        ▼        │  │             ▼                       │
│  ┌───────────┐  │  │  ┌──────────────────────────┐      │
│  │  Chunking │  │  │  │  3. Context Retrieval    │      │
│  └─────┬─────┘  │  │  └──────────┬───────────────┘      │
│        ▼        │  │             ▼                       │
│  ┌───────────┐  │  │  ┌──────────────────────────┐      │
│  │ Embedding │  │  │  │  4. LLM Generation       │      │
│  └─────┬─────┘  │  │  └──────────┬───────────────┘      │
└────────┼────────┘  └─────────────┼──────────────────────┘
         ▼                          ▼
┌─────────────────┐         ┌─────────────────┐
│   ChromaDB      │         │     Ollama      │
│ Vector Storage  │         │   LLM Service   │
│  - Embeddings   │         │  - llama2       │
│  - Metadata     │         │  - nomic-embed  │
└─────────────────┘         └─────────────────┘
```

### Architecture Components

#### 1. **Presentation Layer**
- **Technology**: HTML5, CSS3, JavaScript (HTMX)
- **Responsibilities**:
  - User interface rendering
  - File upload handling
  - Real-time chat interface
  - Asynchronous communication with backend

#### 2. **Application Layer**
- **Technology**: FastAPI (Python)
- **Responsibilities**:
  - HTTP request handling
  - Business logic orchestration
  - Error handling and validation
  - API endpoint management

#### 3. **Document Processing Pipeline**
- **Components**:
  - **File Loaders**: Extract text from different formats
  - **Text Splitter**: Break documents into manageable chunks
  - **Embedding Generator**: Convert text to vector representations
- **Flow**:
  ```
  Document → Load → Split → Embed → Store
  ```

#### 4. **RAG (Retrieval-Augmented Generation) Pipeline**
- **Components**:
  - **Query Embedder**: Convert user question to vector
  - **Vector Search**: Find relevant document chunks
  - **Context Builder**: Assemble relevant information
  - **LLM Generator**: Generate natural language answer
- **Flow**:
  ```
  Question → Embed → Search → Retrieve → Generate → Answer
  ```

#### 5. **Storage Layer**
- **Vector Database (ChromaDB)**:
  - Stores document embeddings
  - Enables fast similarity search
  - Persists data to disk
- **File System**:
  - Stores uploaded documents
  - Maintains ChromaDB persistence

#### 6. **LLM Infrastructure (Ollama)**
- **Services**:
  - Language Model (llama2): Text generation
  - Embedding Model (nomic-embed-text): Vector generation
- **Characteristics**:
  - Runs locally
  - No API keys required
  - Complete privacy

### Design Patterns

#### 1. **Repository Pattern**
- ChromaDB acts as a repository for document embeddings
- Abstracts storage implementation details
- Enables easy swapping of vector databases

#### 2. **Chain of Responsibility**
- LangChain's RetrievalQA chain
- Sequential processing: retrieval → context → generation
- Each component handles specific responsibility

#### 3. **Factory Pattern**
- `get_file_loader()` function
- Creates appropriate loader based on file type
- Extensible for new file formats

#### 4. **Singleton Pattern**
- Global `nosql_db` dictionary
- Single vector store instance
- Shared across requests

### Key Architectural Decisions

#### 1. **Why Local LLM (Ollama)?**
- **Privacy**: Data never leaves the machine
- **Cost**: No API fees
- **Reliability**: No internet dependency
- **Control**: Full customization

#### 2. **Why ChromaDB?**
- **Simplicity**: Easy to set up and use
- **Performance**: Fast similarity search
- **Persistence**: Built-in disk storage
- **Integration**: Native LangChain support

#### 3. **Why FastAPI?**
- **Performance**: Async support, fast execution
- **Modern**: Type hints, automatic docs
- **Easy**: Simple to learn and use
- **Standards**: OpenAPI, JSON Schema

#### 4. **Why LangChain?**
- **Abstraction**: High-level RAG components
- **Integration**: Works with multiple LLMs
- **Flexibility**: Easy to customize
- **Community**: Well-documented, active

### Scalability Considerations

#### Current Limitations
- Single document at a time
- In-memory vector store reference
- No user authentication
- No concurrent document processing

#### Future Enhancements
- **Multi-document support**: Store multiple documents with metadata
- **User sessions**: Separate storage per user
- **Async processing**: Background document processing
- **Caching**: Cache embeddings and responses
- **Load balancing**: Multiple Ollama instances

---

## Code Structure

### Project Organization

```
windsurf-project/
│
├── app.py                  # Main application entry point
├── config.py               # Configuration management
├── setup.py                # Environment setup script
├── requirements.txt        # Python dependencies
│
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
│
├── README.md               # Project overview
├── QUICKSTART.md           # Quick start guide
├── FEATURES.md             # Feature documentation
├── PROJECT_SUMMARY.md      # Project summary
├── ARCHITECTURE.md         # This file
│
├── install.bat             # Windows installation script
├── run.bat                 # Windows run script
├── sample_document.txt     # Sample document for testing
│
├── uploads/                # Uploaded documents directory
├── chroma_db/              # Vector database storage
└── venv/                   # Python virtual environment
```

### Core Files Breakdown

#### 1. **app.py** (Main Application)

**Structure**:
```python
# Imports and Setup
├── Standard library imports
├── Third-party imports (FastAPI, LangChain)
├── Configuration loading
└── App initialization

# Configuration
├── Directory setup
├── Component initialization
└── Global state management

# Utility Functions
└── get_file_loader()          # File type detection

# API Endpoints
├── startup_event()            # App startup
├── upload_document()          # POST /upload/
├── query_document()           # POST /query/
└── read_root()                # GET /

# Frontend (Embedded HTML)
├── HTML structure
├── CSS styling
└── JavaScript logic
```

**Key Components**:

1. **Document Upload Handler** (`upload_document`)
   ```python
   Flow:
   1. Receive file upload
   2. Save to disk
   3. Load with appropriate loader
   4. Split into chunks
   5. Generate embeddings
   6. Store in ChromaDB
   7. Return success response
   ```

2. **Query Handler** (`query_document`)
   ```python
   Flow:
   1. Receive question
   2. Initialize QA chain
   3. Embed question
   4. Search vector store
   5. Retrieve context
   6. Generate answer with LLM
   7. Return answer + sources
   ```

3. **Web Interface** (`read_root`)
   - Single-page application
   - HTMX for dynamic updates
   - Embedded CSS and JavaScript
   - Responsive design

#### 2. **config.py** (Configuration)

**Structure**:
```python
# Ollama Configuration
├── OLLAMA_BASE_URL          # Ollama service endpoint

# Model Configuration
├── LLM_MODEL                # Language model name
└── EMBEDDING_MODEL          # Embedding model name

# Document Processing
├── CHUNK_SIZE               # Text chunk size
└── CHUNK_OVERLAP            # Overlap between chunks

# Retrieval Configuration
└── RETRIEVAL_K              # Number of chunks to retrieve

# Storage Configuration
├── UPLOAD_DIR               # Upload directory path
└── CHROMA_DB_DIR            # Vector DB directory path
```

**Purpose**:
- Centralized configuration
- Easy model switching
- Parameter tuning
- Environment-specific settings

#### 3. **setup.py** (Setup Script)

**Structure**:
```python
# Functions
├── check_ollama()           # Verify Ollama installation
├── check_model()            # Check if model exists
├── pull_model()             # Download model
└── main()                   # Orchestrate setup

# Setup Flow
1. Check Ollama installation
2. Verify/download LLM model
3. Verify/download embedding model
4. Confirm successful setup
```

### Data Models

#### 1. **QueryRequest** (Pydantic)
```python
class QueryRequest(BaseModel):
    question: str                    # User's question
    chat_history: Optional[List[dict]] = []  # Conversation history
```

#### 2. **DocumentUpload** (Pydantic)
```python
class DocumentUpload(BaseModel):
    file_path: str                   # Path to uploaded file
```

#### 3. **Internal Data Structures**

**nosql_db** (Dictionary):
```python
{
    "vectordb": ChromaDB instance    # Vector store reference
}
```

**Response Formats**:
```python
# Upload Response
{
    "status": "success",
    "message": "Document 'filename' processed successfully"
}

# Query Response
{
    "answer": "Generated answer text",
    "source_documents": [
        {
            "content": "Chunk text",
            "metadata": {"source": "file.pdf", "page": 1}
        }
    ]
}
```

### Component Dependencies

```
app.py
├── config.py                # Configuration
├── fastapi                  # Web framework
├── langchain
│   ├── document_loaders     # File loading
│   ├── text_splitter        # Chunking
│   ├── embeddings           # Vector generation
│   ├── vectorstores         # ChromaDB
│   └── chains               # RetrievalQA
├── chromadb                 # Vector database
└── ollama (external)        # LLM service

setup.py
├── subprocess               # Command execution
├── sys                      # System operations
└── config.py                # Model configuration
```

### Error Handling Strategy

#### 1. **Upload Endpoint**
```python
try:
    # File processing
except Exception as e:
    raise HTTPException(status_code=400, detail=str(e))
```

#### 2. **Query Endpoint**
```python
# Validation checks
if "vectordb" not in nosql_db:
    raise HTTPException(status_code=400, detail="No document uploaded")

if not question:
    raise HTTPException(status_code=400, detail="Question required")

try:
    # Query processing
except Exception as e:
    raise HTTPException(status_code=500, detail=str(e))
```

#### 3. **Frontend Error Handling**
- Display error messages in chat
- Color-coded error states
- User-friendly error text
- Auto-hide success messages

### Configuration Management

#### Environment Variables (.env)
```bash
OLLAMA_BASE_URL=http://localhost:11434
LLM_MODEL=llama2
EMBEDDING_MODEL=nomic-embed-text
```

#### Config Hierarchy
1. Environment variables (highest priority)
2. config.py defaults
3. Hardcoded fallbacks

### Extension Points

#### 1. **Adding New File Types**
```python
# In get_file_loader()
elif file_path.endswith('.md'):
    return MarkdownLoader(file_path)
```

#### 2. **Custom Chunking Strategy**
```python
# Replace text_splitter
text_splitter = CharacterTextSplitter(
    separator="\n\n",
    chunk_size=500,
    chunk_overlap=50
)
```

#### 3. **Different Vector Store**
```python
# Replace ChromaDB
from langchain.vectorstores import FAISS
vectordb = FAISS.from_documents(texts, embeddings)
```

#### 4. **Alternative LLM**
```python
# Replace Ollama
from langchain.llms import HuggingFacePipeline
llm = HuggingFacePipeline.from_model_id(
    model_id="gpt2",
    task="text-generation"
)
```

---

## Data Flow

### Document Upload Flow

```
1. User selects file
   ↓
2. Browser sends multipart/form-data
   ↓
3. FastAPI receives UploadFile
   ↓
4. Save file to uploads/
   ↓
5. Detect file type → Select loader
   ↓
6. Load document → Extract text
   ↓
7. Split text into chunks (1000 chars, 200 overlap)
   ↓
8. Generate embeddings via Ollama (nomic-embed-text)
   ↓
9. Store vectors in ChromaDB
   ↓
10. Save vectordb reference in memory
   ↓
11. Return success response
   ↓
12. Update UI with success message
```

### Query Flow

```
1. User types question
   ↓
2. JavaScript sends POST request
   ↓
3. FastAPI receives question
   ↓
4. Validate vectordb exists
   ↓
5. Initialize Ollama LLM (llama2)
   ↓
6. Create RetrievalQA chain
   ↓
7. Embed question → Vector
   ↓
8. Search ChromaDB for similar vectors
   ↓
9. Retrieve top K chunks (K=3)
   ↓
10. Build context from chunks
   ↓
11. Send context + question to LLM
   ↓
12. LLM generates answer
   ↓
13. Return answer + source documents
   ↓
14. JavaScript displays answer in chat
```

### Embedding Generation Flow

```
Text Chunk
   ↓
Ollama API (POST /api/embeddings)
   ↓
nomic-embed-text model
   ↓
768-dimensional vector
   ↓
ChromaDB storage
```

### Vector Search Flow

```
Query Vector (768-dim)
   ↓
ChromaDB similarity search (cosine)
   ↓
Ranked results by similarity score
   ↓
Top K documents (K=3)
   ↓
Return with metadata
```

---

## Technical Stack

### Backend Technologies

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| **Web Framework** | FastAPI | 0.104.1 | HTTP server, API endpoints |
| **ASGI Server** | Uvicorn | 0.24.0 | Production server |
| **LLM Framework** | LangChain | 0.1.0 | RAG pipeline, chains |
| **Vector DB** | ChromaDB | 0.4.15 | Embedding storage |
| **Embeddings** | Sentence Transformers | 2.2.2 | Vector generation |
| **PDF Processing** | PyPDF | 3.17.1 | PDF text extraction |
| **Environment** | python-dotenv | 1.0.0 | Config management |
| **File Upload** | python-multipart | 0.0.6 | Multipart form handling |
| **Tokenization** | tiktoken | 0.5.1 | Token counting |

### Frontend Technologies

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **HTML** | HTML5 | Structure |
| **CSS** | CSS3 | Styling, animations |
| **JavaScript** | Vanilla JS | Interactivity |
| **AJAX** | HTMX 1.9.6 | Dynamic updates |
| **Fonts** | Google Fonts (Inter) | Typography |

### External Services

| Service | Purpose | Port |
|---------|---------|------|
| **Ollama** | LLM inference | 11434 |
| **FastAPI** | Web application | 8000 |

### Development Tools

| Tool | Purpose |
|------|---------|
| **Python venv** | Dependency isolation |
| **pip** | Package management |
| **Git** | Version control |
| **Batch scripts** | Windows automation |

### System Requirements

**Minimum**:
- Python 3.8+
- 8GB RAM
- 10GB disk space
- Windows/Linux/macOS

**Recommended**:
- Python 3.10+
- 16GB RAM
- 20GB disk space
- GPU (optional, for faster inference)

### Model Specifications

**llama2**:
- Size: ~4GB
- Parameters: 7B
- Context: 4096 tokens
- Use: Text generation

**nomic-embed-text**:
- Size: ~274MB
- Dimensions: 768
- Use: Text embeddings

---

## Security Considerations

### Data Privacy
- ✅ All processing happens locally
- ✅ No external API calls
- ✅ No data transmission over internet
- ✅ User has complete control

### Input Validation
- ✅ File type validation
- ✅ File size limits (implicit)
- ✅ Question validation
- ✅ XSS prevention (escapeHtml)

### File Handling
- ✅ Secure file storage
- ✅ Isolated upload directory
- ✅ No arbitrary file execution

### Potential Improvements
- [ ] Add authentication
- [ ] Implement rate limiting
- [ ] Add file size limits
- [ ] Sanitize file names
- [ ] Add CORS configuration
- [ ] Implement HTTPS

---

## Performance Characteristics

### Bottlenecks
1. **LLM Inference**: 2-10 seconds per query
2. **Document Upload**: Depends on file size
3. **Embedding Generation**: ~1 second per chunk

### Optimization Strategies
1. **Model Selection**: Use smaller models (orca-mini)
2. **Chunk Size**: Reduce for faster processing
3. **Retrieval K**: Lower K for faster search
4. **GPU Acceleration**: Enable Ollama GPU support
5. **Caching**: Cache frequent queries

### Scalability Limits
- **Documents**: Limited by disk space
- **Concurrent Users**: Single-threaded LLM
- **Query Rate**: ~6-30 queries/minute

---

## Testing Strategy

### Manual Testing
1. Upload different file types
2. Ask various questions
3. Test error scenarios
4. Verify source citations

### Automated Testing (Future)
- Unit tests for loaders
- Integration tests for endpoints
- End-to-end tests for workflows
- Performance benchmarks

---

## Deployment Options

### Local Development
```bash
uvicorn app:app --reload
```

### Production (Local)
```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

### Docker (Future)
```dockerfile
FROM python:3.10
# Install dependencies
# Copy application
# Expose port
CMD ["uvicorn", "app:app", "--host", "0.0.0.0"]
```

---

## Maintenance and Monitoring

### Logs
- Uvicorn access logs
- Application error logs
- Ollama service logs

### Health Checks
- Ollama availability
- ChromaDB connectivity
- Disk space monitoring

### Updates
- Model updates via Ollama
- Python package updates
- Security patches

---

## Conclusion

This architecture provides a **complete, privacy-focused, cost-effective solution** for document question-answering using modern RAG techniques and local LLM inference. The design prioritizes:

1. **Privacy**: Complete local processing
2. **Simplicity**: Easy setup and use
3. **Flexibility**: Configurable and extensible
4. **Performance**: Optimized for local execution
5. **Maintainability**: Clean, documented code

The modular architecture allows for easy extension and customization while maintaining a simple, understandable codebase suitable for learning and production use.
