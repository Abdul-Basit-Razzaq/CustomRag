from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.documents import Document
from typing import List
from src.config import MODEL_NAME


class RAGChain:
    """RAG Chain for question answering"""

    def __init__(self):
        self.llm = ChatOpenAI(model_name=MODEL_NAME, temperature=0.7)
        
        self.prompt_template = PromptTemplate(
            input_variables=["context", "question"],
            template="""You are a knowledgeable legal assistant with expertise in Pakistani law and case studies. Answer the question based on the provided context with detailed, comprehensive information.

Instructions:
- Provide specific details from the context (names, dates, facts, outcomes)
- Include relevant background information, case details, and impacts
- If the context mentions fear factors, harassment details, or victim experiences, include those explicitly
- Be thorough and informative
- If the answer is not in the context, clearly state what information is missing

Context:
{context}

Question: {question}

Detailed Answer:"""
        )
        
        self.chain = self.prompt_template | self.llm

    def answer_question(self, question: str, documents: List[Document]) -> str:
        """Answer a question based on retrieved documents"""
        # Combine document content as context
        context = "\n\n".join([doc.page_content for doc in documents])
        
        if not context.strip():
            return "No relevant information found in the documents."
        
        response = self.chain.invoke({"context": context, "question": question})
        return response.content
