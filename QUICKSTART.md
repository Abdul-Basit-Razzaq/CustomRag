# Quick Start Guide - LawMan Bot (FAISS Local Architecture)

Get up and running with the RAG application in 5 minutes!

## Prerequisites
- Python 3.8+
- An OpenAI API key
- Any PDF to practice with

---

## Step 1: Environment Setup

### 1.1 Secure an OpenAI API Key
Visit https://platform.openai.com/api-keys to get your secret API key.

### 1.2 Create `.env` file
Run the following in the root of the project to initialize an empty environment config:
```bash
cp .env.example .env
```

### 1.3 Edit `.env` with your API key
Open `.env` in any text editor and insert your key:
```ini
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxx
```
*(No need for Qdrant Cloud keys anymore! The embeddings run natively on your machine using FAISS.)*

### 1.4 Install dependencies
Install the required RAG components including FastAPI, Langchain, and FAISS.
```bash
pip install -r requirements.txt
```

---

## Step 2: Running the Servers

This app features a high-performance backend API combined with a beautiful glassmorphism single-page frontend.

### Terminal 1: Start Backend API
From the root of `CustomRag/`:
```bash
python backend/main.py
```
You should see:
> `INFO:     Uvicorn running on http://0.0.0.0:8000`

### Terminal 2: Start Frontend UI
From the root of `CustomRag/`, jump into the frontend directory:
```bash
cd frontend
python -m http.server 3000
```
You should see:
> `Serving HTTP on 0.0.0.0 port 3000`

---

## Step 3: Using the Application

Open your favorite browser and browse to:
**http://localhost:3000**

### 3.1 Upload a PDF
1. Look for the circular **`+`** button attached to your question input bar.
2. Click it and select your PDF (e.g. `Constitution.pdf`).
3. The server will rapidly process and save your vectors directly to your local file storage (`vector_store/faiss_index/`). Check the chat logs for the beautiful `✓` success status!

### 3.2 Ask Questions
You're completely set up. Query your document!
- *"What are the fundamental rights highlighted in this document?"*
- *"Summarize article 8"*

---

## FAQ & Troubleshooting

- **Do I need to re-upload PDFs if I restart the server?**
  **No.** FAISS elegantly saves your vectors to your disk in `vector_store/` every time you upload a document. If you shut down the backend and boot it back up later, it automatically loads your entire catalog from the disk exactly where you left off. 

- **How do I clear the database?**
  You can make an HTTP request to `http://localhost:8000/clear` to wipe all original PDFs and the embedded vector store simultaneously.

- **Port Conflict Errors?**
  Run the frontend on a different port: `python -m http.server 8080`.
  If the backend port 8000 is occupied, you can change the host port inside `backend/main.py`, but you MUST ALSO change `const API_BASE = 'http://localhost:8008'` in your `frontend/index.html`.
