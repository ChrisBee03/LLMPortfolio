
```bash
python app.py
```


## What's Fixed:

✅ **Padding error** - Fixed by using separate models for captioning and Q&A
✅ **max_length warning** - Fixed by using `max_new_tokens` instead
✅ **Port conflict** - Killed the old process (port 8000 is now free)
✅ **Models downloaded** - Already cached, will load instantly

## Open in Browser:

Once started, go to: **http://localhost:8000**

## Features:

### 1. Image Description (No Question)
- Upload an image
- Leave question field empty
- Get automatic description

### 2. Visual Question Answering
- Upload an image
- Type a question (e.g., "What color is this?", "How many people?")
- Get specific answer

## Example Questions:

- "What is in this image?"
- "What color is the object?"
- "Is this indoors or outdoors?"
- "What is the person doing?"
- "How many items are visible?"

## Main File:

- **`app.py`** ← The main application file

## Quick Start Script:

Or simply double-click: **`start.bat`**

---

**Everything is ready! Just run the command above and start using your Multi-Modal Assistant!** 🚀
