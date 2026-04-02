"""
JSON Loader for Legal Documents
Load and process legal documents from JSON format
"""

import json
from pathlib import Path
from typing import List, Dict, Any
from langchain_core.documents import Document


class JSONLoader:
    """Load legal documents from JSON files"""

    @staticmethod
    def load_json(file_path: str) -> List[Document]:
        """
        Load a single JSON file and convert to LangChain documents
        
        Expected JSON format:
        {
            "title": "Document Title",
            "category": "Category",
            "articles": [
                {
                    "article_number": "1",
                    "title": "Article Title",
                    "content": "Article content...",
                    "subsections": [...]
                }
            ]
        }
        Or an array of legal records:
        [
            {
                "id": "1",
                "title": "Title",
                "content": "Content...",
                "metadata": {...}
            }
        ]
        
        Args:
            file_path: Path to the JSON file
            
        Returns:
            List of LangChain Document objects
        """
        documents = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            file_name = Path(file_path).name
            
            # Handle array of records
            if isinstance(data, list):
                for idx, record in enumerate(data):
                    doc_text = JSONLoader._format_record(record)
                    metadata = {
                        "source": file_name,
                        "record_id": record.get("id", idx),
                        "type": record.get("type", "legal_record"),
                        **record.get("metadata", {})
                    }
                    documents.append(Document(page_content=doc_text, metadata=metadata))
            
            # Handle structured legal document
            elif isinstance(data, dict):
                if "articles" in data:
                    # Legal document with articles
                    doc_title = data.get("title", "Untitled Document")
                    category = data.get("category", "General")
                    
                    for article in data.get("articles", []):
                        doc_text = JSONLoader._format_article(article, doc_title)
                        metadata = {
                            "source": file_name,
                            "document_title": doc_title,
                            "category": category,
                            "article_number": article.get("article_number", ""),
                            "article_title": article.get("title", "")
                        }
                        documents.append(Document(page_content=doc_text, metadata=metadata))
                else:
                    # Single record object
                    doc_text = JSONLoader._format_record(data)
                    metadata = {
                        "source": file_name,
                        "record_id": data.get("id", "1"),
                        "type": data.get("type", "legal_record"),
                        **data.get("metadata", {})
                    }
                    documents.append(Document(page_content=doc_text, metadata=metadata))
            
            print(f"Loaded {len(documents)} records from {file_name}")
            return documents
            
        except json.JSONDecodeError as e:
            print(f"Error parsing JSON file {file_path}: {e}")
            return []
        except Exception as e:
            print(f"Error loading JSON file {file_path}: {e}")
            return []

    @staticmethod
    def _format_article(article: Dict[str, Any], doc_title: str) -> str:
        """Format an article into text"""
        text_parts = [f"Document: {doc_title}"]
        
        if "article_number" in article:
            text_parts.append(f"\nArticle {article['article_number']}")
        
        if "title" in article:
            text_parts.append(f"Title: {article['title']}")
        
        if "content" in article:
            text_parts.append(f"\nContent:\n{article['content']}")
        
        if "subsections" in article and article["subsections"]:
            text_parts.append("\nSubsections:")
            for subsection in article["subsections"]:
                if isinstance(subsection, dict):
                    text_parts.append(f"- {subsection.get('title', '')}: {subsection.get('content', '')}")
                else:
                    text_parts.append(f"- {subsection}")
        
        return "\n".join(text_parts)

    @staticmethod
    def _format_record(record: Dict[str, Any]) -> str:
        """Format a generic legal record into text"""
        text_parts = []
        
        # Title
        if "title" in record:
            text_parts.append(f"Title: {record['title']}")
        
        # ID or Case Number
        if "id" in record:
            text_parts.append(f"ID: {record['id']}")
        if "caseNumber" in record:
            text_parts.append(f"Case Number: {record['caseNumber']}")
        if "case_number" in record:
            text_parts.append(f"Case Number: {record['case_number']}")
        
        # Category/Type
        if "category" in record:
            text_parts.append(f"Category: {record['category']}")
        if "type" in record:
            text_parts.append(f"Type: {record['type']}")
        
        # Parties
        if "parties" in record:
            text_parts.append(f"Parties: {record['parties']}")
        
        # Decision
        if "decision" in record:
            text_parts.append(f"Decision: {record['decision']}")
        if "decision_date" in record:
            text_parts.append(f"Decision Date: {record['decision_date']}")
        
        # Main content
        if "content" in record:
            text_parts.append(f"\nContent:\n{record['content']}")
        
        if "description" in record:
            text_parts.append(f"\nDescription:\n{record['description']}")
        
        # Background section (crucial for case studies)
        if "background" in record and isinstance(record["background"], dict):
            text_parts.append("\n=== BACKGROUND ===")
            bg = record["background"]
            if "facts" in bg:
                text_parts.append(f"Facts: {bg['facts']}")
            if "victim" in bg:
                text_parts.append(f"Victim: {bg['victim']}")
            if "fear_factor" in bg:
                text_parts.append(f"Fear Factors: {bg['fear_factor']}")
            if "period_affected" in bg:
                text_parts.append(f"Period Affected: {bg['period_affected']}")
            if "perpetrators" in bg:
                text_parts.append(f"Perpetrators: {bg['perpetrators']}")
            if "public_awareness" in bg:
                text_parts.append(f"Public Awareness: {bg['public_awareness']}")
        
        # Case details section
        if "case_details" in record and isinstance(record["case_details"], dict):
            text_parts.append("\n=== CASE DETAILS ===")
            details = record["case_details"]
            if "hearing_details" in details:
                text_parts.append(f"Hearing Details: {details['hearing_details']}")
            if "key_arguments" in details and isinstance(details["key_arguments"], dict):
                text_parts.append("\nKey Arguments:")
                if "petitioner" in details["key_arguments"]:
                    text_parts.append(f"  Petitioner: {details['key_arguments']['petitioner']}")
                if "respondent" in details["key_arguments"]:
                    text_parts.append(f"  Respondent: {details['key_arguments']['respondent']}")
            if "court_reasoning" in details:
                text_parts.append(f"Court Reasoning: {details['court_reasoning']}")
        
        # Verdict details
        if "verdict_details" in record and isinstance(record["verdict_details"], dict):
            text_parts.append("\n=== VERDICT ===")
            verdict = record["verdict_details"]
            for key, value in verdict.items():
                text_parts.append(f"{key.replace('_', ' ').title()}: {value}")
        
        # Impact and outcome
        if "impact" in record:
            text_parts.append(f"\nImpact: {record['impact']}")
        if "social_impact" in record:
            text_parts.append(f"Social Impact: {record['social_impact']}")
        if "victim_outcome" in record:
            text_parts.append(f"Victim Outcome: {record['victim_outcome']}")
        
        # Additional fields
        if "section" in record:
            text_parts.append(f"\nSection: {record['section']}")
        
        if "penalty" in record:
            text_parts.append(f"Penalty: {record['penalty']}")
        
        if "references" in record and record["references"]:
            text_parts.append(f"\nReferences: {', '.join(record['references'])}")
        
        return "\n".join(text_parts)

    @staticmethod
    def load_multiple_json(directory: str) -> List[Document]:
        """
        Load all JSON files from a directory
        
        Args:
            directory: Path to directory containing JSON files
            
        Returns:
            List of all documents from all JSON files
        """
        all_documents = []
        json_dir = Path(directory)
        
        if not json_dir.exists():
            print(f"Directory {directory} does not exist!")
            return []
        
        json_files = list(json_dir.glob("*.json"))
        
        if not json_files:
            print(f"No JSON files found in {directory}")
            return []
        
        print(f"Found {len(json_files)} JSON file(s)")
        
        for json_file in json_files:
            documents = JSONLoader.load_json(str(json_file))
            all_documents.extend(documents)
        
        print(f"Total documents loaded: {len(all_documents)}")
        return all_documents
