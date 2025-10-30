# Document Q&A Chatbot with LangChain, ChromaDB, and Ollama

A custom Q&A chatbot that allows you to upload documents and ask questions about their content. Built with FastAPI, LangChain, ChromaDB, and powered by Ollama for completely local LLM inference.

## Features

- Upload PDF, TXT, DOC, and DOCX documents
- Natural language question answering
- Source document references for answers
- Simple web interface
- Persistent vector storage with ChromaDB
- **Completely local** - No API keys required!
- Uses Ollama for LLM inference

## Prerequisites

- Python 3.8+
- Ollama installed and running locally

## Installation

### 1. Install Ollama

First, install Ollama from [https://ollama.ai](https://ollama.ai)

Then pull the required models:
```bash
ollama pull llama2
ollama pull nomic-embed-text
```

### 2. Set up the Python environment

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd document-qa-chatbot
   ```

2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On Linux/Mac:
   source venv/bin/activate
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Quick Start

1. Run the setup script to verify Ollama and download models:
   ```bash
   python setup.py
   ```

2. Start the application:
   ```bash
   uvicorn app:app --reload
   ```

3. Open your web browser and navigate to `http://localhost:8000`

4. Upload a document using the upload form

5. Ask questions about the document in the chat interface

### Customization

You can customize the models and settings in `config.py`:

- `LLM_MODEL`: Change the language model (e.g., "mistral", "codellama")
- `EMBEDDING_MODEL`: Change the embedding model
- `CHUNK_SIZE`: Adjust document chunk size
- `RETRIEVAL_K`: Number of relevant chunks to retrieve

## API Endpoints

- `POST /upload/` - Upload a document
  - Accepts: PDF, TXT, DOC, DOCX files
  - Returns: Success message with document name
  
- `POST /query/` - Send a question about the document
  - Body: `{"question": "your question here"}`
  - Returns: Answer and source documents
  
- `GET /` - Web interface

## Project Structure

```
.
├── app.py              # Main FastAPI application
├── config.py           # Configuration settings
├── setup.py            # Setup script for Ollama
├── requirements.txt    # Python dependencies
├── README.md           # This file
├── .env.example        # Example environment variables
├── .gitignore          # Git ignore file
├── uploads/            # Uploaded documents (created at runtime)
└── chroma_db/          # ChromaDB vector storage (created at runtime)
```

## Supported Models

The application works with any Ollama model. Popular choices:

- **LLM Models**: llama2, mistral, codellama, vicuna, orca-mini
- **Embedding Models**: nomic-embed-text (recommended), all-minilm

To use a different model, update `config.py` and pull the model:
```bash
ollama pull <model-name>
```

## Troubleshooting

### Ollama not found
Make sure Ollama is installed and in your PATH. Download from [https://ollama.ai](https://ollama.ai)

### Connection refused
Ensure Ollama service is running:
```bash
ollama serve
```

### Model not found
Pull the required models:
```bash
ollama pull llama2
ollama pull nomic-embed-text
```

## Performance Tips

- For faster responses, use smaller models like "orca-mini"
- Adjust `CHUNK_SIZE` in config.py based on your documents
- Increase `RETRIEVAL_K` for more comprehensive answers

## License

MIT
