# LawMan Bot - AI Legal Assistant

A complete RAG (Retrieval Augmented Generation) system that allows you to upload legal PDFs and ask intelligent questions using OpenAI's GPT models and a lightning-fast local FAISS vector database.

## Features

-  **In-App PDF Loading**: Seamlessly upload documents via a beautiful glassmorphism frontend interface.
- ⚡ **Local FAISS Vector DB**: Lightning-fast offline document vector embeddings using FAISS. No cloud setup, no connection drops, and zero latency.
-  **GPT Integration**: Get incredibly accurate contextual answers powered by OpenAI (`gpt-3.5-turbo`).
-  **Interactive Chat UI**: Beautiful dark/light mode toggleable chat interface with rich markdown support for answers (lists, headings, bold text).
-  **Semantic Search**: Matches your query dynamically against local high-dimensional vectors to pull the exact legal context.

## Project Structure

```
CustomRag/
├── data/
│   └── pdfs/              # Working copies of uploaded PDFs
├── frontend/
│   └── index.html         # Rich HTML/CSS/JS glassmorphism UI
├── src/
│   ├── config.py          # Configuration settings & paths
│   ├── pdf_loader.py      # PyPDF text extraction
│   ├── vector_store.py    # FAISS local vector database management
│   ├── rag_chain.py       # RAG logic & LLM generation
│   └── main.py            # Legacy scripts
├── backend/
│   └── main.py            # FastAPI REST backend server
├── vector_store/
│   └── faiss_index/       # Your persistent local vector database location!
├── requirements.txt       # Python dependencies
└── .env.example           # Environment variables template
```

## Prerequisites

- Python 3.8+
- An OpenAI API key (grab yours at [platform.openai.com/api-keys](https://platform.openai.com/api-keys))

*(Note: We no longer require Qdrant Cloud! Vector storage is handled fully automatically on your local disk.)*

## Setup Instructions

### 1. Install Dependencies

You need to install the required Python libraries. It's recommended to do this within a virtual environment.

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit your new `.env` file and insert your OpenAI key:

```ini
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxx
```

*(If you were using older versions of this project, you can safely delete the `QDRANT_URL`, `QDRANT_API_KEY`, and `QDRANT_COLLECTION_NAME` variables.)*

## Usage

### 1. Start the API Backend
Open a terminal at the project root and start the FastAPI server:
```bash
python backend/main.py
```
*The server will start up on `http://0.0.0.0:8000`.*

### 2. Start the Frontend UI
Open a **second terminal** window, navigate to the `frontend/` folder, and spin up a lightweight python server:
```bash
cd frontend
python -m http.server 3000
```

### 3. Open the App!
Navigate your browser to `http://localhost:3000`. You will see the **LawMan Bot** interface.
- 📁 **Upload Docs:** Click the sleek circular `+` button in your chat bar to upload a PDF directly to your local FAISS database.
- 💬 **Ask Questions:** Once uploaded, type queries related to your legal text.

## How It Works Under the Hood

1. **Local Uploading**: When you click `+` and upload a PDF, the backend receives the form data and extracts text using `PyPDF`.
2. **FAISS Indexing**: Text chunks are immediately converted to 1536-dimensional semantic vectors via OpenAI `text-embedding-3-small` and saved in-memory via FAISS.
3. **Disk Persistence**: Once indexing is done, FAISS automatically persists your database to `vector_store/faiss_index/`. If you restart the server, your past embedded PDFs are loaded instantly.
4. **Context Generation**: When you ask a query, it searches the local FAISS index for the top `N` most relevant chunks and passes them to `gpt-3.5-turbo` to formulate the perfectly accurate answer.

## Troubleshooting

- **"No Backend connection" / Chat not responding?**
  Double check that terminal 1 (`backend/main.py`) hasn't thrown an error and is actively running on port 8000. 
- **"Port already in use"?**
  If port 3000 or 8000 is occupied, you can run the servers on different ports. Remember to update the `API_BASE` const inside `frontend/index.html` if you shift the backend port!
- **Data Deletion / Hard Reset**
  If you want to clear your local database, simply make a POST request to `/clear` or manually delete the files inside `vector_store/faiss_index/`.
