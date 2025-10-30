# Quick Start Guide

Get your Document Q&A Chatbot running in 5 minutes!

## Step 1: Install Ollama

### Windows
Download and install from: https://ollama.ai/download/windows

### macOS
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### Linux
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

## Step 2: Set Up Python Environment

```bash
# Navigate to project directory
cd windsurf-project

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Step 3: Download Models

Run the setup script:
```bash
python setup.py
```

This will automatically:
- Verify Ollama installation
- Download llama2 model (~4GB)
- Download nomic-embed-text model (~274MB)

**Note**: First-time download may take 5-10 minutes depending on your internet speed.

## Step 4: Start the Application

```bash
uvicorn app:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

## Step 5: Use the Chatbot

1. Open your browser and go to: http://localhost:8000

2. Upload a document:
   - Click "Choose File"
   - Select a PDF, TXT, DOC, or DOCX file
   - Click "Upload"
   - Wait for "Document processed successfully" message

3. Ask questions:
   - Type your question in the input box
   - Press "Send" or hit Enter
   - Wait for the AI to respond

## Example Questions to Try

Using the included `sample_document.txt`:

- "What is artificial intelligence?"
- "What are the three types of machine learning?"
- "What are some ethical considerations of AI?"
- "When was the field of AI founded?"
- "What is the difference between machine learning and deep learning?"

## Troubleshooting

### "Ollama not found"
- Make sure Ollama is installed
- Restart your terminal after installation
- Check if `ollama --version` works

### "Connection refused"
- Start Ollama service: `ollama serve`
- Check if Ollama is running on port 11434

### "Model not found"
- Run: `ollama pull llama2`
- Run: `ollama pull nomic-embed-text`

### Slow responses
- First query is always slower (model loading)
- Consider using a smaller model like "orca-mini"
- Ensure you have enough RAM (8GB minimum)

## Next Steps

- Read `README.md` for detailed documentation
- Check `PROJECT_SUMMARY.md` for architecture details
- Modify `config.py` to customize settings
- Try different models by updating `config.py`

## Tips

1. **Better Answers**: Upload focused documents rather than very large files
2. **Faster Performance**: Use smaller models or enable GPU acceleration
3. **Multiple Documents**: Upload a new document to replace the current one
4. **Privacy**: All processing happens locally - your documents never leave your machine

## Need Help?

- Check the troubleshooting section in `README.md`
- Review error messages in the terminal
- Ensure all dependencies are installed correctly

---

**Enjoy your private, local AI assistant!** 🚀
