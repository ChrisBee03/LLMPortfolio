# Quick Start Guide

Get your Multi-Modal Assistant up and running in 3 simple steps!

## Step 1: Install Dependencies

```bash
cd "C:\Seq_projects\LLM Portfolio\Phase 2\CascadeProjects\windsurf-project\multimodal-assistant"
pip install -r requirements.txt
```

**Note:** First installation will take a few minutes as it downloads PyTorch and other libraries.

## Step 2: Test Your Setup (Optional but Recommended)

```bash
python test_model.py
```

This will:
- Verify all dependencies are installed correctly
- Download the model (first time only, ~1GB)
- Test image captioning functionality
- Confirm everything is working

## Step 3: Run the Application

```bash
python app_simple.py
```

Then open your browser and go to: **http://localhost:8000**

## Using the Application

1. **Upload an Image**: Click the upload area and select an image from your computer
2. **Optional - Ask a Question**: Type a question about the image (e.g., "What is in this image?")
3. **Click "Analyze Image"**: The AI will process your image and provide a response

## Examples

### Image Captioning (No Text)
- Upload an image
- Leave the text field empty
- Click "Analyze Image"
- Get an automatic description of the image

### Visual Question Answering (With Text)
- Upload an image of a cat
- Type: "What animal is this?"
- Click "Analyze Image"
- Get: "a cat"

## Troubleshooting

If you encounter any errors, check [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for solutions.

Common fixes:
- **Padding Error**: Already fixed in the latest version, just restart the app
- **Tokenizer Error**: Run `python fix_dependencies.py`
- **Out of Memory**: Close other applications or use a smaller image

## Advanced Options

### Use the Full BLIP-2 Model

For better performance (requires more resources):
```bash
python app.py
```

This uses a larger model (~5GB) with better accuracy but requires more RAM and is slower on CPU.

## Need Help?

- Check [README.md](README.md) for detailed documentation
- See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for common issues
- Run `python test_model.py` to diagnose problems

---

**Enjoy your Multi-Modal AI Assistant! 🤖✨**
