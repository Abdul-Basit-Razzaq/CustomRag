# CustomRag - PDF Retrieval Augmented Generation

A complete RAG (Retrieval Augmented Generation) system that allows you to upload PDFs to Qdrant Cloud and ask questions using OpenAI's GPT.

## Features

- 📄 **PDF Loading**: Extract text from multiple PDF files
- ☁️ **Qdrant Cloud Storage**: Store document embeddings in Qdrant Cloud (scalable, managed vector database)
- 🤖 **GPT Integration**: Get intelligent answers powered by OpenAI's GPT
- 💬 **Interactive Chat**: Ask questions in a conversational interface
- 🔍 **Semantic Search**: Find relevant documents using vector similarity

## Project Structure

```
CustomRag/
├── data/
│   └── pdfs/              # Place your PDF files here
├── src/
│   ├── config.py          # Configuration settings
│   ├── pdf_loader.py      # PDF loading utilities
│   ├── vector_store.py    # Qdrant vector database management
│   ├── rag_chain.py       # RAG chain for Q&A
│   ├── main.py            # Main setup script
│   └── chat.py            # Interactive chat interface
├── requirements.txt       # Python dependencies
└── .env.example          # Environment variables template
```

## Prerequisites

- Python 3.8+
- OpenAI API key (get it from https://platform.openai.com/api-keys)
- Qdrant Cloud account (free tier available at https://qdrant.tech/cloud/)

## Setup Instructions

### 1. Set Up Qdrant Cloud

1. Go to [Qdrant Cloud](https://qdrant.tech/cloud/) and create a free account
2. Create a new cluster
3. Note your:
   - **Cluster URL** (e.g., `https://your-cluster-url.qdrant.io`)
   - **API Key** (found in cluster settings)

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your credentials:

```
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxx
QDRANT_URL=https://your-cluster-url.qdrant.io
QDRANT_API_KEY=your_qdrant_api_key_here
QDRANT_COLLECTION_NAME=pdf_documents
```

### 4. Add PDF Files

Place your PDF files in the `data/pdfs/` directory:

```bash
cp your_document.pdf data/pdfs/
```

## Usage

### Option 1: Interactive Chat (Recommended)

Start the interactive chat interface:

```bash
python -m src.chat
```

Then type your questions and get answers from your PDFs.

### Option 2: Run Main Script

```bash
python -m src.main
```

This will:
1. Load all PDFs from `data/pdfs/`
2. Create embeddings and upload them to Qdrant Cloud
3. Answer predefined questions

## How It Works

```
PDF Files
    ↓
PDF Loader (extracts text)
    ↓
OpenAI Embeddings (converts text to vectors)
    ↓
Qdrant Cloud (stores and indexes vectors)
    ↓
User Query
    ↓
Semantic Search (finds relevant documents)
    ↓
GPT-3.5-turbo (generates answer with context)
    ↓
User Response
```

1. **PDF Loading**: PDFs are loaded using PyPDF and converted to text
2. **Embeddings**: Text is converted to embeddings using OpenAI's embedding model
3. **Qdrant Storage**: Embeddings are stored in Qdrant Cloud for persistent, scalable storage
4. **Retrieval**: When you ask a question, similar documents are retrieved using vector similarity
5. **Generation**: GPT generates an answer based on retrieved context

## Configuration

Edit `src/config.py` to customize:

- `MODEL_NAME`: GPT model (default: gpt-3.5-turbo)
- `EMBEDDING_MODEL`: Embedding model (default: text-embedding-3-small)
- `QDRANT_COLLECTION_NAME`: Collection name in Qdrant

## Troubleshooting

### No PDFs found
- Ensure PDFs are in the `data/pdfs/` directory
- Check file permissions

### API Key Error
- Verify your OpenAI API key in `.env`
- Ensure you have credits available on your OpenAI account

### Qdrant Connection Error
- Verify your Qdrant URL and API key are correct
- Check your cluster is running on Qdrant Cloud
- Ensure your IP is allowed (check Qdrant Cloud firewall settings)

### Authentication Error
- Double-check the format of your credentials in `.env`
- Make sure there are no extra spaces in the `.env` file

## Benefits of Qdrant Cloud

✓ **Scalable**: Handle millions of vectors without local storage limitations
✓ **Managed Service**: No need to maintain infrastructure
✓ **Always Available**: Persistent storage across sessions
✓ **Fast**: Optimized search performance
✓ **Secure**: Enterprise-grade security and encryption
✓ **Free Tier**: Start with the free tier before upgrading

## Requirements

- Python 3.8+
- OpenAI API key
- Qdrant Cloud account
- See `requirements.txt` for all dependencies

## License

This project is open-source and available for educational purposes.

