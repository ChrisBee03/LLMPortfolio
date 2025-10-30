# Troubleshooting Guide

## Issue: Tensor Padding Error

**Error Message:** `Unable to create tensor, you should probably activate padding with 'padding=True'`

**Cause:** The processor needs explicit padding parameters when processing images and text.

**Solution:** This has been fixed in the latest version of both `app.py` and `app_simple.py`. If you still see this error:

1. Make sure you're using the latest version of the files
2. The processor now includes `padding=True` and `truncation=True` parameters
3. Restart the application

---

## Issue: Tokenizer Compatibility Error

If you encounter the error `Exception: data did not match any variant of untagged enum ModelWrapper`, this is due to a compatibility issue between the `transformers` and `tokenizers` libraries.

### Solution 1: Reinstall Dependencies (Recommended)

1. **Uninstall existing packages:**
   ```bash
   pip uninstall transformers tokenizers -y
   ```

2. **Reinstall with updated versions:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Clear the Hugging Face cache (if issue persists):**
   ```bash
   # On Windows
   rmdir /s /q %USERPROFILE%\.cache\huggingface
   
   # On macOS/Linux
   rm -rf ~/.cache/huggingface
   ```

4. **Run the application again:**
   ```bash
   python app.py
   ```

### Solution 2: Use the Simpler Model (Faster Setup)

If you continue to have issues with BLIP-2, use the simpler BLIP model instead:

```bash
python app_simple.py
```

This uses `Salesforce/blip-image-captioning-base` which is:
- Smaller and faster to download (~1GB vs ~5GB)
- More stable with fewer dependencies
- Still very capable for image captioning and visual Q&A

### Solution 3: Manual Installation

If the above doesn't work, try installing packages individually:

```bash
pip install torch==2.1.0 torchvision==0.16.0
pip install transformers==4.36.0
pip install tokenizers==0.15.0
pip install fastapi==0.104.1 uvicorn==0.24.0
pip install python-multipart==0.0.6
pip install Pillow==10.1.0
pip install accelerate==0.25.0
```

## Common Issues

### Issue: Out of Memory

**Symptoms:** The application crashes or freezes when loading the model.

**Solutions:**
- Use `app_simple.py` instead (smaller model)
- Close other applications to free up RAM
- If on GPU, reduce batch size or use CPU mode

### Issue: Slow Performance

**Symptoms:** Image processing takes a long time.

**Solutions:**
- Ensure you have a CUDA-compatible GPU
- Install CUDA toolkit if not already installed
- Use the simpler model (`app_simple.py`)

### Issue: Model Download Fails

**Symptoms:** Connection errors or timeouts during first run.

**Solutions:**
- Check your internet connection
- Try using a VPN if Hugging Face is blocked
- Manually download the model:
  ```python
  from transformers import BlipProcessor, BlipForConditionalGeneration
  
  processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
  model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
  ```

## Verification Steps

After fixing the issue, verify the installation:

```python
python -c "from transformers import BlipProcessor; print('Success!')"
```

If this prints "Success!", you're ready to run the application!

## Still Having Issues?

1. Check Python version: `python --version` (should be 3.8+)
2. Check pip version: `pip --version`
3. Try creating a fresh virtual environment
4. Check system requirements (8GB+ RAM recommended)
