#!/usr/bin/env python3
"""
PDF Upload Script for CustomRAG
Upload PDF files to the RAG backend for indexing
"""

import os
import sys
import requests
from pathlib import Path


API_BASE = "http://localhost:8000"


def upload_pdf(file_path):
    """
    Upload a PDF file to the RAG backend
    
    Args:
        file_path: Path to the PDF file to upload
    """
    # Check if file exists
    if not os.path.exists(file_path):
        print(f"❌ Error: File not found: {file_path}")
        return False
    
    # Check if file is a PDF
    if not file_path.lower().endswith('.pdf'):
        print(f"❌ Error: File must be a PDF: {file_path}")
        return False
    
    print(f"📤 Uploading: {file_path}")
    print("⏳ Processing and indexing...")
    
    try:
        # Prepare the file for upload
        with open(file_path, 'rb') as f:
            files = {'file': (os.path.basename(file_path), f, 'application/pdf')}
            
            # Upload to backend
            response = requests.post(
                f"{API_BASE}/upload",
                files=files,
                timeout=300  # 5 minutes timeout for large files
            )
        
        # Check response
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Success!")
            print(f"   📄 Filename: {data.get('filename', 'N/A')}")
            print(f"   📊 Pages indexed: {data.get('pages_indexed', 'N/A')}")
            print(f"   💬 You can now ask questions about this document!")
            return True
        else:
            error_data = response.json()
            print(f"❌ Upload failed: {error_data.get('detail', 'Unknown error')}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"❌ Error: Cannot connect to backend at {API_BASE}")
        print("   Make sure the backend server is running:")
        print(f"   python backend/main.py")
        return False
    
    except requests.exceptions.Timeout:
        print("❌ Error: Upload timed out. File might be too large.")
        return False
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False


def upload_directory(dir_path):
    """
    Upload all PDF files from a directory
    
    Args:
        dir_path: Path to directory containing PDF files
    """
    if not os.path.isdir(dir_path):
        print(f"❌ Error: Directory not found: {dir_path}")
        return
    
    pdf_files = list(Path(dir_path).glob("*.pdf"))
    
    if not pdf_files:
        print(f"❌ No PDF files found in: {dir_path}")
        return
    
    print(f"📁 Found {len(pdf_files)} PDF file(s) in {dir_path}")
    print()
    
    success_count = 0
    for pdf_file in pdf_files:
        if upload_pdf(str(pdf_file)):
            success_count += 1
        print()
    
    print(f"✅ Successfully uploaded {success_count}/{len(pdf_files)} files")


def main():
    """Main function"""
    print("=" * 60)
    print("📚 CustomRAG PDF Upload Tool")
    print("=" * 60)
    print()
    
    if len(sys.argv) < 2:
        print("Usage:")
        print(f"  {sys.argv[0]} <pdf_file>           # Upload a single PDF")
        print(f"  {sys.argv[0]} <directory>          # Upload all PDFs in directory")
        print()
        print("Examples:")
        print(f"  {sys.argv[0]} data/pdfs/constitution.pdf")
        print(f"  {sys.argv[0]} data/pdfs/")
        sys.exit(1)
    
    path = sys.argv[1]
    
    # Check if it's a file or directory
    if os.path.isfile(path):
        upload_pdf(path)
    elif os.path.isdir(path):
        upload_directory(path)
    else:
        print(f"❌ Error: Path not found: {path}")
        sys.exit(1)


if __name__ == "__main__":
    main()
