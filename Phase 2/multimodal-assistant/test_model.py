"""
Quick test script to verify the model loads and works correctly
"""

import torch
from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import requests
from io import BytesIO

def test_model():
    print("=" * 60)
    print("Testing Multi-Modal Assistant Setup")
    print("=" * 60)
    
    # Check device
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"\n✓ Device: {device}")
    if device == "cuda":
        print(f"  GPU: {torch.cuda.get_device_name(0)}")
    
    # Load model
    print("\n[1/3] Loading model...")
    try:
        processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
        model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
        model = model.to(device)
        print("✓ Model loaded successfully!")
    except Exception as e:
        print(f"✗ Error loading model: {e}")
        return False
    
    # Test with a sample image
    print("\n[2/3] Testing with sample image...")
    try:
        # Use a sample image from the internet
        url = "https://images.unsplash.com/photo-1518791841217-8f162f1e1131?w=400"
        response = requests.get(url, timeout=10)
        image = Image.open(BytesIO(response.content)).convert('RGB')
        print("✓ Sample image loaded")
    except Exception as e:
        print(f"✗ Could not load sample image: {e}")
        print("  Creating a blank test image instead...")
        image = Image.new('RGB', (224, 224), color='blue')
    
    # Test image captioning
    print("\n[3/3] Testing image captioning...")
    try:
        inputs = processor(
            image, 
            return_tensors="pt"
        ).to(device)
        
        with torch.no_grad():
            generated_ids = model.generate(**inputs, max_new_tokens=50)
        
        caption = processor.batch_decode(generated_ids, skip_special_tokens=True)[0].strip()
        print(f"✓ Caption generated: '{caption}'")
    except Exception as e:
        print(f"✗ Error generating caption: {e}")
        return False
    
    # Test with text prompt
    print("\n[4/4] Testing with text prompt...")
    try:
        text = "a photo of"
        inputs = processor(
            image,
            text,
            return_tensors="pt",
            padding="max_length",
            max_length=77,
            truncation=True
        ).to(device)
        
        with torch.no_grad():
            generated_ids = model.generate(**inputs, max_new_tokens=50)
        
        response = processor.batch_decode(generated_ids, skip_special_tokens=True)[0].strip()
        print(f"✓ Response generated: '{response}'")
    except Exception as e:
        print(f"✗ Error with text prompt: {e}")
        return False
    
    print("\n" + "=" * 60)
    print("✓ All tests passed! Your setup is working correctly.")
    print("=" * 60)
    print("\nYou can now run the application:")
    print("  python app_simple.py")
    
    return True

if __name__ == "__main__":
    success = test_model()
    exit(0 if success else 1)
