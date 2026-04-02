from typing import List
from pathlib import Path
from pypdf import PdfReader
from langchain_core.documents import Document


class PDFLoader:
    """Load and process PDF files"""

    @staticmethod
    def load_pdf(file_path: str) -> List[Document]:
        """Load a PDF file and extract text"""
        documents = []
        reader = PdfReader(file_path)
        
        for page_num, page in enumerate(reader.pages):
            text = page.extract_text()
            doc = Document(
                page_content=text,
                metadata={"source": file_path, "page": page_num + 1}
            )
            documents.append(doc)
        
        return documents

    @staticmethod
    def load_multiple_pdfs(pdf_dir: str) -> List[Document]:
        """Load all PDFs from a directory"""
        pdf_path = Path(pdf_dir)
        all_documents = []
        
        if not pdf_path.exists():
            raise FileNotFoundError(f"Directory not found: {pdf_dir}")
        
        for pdf_file in pdf_path.glob("*.pdf"):
            print(f"Loading {pdf_file.name}...")
            documents = PDFLoader.load_pdf(str(pdf_file))
            all_documents.extend(documents)
        
        return all_documents
