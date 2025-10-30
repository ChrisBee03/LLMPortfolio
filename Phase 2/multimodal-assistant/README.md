# Multi-Modal Assistant

A local multi-modal assistant that can process both text and images using open-source models. This application uses BLIP-2, a powerful vision-language model that can understand and generate text based on images and optional text prompts.

## Features

- Process images and answer questions about them
- Generate descriptions for images
- Web-based interface for easy interaction
- Runs locally on your machine

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- CUDA-compatible GPU (recommended for better performance)
- At least 8GB of RAM (16GB+ recommended)

## Installation

1. Clone this repository or download the files
2. Navigate to the project directory
3. Create a virtual environment (recommended):
   ```
   python -m venv venv
   .\venv\Scripts\activate  # On Windows
   source venv/bin/activate  # On macOS/Linux
   ```
4. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Start the application:
   ```
   python app.py
   ```
   Or double-click `start.bat`

2. Open your web browser and go to `http://localhost:8000`

3. Upload an image using the file picker

4. Optionally, type a question about the image

5. Click "Analyze Image" to get a response from the model

## How It Works

The application uses two specialized BLIP models from Hugging Face:
- **BLIP Image Captioning** - For automatic image descriptions
- **BLIP VQA** - For visual question answering

Both models run locally on your machine, and all processing happens on your device (no external API calls).

## Customization

You can modify the following aspects in `app.py`:

- Change the models by modifying `CAPTION_MODEL_NAME` or `QA_MODEL_NAME`
- Adjust `max_new_tokens` in the generate() calls
- Customize the web interface in the HTML/CSS section

## Performance Notes

- The first run will download the model weights (several GB)
- Processing may be slow on CPU-only systems
- For better performance, use a CUDA-compatible GPU

## Troubleshooting

If you encounter any errors during setup or runtime, please refer to the [TROUBLESHOOTING.md](TROUBLESHOOTING.md) file for detailed solutions.

Common issues include:
- Tokenizer compatibility errors
- Out of memory errors
- Slow performance
- Model download failures

## License

This project is open source and available under the MIT License.
