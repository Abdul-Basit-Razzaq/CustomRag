# Frontend

Simple HTML/JavaScript frontend for the RAG system.

## Running the Frontend

### Option 1: Simple HTTP Server (Recommended)

```bash
cd frontend
python -m http.server 3000
```

Then open `http://localhost:3000` in your browser.

### Option 2: Using Python SimpleHTTPServer

```bash
cd frontend
python -m SimpleHTTPServer 3000
```

### Option 3: Using Node.js

```bash
npm install -g http-server
http-server frontend -p 3000
```

## Features

- 📤 **PDF Upload**: Upload Constitution of Pakistan PDF with drag & drop
- 💬 **Interactive Chat**: Ask questions about the PDF
- 🔍 **Source Citations**: See which pages your answer came from
- 🎨 **Beautiful UI**: Modern, responsive interface
- ⚡ **Real-time Status**: Check if documents are loaded

## How to Use

1. **Start the backend API**:
   ```bash
   python backend/main.py
   ```

2. **Start the frontend server**:
   ```bash
   cd frontend
   python -m http.server 3000
   ```

3. **Open in browser**: `http://localhost:3000`

4. **Upload PDF**: Click or drag Constitution.pdf

5. **Ask Questions**: Type questions about the content

## Troubleshooting

### Cannot upload PDF
- Make sure backend API is running at `http://localhost:8000`
- Check browser console for errors (F12)
- Verify CORS is enabled in backend

### Questions not answered
- Upload PDF first
- Check backend status at `http://localhost:8000/status`
- Verify OpenAI API key is configured in `.env`
- Check Qdrant Cloud connection

## Browser Compatibility

- Chrome/Chromium ✓
- Firefox ✓
- Safari ✓
- Edge ✓
