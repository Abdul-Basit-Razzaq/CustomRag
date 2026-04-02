from src.pdf_loader import PDFLoader
from src.vector_store import VectorStore
from src.rag_chain import RAGChain
from src.config import PDF_DIR


def interactive_chat():
    """Interactive chatbot for asking questions about PDFs"""
    print("\n" + "=" * 60)
    print("RAG - Retrieval Augmented Generation with GPT")
    print("=" * 60)
    
    # Load or create vector store
    vs = VectorStore()
    
    if not vs.load_vector_store():
        print("\nNo vector store found. Creating from PDFs...")
        documents = PDFLoader.load_multiple_pdfs(str(PDF_DIR))
        if not documents:
            print("No PDFs found in 'data/pdfs' directory!")
            return
        vs.create_vector_store(documents)
    
    print("\n✓ Vector store ready!")
    print("Type 'exit' to quit\n")
    
    rag = RAGChain()
    
    while True:
        question = input("You: ").strip()
        
        if question.lower() == 'exit':
            print("Goodbye!")
            break
        
        if not question:
            continue
        
        # Retrieve relevant documents
        relevant_docs = vs.similarity_search(question, k=4)
        
        # Generate answer
        answer = rag.answer_question(question, relevant_docs)
        print(f"\nAssistant: {answer}\n")


if __name__ == "__main__":
    interactive_chat()
