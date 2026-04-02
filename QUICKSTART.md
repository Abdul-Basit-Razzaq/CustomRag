# Quick Start Guide - RAG Constitution of Pakistan

Complete setup and running instructions for the RAG application.

## Prerequisites

- Python 3.8+
- OpenAI API key
- Qdrant Cloud account
- Constitution of Pakistan PDF

## Step 1: Environment Setup

### 1.1 Create `.env` file

```bash
cp .env.example .env
```

### 1.2 Edit `.env` with your credentials

```
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxx
QDRANT_URL=https://your-cluster-name.qdrant.io
QDRANT_API_KEY=your_qdrant_api_key
QDRANT_COLLECTION_NAME=pdf_documents
```

**Get your credentials:**
- **OpenAI API Key**: https://platform.openai.com/api-keys
- **Qdrant Cloud**: https://qdrant.tech/cloud/
  1. Create account
  2. Create cluster
  3. Copy URL and API Key from settings

### 1.3 Install dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Qdrant Cloud Setup

### Create Collection

1. Go to Qdrant Cloud console
2. Select your cluster
3. Create new collection with these settings:
   - **Name**: `pdf_documents`
   - **Use case**: Global search
   - **Configuration**: Simple Single embedding
   - **Vector Dimension**: 1536 (text-embedding-3-small)
   - **Metric**: Cosine

## Step 3: Running the Application

### Terminal 1: Start Backend API

```bash
python backend/main.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Terminal 2: Start Frontend Server

```bash
cd frontend
python -m http.server 3000
```

You should see:
```
Serving HTTP on 0.0.0.0 port 3000
```

### Terminal 3: Open Frontend

Open your browser and go to:
```
http://localhost:3000
```

## Step 4: Using the Application

### Upload PDF

1. Click "📁 Click or drag PDF here" or drag Constitution.pdf onto it
2. Click "Upload PDF" button
3. Wait for "✓ Success! Indexed X pages"

### Ask Questions

Once PDF is uploaded:

1. Type a question: "What are fundamental rights?"
2. Click "Ask" or press Enter
3. Get answer with source references

### Example Questions

- "What are the fundamental rights in the constitution?"
- "What does article 8 say?"
- "Explain the rights of citizens"
- "What are the basic principles?"

## Step 5: API Testing

### Check API Status

```bash
curl http://localhost:8000/status
```

### Interactive API Docs

Visit: `http://localhost:8000/docs`

## Troubleshooting

### Port Already in Use

If port 8000 or 3000 is already used:

**For Backend (change port)**:
```bash
python backend/main.py --port 8001
```

Or edit `backend/main.py` last line:
```python
uvicorn.run(app, host="0.0.0.0", port=8001)
```

**For Frontend**:
```bash
python -m http.server 3001
```

Then update API_BASE in `frontend/index.html`:
```javascript
const API_BASE = 'http://localhost:8001';
```

### Cannot Upload PDF

- Backend not running? Start it with `python backend/main.py`
- Wrong port? Check `frontend/index.html` API_BASE
- CORS error? Make sure backend has CORS enabled

### No Answer from API

- OpenAI API key invalid? Check `.env`
- Qdrant connection failed? Verify URL and API key
- No documents uploaded? Upload PDF first

### CORS Error in Browser Console

Make sure backend is running with CORS enabled (default in code).

## Architecture Overview

```
┌─────────────────────────────────────────┐
│         Frontend (HTML/JS)              │
│  - PDF Upload Form                      │
│  - Chat Interface                       │
└──────────────┬──────────────────────────┘
               │ HTTP REST API
┌──────────────▼──────────────────────────┐
│      Backend API (FastAPI)              │
│  - /upload: Upload PDFs                 │
│  - /ask: Ask Questions                  │
│  - /status: Check Status                │
└──────────────┬──────────────────────────┘
               │
      ┌────────┴────────┐
      ▼                 ▼
┌──────────────┐  ┌──────────────┐
│ Qdrant Cloud │  │ OpenAI API   │
│ (Vector DB)  │  │ (GPT, Embed) │
└──────────────┘  └──────────────┘
```

## File Structure

```
CustomRag/
├── backend/
│   ├── main.py              # FastAPI server
│   └── README.md
├── frontend/
│   ├── index.html           # Web interface
│   └── README.md
├── src/
│   ├── config.py            # Configuration
│   ├── pdf_loader.py        # PDF loading
│   ├── vector_store.py      # Qdrant operations
│   ├── rag_chain.py         # Q&A chain
│   ├── main.py
│   └── chat.py
├── data/
│   └── pdfs/                # Upload PDFs here
├── .env                     # Your credentials
├── requirements.txt
└── QUICKSTART.md
```

## Next Steps

- Customize questions in the chat
- Upload multiple PDFs
- Deploy backend to cloud (Heroku, AWS, etc.)
- Deploy frontend (Netlify, Vercel, etc.)

## Support

For issues:
1. Check Terminal output for errors
2. Check browser console (F12)
3. Visit API docs at `http://localhost:8000/docs`

Enjoy your RAG application! 🚀
