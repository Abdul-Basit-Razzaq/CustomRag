from typing import List, Optional
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
try:
    from langchain_qdrant import QdrantVectorStore
    USE_NEW_API = True
except ImportError:
    from langchain_qdrant import Qdrant as QdrantVectorStore
    USE_NEW_API = False

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
from src.config import (
    QDRANT_URL,
    QDRANT_API_KEY,
    QDRANT_COLLECTION_NAME,
    EMBEDDING_MODEL,
)


class VectorStore:
    """Manage Qdrant vector database operations"""

    def __init__(self):
        self.embeddings = OpenAIEmbeddings(model=EMBEDDING_MODEL)
        self.qdrant_client = QdrantClient(
            url=QDRANT_URL,
            api_key=QDRANT_API_KEY
        )
        self.vector_store = None
        self.collection_name = QDRANT_COLLECTION_NAME
        self.documents = []

    def create_vector_store(self, documents: List[Document]) -> QdrantVectorStore:
        """Create Qdrant vector store from documents"""
        print(f"Creating Qdrant vector store with {len(documents)} documents...")
        
        self.documents.extend(documents)
        
        # Check if collection exists, if not create it
        try:
            self.qdrant_client.get_collection(self.collection_name)
            print(f"Collection '{self.collection_name}' already exists. Adding documents...")
        except Exception:
            print(f"Creating new collection '{self.collection_name}'...")
            # Get vector size from embedding
            vector_size = len(self.embeddings.embed_query("test"))
            self.qdrant_client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
            )
        
        # Create vector store using the correct API
        self.vector_store = QdrantVectorStore.from_documents(
            documents,
            self.embeddings,
            url=QDRANT_URL,
            api_key=QDRANT_API_KEY,
            collection_name=self.collection_name,
        )
        
        print("Vector store created and stored in Qdrant Cloud!")
        return self.vector_store

    def add_documents(self, documents: List[Document]):
        """Add documents to existing vector store"""
        if not self.vector_store:
            self.load_vector_store()
        
        print(f"Adding {len(documents)} documents to Qdrant...")
        self.documents.extend(documents)
        
        # Add documents using Qdrant
        self.vector_store.add_documents(documents)
        print(f"Documents added successfully!")

    def load_vector_store(self) -> Optional[QdrantVectorStore]:
        """Load vector store from Qdrant"""
        try:
            # Use the correct API from langchain_qdrant
            self.vector_store = QdrantVectorStore.from_existing_collection(
                embedding=self.embeddings,
                collection_name=self.collection_name,
                url=QDRANT_URL,
                api_key=QDRANT_API_KEY,
            )
            print("Vector store loaded from Qdrant Cloud!")
            return self.vector_store
        except Exception as e:
            print(f"Error loading vector store: {e}")
            import traceback
            traceback.print_exc()
            return None

    def similarity_search(self, query: str, k: int = 4) -> List[Document]:
        """Search for similar documents"""
        if not self.vector_store:
            loaded = self.load_vector_store()
            if not loaded:
                print("Warning: Vector store not loaded, cannot perform search")
                return []
        
        try:
            return self.vector_store.similarity_search(query, k=k)
        except Exception as e:
            print(f"Error during similarity search: {e}")
            return []

    def clear_collection(self):
        """Delete the entire collection from Qdrant"""
        try:
            self.qdrant_client.delete_collection(collection_name=self.collection_name)
            print(f"Collection '{self.collection_name}' deleted successfully!")
            self.vector_store = None
            self.documents = []
            return True
        except Exception as e:
            print(f"Error deleting collection: {e}")
            return False


