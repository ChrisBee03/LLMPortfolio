@echo off
echo ========================================
echo Document Q&A Chatbot - Installation
echo ========================================
echo.

echo Step 1: Creating virtual environment...
python -m venv venv
echo.

echo Step 2: Activating virtual environment...
call venv\Scripts\activate.bat
echo.

echo Step 3: Installing dependencies...
pip install -r requirements.txt
echo.

echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Make sure Ollama is installed from https://ollama.ai
echo 2. Run: ollama pull llama2
echo 3. Run: ollama pull nomic-embed-text
echo 4. Run: run.bat to start the application
echo.
pause
