# Backend API Server

This is the FastAPI backend for the RAG system.

## Running the Backend

```bash
python backend/main.py
```

Or with uvicorn directly:

```bash
uvicorn backend.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Endpoints

### 1. GET `/`
- **Description**: Root endpoint with available endpoints
- **Response**: List of available endpoints

### 2. GET `/status`
- **Description**: Check if vector store is loaded and document count
- **Response**:
  ```json
  {
    "status": "ready|not_ready",
    "message": "Status message",
    "documents_indexed": 0
  }
  ```

### 3. POST `/upload`
- **Description**: Upload a PDF file to the vector store
- **Parameters**: 
  - `file`: PDF file (multipart/form-data)
- **Response**:
  ```json
  {
    "status": "success",
    "filename": "document.pdf",
    "pages_indexed": 10,
    "message": "Successfully uploaded and indexed..."
  }
  ```

### 4. POST `/ask`
- **Description**: Ask a question about the documents
- **Request Body**:
  ```json
  {
    "question": "What is the constitution?",
    "k": 4
  }
  ```
- **Response**:
  ```json
  {
    "question": "What is the constitution?",
    "answer": "The constitution is...",
    "sources": ["document.pdf (Page 1)", "document.pdf (Page 2)"]
  }
  ```

### 5. POST `/clear`
- **Description**: Clear all documents from the vector store
- **Response**:
  ```json
  {
    "status": "success",
    "message": "All documents cleared"
  }
  ```

## Example Usage

### Upload PDF
```bash
curl -X POST -F "file=@Constitution.pdf" http://localhost:8000/upload
```

### Ask Question
```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What are the fundamental rights?", "k": 4}'
```

## Interactive Docs

When running the API, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
