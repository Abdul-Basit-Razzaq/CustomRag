from src.pdf_loader import PDFLoader
from src.vector_store import VectorStore
from src.rag_chain import RAGChain
from src.config import PDF_DIR


def setup_vector_database(pdf_directory: str):
    """Setup vector database from PDFs"""
    print("=" * 50)
    print("Setting up Vector Database")
    print("=" * 50)
    
    # Load PDFs
    documents = PDFLoader.load_multiple_pdfs(pdf_directory)
    
    if not documents:
        print("No PDFs found in the directory!")
        return
    
    print(f"Loaded {len(documents)} pages from PDFs")
    
    # Create vector store
    vs = VectorStore()
    vs.create_vector_store(documents)
    
    return vs


def ask_question(question: str, vs: VectorStore):
    """Ask a question and get an answer"""
    print("\n" + "=" * 50)
    print(f"Question: {question}")
    print("=" * 50)
    
    # Retrieve relevant documents
    relevant_docs = vs.similarity_search(question, k=4)
    
    print(f"\nFound {len(relevant_docs)} relevant documents")
    
    # Generate answer using RAG
    rag = RAGChain()
    answer = rag.answer_question(question, relevant_docs)
    
    print(f"\nAnswer:\n{answer}")
    return answer


if __name__ == "__main__":
    # Setup vector database
    vs = setup_vector_database(str(PDF_DIR))
    
    if vs:
        # Example questions
        questions = [
            "What is the main topic of the document?",
            "Can you summarize the key points?",
        ]
        
        for question in questions:
            ask_question(question, vs)
