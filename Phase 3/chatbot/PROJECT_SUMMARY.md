# Document Q&A Chatbot - Project Summary

## Overview

This is a complete RAG (Retrieval-Augmented Generation) application that allows users to upload documents and ask questions about their content. The system uses **Ollama** for completely local LLM inference, eliminating the need for API keys or cloud services.

## Key Features

### 1. **Local-First Architecture**
- No API keys required
- All processing happens locally
- Complete privacy and data control
- No internet connection needed (after initial setup)

### 2. **Document Processing**
- Supports multiple file formats: PDF, TXT, DOC, DOCX
- Automatic text extraction and chunking
- Configurable chunk sizes for optimal performance

### 3. **Vector Storage with ChromaDB**
- Persistent vector storage
- Fast similarity search
- Efficient retrieval of relevant document chunks

### 4. **Question Answering**
- Natural language queries
- Context-aware responses
- Source document citations
- Configurable retrieval parameters

### 5. **Web Interface**
- Simple, intuitive UI
- Real-time chat interface
- File upload functionality
- Responsive design

## Technical Stack

### Backend
- **FastAPI**: Modern, fast web framework
- **LangChain**: Framework for LLM applications
- **ChromaDB**: Vector database for embeddings
- **Ollama**: Local LLM inference

### Frontend
- **HTML/CSS**: Clean, modern interface
- **HTMX**: Dynamic interactions without complex JavaScript

### Models
- **LLM**: Llama2 (configurable)
- **Embeddings**: nomic-embed-text (optimized for RAG)

## Architecture

```
┌─────────────┐
│   User      │
└──────┬──────┘
       │
       ▼
┌─────────────────────────────────────┐
│     FastAPI Web Application         │
│  ┌───────────────────────────────┐  │
│  │   Document Upload Handler     │  │
│  └───────────┬───────────────────┘  │
│              │                       │
│              ▼                       │
│  ┌───────────────────────────────┐  │
│  │   Text Splitter               │  │
│  │   (RecursiveCharacterSplitter)│  │
│  └───────────┬───────────────────┘  │
│              │                       │
│              ▼                       │
│  ┌───────────────────────────────┐  │
│  │   Ollama Embeddings           │  │
│  │   (nomic-embed-text)          │  │
│  └───────────┬───────────────────┘  │
│              │                       │
│              ▼                       │
│  ┌───────────────────────────────┐  │
│  │   ChromaDB Vector Store       │  │
│  └───────────┬───────────────────┘  │
│              │                       │
│              ▼                       │
│  ┌───────────────────────────────┐  │
│  │   Query Handler               │  │
│  └───────────┬───────────────────┘  │
│              │                       │
│              ▼                       │
│  ┌───────────────────────────────┐  │
│  │   Retrieval QA Chain          │  │
│  │   (LangChain)                 │  │
│  └───────────┬───────────────────┘  │
│              │                       │
│              ▼                       │
│  ┌───────────────────────────────┐  │
│  │   Ollama LLM (Llama2)         │  │
│  └───────────┬───────────────────┘  │
└──────────────┼───────────────────────┘
               │
               ▼
         ┌──────────┐
         │ Response │
         └──────────┘
```

## Workflow

### 1. Document Upload
1. User uploads a document through the web interface
2. Document is saved to the `uploads/` directory
3. Appropriate loader is selected based on file type
4. Document is loaded and split into chunks
5. Chunks are embedded using Ollama embeddings
6. Embeddings are stored in ChromaDB

### 2. Question Answering
1. User submits a question
2. Question is embedded using the same embedding model
3. Similar document chunks are retrieved from ChromaDB
4. Retrieved chunks are passed to the LLM as context
5. LLM generates an answer based on the context
6. Answer and source documents are returned to the user

## Configuration

All settings are centralized in `config.py`:

```python
# Model Configuration
LLM_MODEL = "llama2"
EMBEDDING_MODEL = "nomic-embed-text"

# Document Processing
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Retrieval
RETRIEVAL_K = 3
```

## Files Description

| File | Purpose |
|------|---------|
| `app.py` | Main FastAPI application with all endpoints |
| `config.py` | Configuration settings for models and parameters |
| `setup.py` | Setup script to verify Ollama and download models |
| `requirements.txt` | Python dependencies |
| `README.md` | User documentation |
| `.gitignore` | Git ignore patterns |
| `.env.example` | Example environment variables |
| `sample_document.txt` | Sample document for testing |

## API Endpoints

### `GET /`
Returns the web interface HTML

### `POST /upload/`
- **Purpose**: Upload and process a document
- **Input**: Multipart form data with file
- **Output**: Success message
- **Process**: Loads, chunks, embeds, and stores document

### `POST /query/`
- **Purpose**: Ask a question about the uploaded document
- **Input**: JSON with question
- **Output**: Answer and source documents
- **Process**: Retrieves relevant chunks and generates answer

## Advantages of This Implementation

### 1. **Privacy**
- All data stays on your machine
- No data sent to external APIs
- Complete control over your documents

### 2. **Cost**
- No API fees
- Free to use after initial setup
- Unlimited queries

### 3. **Customization**
- Easy to swap models
- Configurable parameters
- Extensible architecture

### 4. **Performance**
- Fast local inference (with proper hardware)
- No network latency
- Persistent storage for quick re-queries

### 5. **Simplicity**
- Clean codebase
- Easy to understand and modify
- Minimal dependencies

## Potential Improvements

1. **Multi-document Support**: Handle multiple documents simultaneously
2. **Chat History**: Maintain conversation context
3. **Advanced Retrieval**: Implement hybrid search (keyword + semantic)
4. **Document Management**: Add document listing and deletion
5. **User Authentication**: Add user accounts and document isolation
6. **Streaming Responses**: Stream LLM responses for better UX
7. **Model Selection UI**: Allow users to select models from the interface
8. **Export Functionality**: Export Q&A sessions
9. **Advanced Chunking**: Implement semantic chunking strategies
10. **Caching**: Cache frequent queries for faster responses

## Performance Considerations

### Hardware Requirements
- **Minimum**: 8GB RAM, modern CPU
- **Recommended**: 16GB+ RAM, GPU for faster inference
- **Storage**: ~10GB for models and data

### Optimization Tips
1. Use smaller models (orca-mini) for faster responses
2. Adjust chunk size based on document type
3. Tune retrieval_k based on document complexity
4. Use GPU acceleration if available
5. Consider quantized models for lower memory usage

## Use Cases

1. **Research**: Query academic papers and research documents
2. **Legal**: Search through contracts and legal documents
3. **Education**: Study materials and textbooks
4. **Business**: Company policies and documentation
5. **Personal**: Notes, articles, and personal documents

## Conclusion

This RAG application demonstrates a complete, production-ready implementation of document Q&A using modern LLM technologies. By leveraging Ollama for local inference, it provides a private, cost-effective, and customizable solution for document-based question answering.

The modular architecture makes it easy to extend and adapt to specific use cases, while the simple web interface ensures accessibility for non-technical users.
