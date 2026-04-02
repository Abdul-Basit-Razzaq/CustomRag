from typing import List, Optional
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from src.config import EMBEDDING_MODEL, FAISS_INDEX_DIR


class VectorStore:
    """Manage a local FAISS vector database"""

    def __init__(self):
        self.embeddings = OpenAIEmbeddings(model=EMBEDDING_MODEL)
        self.vector_store: Optional[FAISS] = None
        self.index_path = str(FAISS_INDEX_DIR)
        self.documents: List[Document] = []

    def _save(self):
        """Persist the FAISS index to disk."""
        if self.vector_store:
            self.vector_store.save_local(self.index_path)
            print(f"FAISS index saved to {self.index_path}")

    def create_vector_store(self, documents: List[Document]) -> FAISS:
        """Create a new FAISS vector store from documents."""
        print(f"Creating FAISS vector store with {len(documents)} documents...")
        self.documents.extend(documents)
        self.vector_store = FAISS.from_documents(documents, self.embeddings)
        self._save()
        print("FAISS vector store created and saved locally!")
        return self.vector_store

    def add_documents(self, documents: List[Document]):
        """Add documents to the existing FAISS vector store."""
        print(f"Adding {len(documents)} documents to FAISS index...")
        self.documents.extend(documents)
        if self.vector_store is None:
            self.vector_store = FAISS.from_documents(documents, self.embeddings)
        else:
            self.vector_store.add_documents(documents)
        self._save()
        print("Documents added and index saved!")

    def load_vector_store(self) -> Optional[FAISS]:
        """Load FAISS index from disk if it exists."""
        try:
            self.vector_store = FAISS.load_local(
                self.index_path,
                self.embeddings,
                allow_dangerous_deserialization=True,
            )
            print("FAISS index loaded from disk!")
            return self.vector_store
        except Exception as e:
            print(f"No existing FAISS index found (will create on first upload): {e}")
            return None

    def similarity_search(self, query: str, k: int = 4) -> List[Document]:
        """Search for similar documents."""
        if not self.vector_store:
            loaded = self.load_vector_store()
            if not loaded:
                print("Warning: FAISS index not loaded, cannot perform search")
                return []
        try:
            return self.vector_store.similarity_search(query, k=k)
        except Exception as e:
            print(f"Error during similarity search: {e}")
            return []

    def clear_collection(self) -> bool:
        """Delete the local FAISS index files."""
        import shutil
        try:
            shutil.rmtree(self.index_path, ignore_errors=True)
            import os
            os.makedirs(self.index_path, exist_ok=True)
            self.vector_store = None
            self.documents = []
            print("FAISS index cleared!")
            return True
        except Exception as e:
            print(f"Error clearing FAISS index: {e}")
            return False
