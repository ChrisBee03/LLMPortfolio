"""
Configuration file for the Document Q&A Chatbot
"""

# Ollama Configuration
OLLAMA_BASE_URL = "http://localhost:11434"  # Default Ollama URL

# Model Configuration
LLM_MODEL = "llama2"  # Options: llama2, mistral, codellama, etc.
EMBEDDING_MODEL = "nomic-embed-text"  # Best embedding model for Ollama

# Document Processing Configuration
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Retrieval Configuration
RETRIEVAL_K = 3  # Number of relevant chunks to retrieve

# Upload Configuration
UPLOAD_DIR = "uploads"
CHROMA_DB_DIR = "./chroma_db"
