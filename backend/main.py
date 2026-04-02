from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import sys
from pathlib import Path
import json
from datetime import datetime

# Add parent directory to path to import src modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.pdf_loader import PDFLoader
from src.json_loader import JSONLoader
from src.vector_store import VectorStore
from src.rag_chain import RAGChain
from src.config import PDF_DIR, JSON_DIR, UPLOADS_DIR

app = FastAPI(
    title="Lawio Bot API",
    description="Upload legal documents and ask questions using AI",
    version="1.1.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global instances
vector_store = VectorStore()
rag_chain = RAGChain()


class QuestionRequest(BaseModel):
    question: str
    k: int = 4  # Number of relevant documents to retrieve


class QuestionResponse(BaseModel):
    question: str
    answer: str
    sources: list


@app.on_event("startup")
async def startup_event():
    """Load vector store on startup"""
    print("Loading vector store...")
    if not vector_store.load_vector_store():
        print("No existing vector store found. Upload documents first.")


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Lawio Bot API",
        "endpoints": {
            "upload_pdf": "POST /upload",
            "upload_json": "POST /upload-json",
            "ask_question": "POST /ask",
            "status": "GET /status"
        }
    }


@app.get("/status")
async def status():
    """Check if vector store is loaded"""
    has_store = vector_store.vector_store is not None
    return {
        "status": "ready" if has_store else "not_ready",
        "message": "Vector store loaded" if has_store else "No documents uploaded yet",
        "documents_indexed": len(vector_store.documents) if has_store else 0
    }


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    """Upload a PDF file and add to vector store"""
    try:
        # Validate file type
        if not file.filename.endswith('.pdf'):
            raise HTTPException(status_code=400, detail="Only PDF files are allowed")
        
        # Save uploaded file to uploads directory (original storage)
        UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
        saved_path = UPLOADS_DIR / file.filename
        content = await file.read()

        with open(saved_path, 'wb') as f:
            f.write(content)

        print(f"Processing {file.filename}...")

        # Load PDF and create embeddings directly from uploads/ path
        documents = PDFLoader.load_pdf(str(saved_path))
        print(f"Extracted {len(documents)} pages from {file.filename}")

        # Add to vector store
        if vector_store.vector_store is None:
            # Create new vector store
            vector_store.create_vector_store(documents)
        else:
            # Add to existing vector store
            vector_store.add_documents(documents)

        import os
        # Delete original file to conserve storage, as the relevant data is now inside FAISS
        try:
            if saved_path.exists():
                os.remove(saved_path)
                print(f"Deleted original PDF payload to conserve disk space.")
        except Exception as e:
            print(f"Warning: could not delete temporary PDF: {e}")
        # Write metadata for reprocessing / audit
        try:
            metadata_file = UPLOADS_DIR / "uploads_metadata.json"
            entry = {
                "filename": file.filename,
                "saved_path": str(saved_path),
                "uploaded_at": datetime.utcnow().isoformat() + "Z",
                "pages_indexed": len(documents)
            }

            if metadata_file.exists():
                try:
                    with open(metadata_file, 'r', encoding='utf-8') as mf:
                        meta = json.load(mf)
                except Exception:
                    meta = []
            else:
                meta = []

            meta.append(entry)

            with open(metadata_file, 'w', encoding='utf-8') as mf:
                json.dump(meta, mf, indent=2)
        except Exception as me:
            print(f"Warning: failed to write upload metadata: {me}")

        return {
            "status": "success",
            "filename": file.filename,
            "pages_indexed": len(documents),
            "message": f"Successfully uploaded and indexed {len(documents)} pages",
            "saved_path": str(saved_path)
        }
    
    except Exception as e:
        print(f"Error uploading PDF: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/upload-json")
async def upload_json(file: UploadFile = File(...)):
    """Upload a JSON file and add to vector store"""
    try:
        if not file.filename.endswith('.json'):
            raise HTTPException(status_code=400, detail="Only JSON files are allowed")

        file_path = JSON_DIR / file.filename
        content = await file.read()

        with open(file_path, 'wb') as f:
            f.write(content)

        print(f"Processing {file.filename}...")

        documents = JSONLoader.load_json(str(file_path))
        if not documents:
            raise HTTPException(status_code=400, detail="No valid records found in JSON file")

        if vector_store.vector_store is None:
            vector_store.create_vector_store(documents)
        else:
            vector_store.add_documents(documents)

        return {
            "status": "success",
            "filename": file.filename,
            "records_indexed": len(documents),
            "message": f"Successfully uploaded and indexed {len(documents)} records"
        }

    except HTTPException:
        raise
    except Exception as e:
        print(f"Error uploading JSON: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ask", response_model=QuestionResponse)
async def ask_question(request: QuestionRequest):
    """Ask a question about the documents"""
    try:
        if vector_store.vector_store is None:
            raise HTTPException(
                status_code=400,
                detail="No documents uploaded yet. Please upload PDFs first."
            )
        
        # Retrieve relevant documents
        relevant_docs = vector_store.similarity_search(request.question, k=request.k)
        
        if not relevant_docs:
            return QuestionResponse(
                question=request.question,
                answer="No relevant information found in the documents.",
                sources=[]
            )
        
        # Generate answer using RAG
        answer = rag_chain.answer_question(request.question, relevant_docs)
        
        # Extract sources
        sources = []
        for doc in relevant_docs:
            source = doc.metadata.get("source", "Unknown")
            page = doc.metadata.get("page")
            article_number = doc.metadata.get("article_number")
            article_title = doc.metadata.get("article_title")
            record_id = doc.metadata.get("record_id")

            parts = [Path(source).name]
            if page is not None:
                parts.append(f"Page {page}")
            if article_number:
                parts.append(f"Article {article_number}")
            if article_title:
                parts.append(article_title)
            if record_id is not None:
                parts.append(f"Record {record_id}")

            sources.append(" - ".join(parts))
        
        return QuestionResponse(
            question=request.question,
            answer=answer,
            sources=list(set(sources))  # Remove duplicates
        )
    
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error answering question: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/clear")
async def clear_documents():
    """Clear all documents from vector store"""
    try:
        vector_store.vector_store = None
        vector_store.documents = []
        
        # Delete PDF files
        for pdf_file in PDF_DIR.glob("*.pdf"):
            try:
                pdf_file.unlink()
            except Exception:
                pass

        # Delete uploads (originals) and metadata
        for uploaded in UPLOADS_DIR.glob("*.pdf"):
            try:
                uploaded.unlink()
            except Exception:
                pass
        metadata_file = UPLOADS_DIR / "uploads_metadata.json"
        if metadata_file.exists():
            try:
                metadata_file.unlink()
            except Exception:
                pass

        # Delete JSON files
        for json_file in JSON_DIR.glob("*.json"):
            json_file.unlink()
        
        return {
            "status": "success",
            "message": "All documents cleared"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/clear-vectorstore")
async def clear_vectorstore():
    """Clear only the Qdrant vector store without deleting local files"""
    try:
        success = vector_store.clear_collection()
        if success:
            return {
                "status": "success",
                "message": "Vector store cleared. You can now re-upload your documents."
            }
        else:
            raise HTTPException(status_code=500, detail="Failed to clear vector store")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
