# 🚀 START HERE - Running Your Document Q&A Chatbot

## Option 1: Quick Start (Recommended for Windows)

### Step 1: Install Dependencies
Double-click `install.bat` or run in terminal:
```bash
install.bat
```

### Step 2: Install Ollama
1. Download Ollama from: https://ollama.ai/download/windows
2. Install and run Ollama
3. Open a new terminal and run:
```bash
ollama pull llama2
ollama pull nomic-embed-text
```

### Step 3: Start the Application
Double-click `run.bat` or run in terminal:
```bash
run.bat
```

### Step 4: Open Your Browser
Go to: http://localhost:8000

---

## Option 2: Manual Setup

### 1. Create Virtual Environment
```bash
python -m venv venv
```

### 2. Activate Virtual Environment
```bash
# Windows:
.\venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Install Ollama Models
```bash
ollama pull llama2
ollama pull nomic-embed-text
```

### 5. Start the Application
```bash
uvicorn app:app --reload
```

### 6. Open Browser
Navigate to: http://localhost:8000

---

## ✅ Verification Checklist

Before running, make sure:
- [ ] Python 3.8+ is installed
- [ ] Ollama is installed and running
- [ ] Virtual environment is activated
- [ ] Dependencies are installed
- [ ] Models are downloaded (llama2, nomic-embed-text)

---

## 🎯 First Time Usage

1. **Upload a Document**
   - Click "Choose File"
   - Select `sample_document.txt` (included) or your own document
   - Click "Upload"
   - Wait for success message

2. **Ask Questions**
   - Type: "What is artificial intelligence?"
   - Press Enter or click "Send"
   - Wait for the AI response

3. **Try More Questions**
   - "What are the types of machine learning?"
   - "What are ethical considerations of AI?"
   - "When was AI founded?"

---

## 🔧 Troubleshooting

### "Ollama not found"
- Install Ollama from https://ollama.ai
- Restart your terminal
- Verify with: `ollama --version`

### "Connection refused"
- Make sure Ollama is running
- Start it with: `ollama serve`

### "Model not found"
- Download models:
  ```bash
  ollama pull llama2
  ollama pull nomic-embed-text
  ```

### "Module not found"
- Activate virtual environment
- Reinstall dependencies:
  ```bash
  pip install -r requirements.txt
  ```

### Port 8000 already in use
- Change port in command:
  ```bash
  uvicorn app:app --reload --port 8001
  ```

---

## 📱 What You'll See

### Web Interface
- Clean, modern design
- File upload section at top
- Chat interface below
- Real-time responses

### Expected Behavior
1. Upload takes 5-30 seconds (depending on document size)
2. First question may take 10-20 seconds (model loading)
3. Subsequent questions are faster (2-5 seconds)

---

## 🎓 Tips for Best Results

1. **Document Quality**: Use well-formatted documents
2. **Question Clarity**: Ask specific, clear questions
3. **Document Size**: Smaller, focused documents work better
4. **Model Choice**: Edit `config.py` to try different models

---

## 🆘 Need Help?

1. Check `QUICKSTART.md` for detailed instructions
2. Read `README.md` for troubleshooting
3. Review `PROJECT_SUMMARY.md` for technical details

---

## 🎉 You're Ready!

Your local AI assistant is ready to answer questions about your documents!

**Remember**: Everything runs locally - your documents never leave your machine! 🔒
