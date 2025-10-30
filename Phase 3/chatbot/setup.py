"""
Setup script to verify Ollama installation and download required models
"""
import subprocess
import sys
import os

def check_ollama_installed():
    """Check if Ollama is installed"""
    try:
        result = subprocess.run(['ollama', '--version'], 
                              capture_output=True, 
                              text=True, 
                              timeout=5)
        if result.returncode == 0:
            print("✓ Ollama is installed")
            return True
        else:
            print("✗ Ollama is not installed")
            return False
    except (subprocess.TimeoutExpired, FileNotFoundError):
        print("✗ Ollama is not installed")
        return False

def check_ollama_running():
    """Check if Ollama service is running"""
    try:
        result = subprocess.run(['ollama', 'list'], 
                              capture_output=True, 
                              text=True, 
                              timeout=5)
        if result.returncode == 0:
            print("✓ Ollama service is running")
            return True
        else:
            print("✗ Ollama service is not running")
            return False
    except subprocess.TimeoutExpired:
        print("✗ Ollama service is not responding")
        return False

def pull_model(model_name):
    """Pull a model from Ollama"""
    print(f"\nPulling {model_name}...")
    try:
        result = subprocess.run(['ollama', 'pull', model_name], 
                              capture_output=True, 
                              text=True)
        if result.returncode == 0:
            print(f"✓ {model_name} downloaded successfully")
            return True
        else:
            print(f"✗ Failed to download {model_name}")
            print(result.stderr)
            return False
    except Exception as e:
        print(f"✗ Error downloading {model_name}: {str(e)}")
        return False

def main():
    print("=" * 50)
    print("Document Q&A Chatbot Setup")
    print("=" * 50)
    
    # Check Ollama installation
    if not check_ollama_installed():
        print("\nPlease install Ollama from: https://ollama.ai")
        print("After installation, run this script again.")
        sys.exit(1)
    
    # Check if Ollama is running
    if not check_ollama_running():
        print("\nPlease start Ollama service and run this script again.")
        print("You can start it by running: ollama serve")
        sys.exit(1)
    
    # Pull required models
    print("\n" + "=" * 50)
    print("Downloading required models...")
    print("=" * 50)
    
    models = ['llama2', 'nomic-embed-text']
    success = True
    
    for model in models:
        if not pull_model(model):
            success = False
    
    if success:
        print("\n" + "=" * 50)
        print("✓ Setup completed successfully!")
        print("=" * 50)
        print("\nYou can now run the application with:")
        print("  uvicorn app:app --reload")
    else:
        print("\n" + "=" * 50)
        print("✗ Setup completed with errors")
        print("=" * 50)
        print("\nPlease resolve the errors and try again.")
        sys.exit(1)

if __name__ == "__main__":
    main()
