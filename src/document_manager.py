"""
Document manager to coordinate loading, processing, and storage
"""
from typing import List, Dict, Optional
from .loaders import TextLoader, PDFLoader, WebLoader, YouTubeLoader
from .processor import DocumentProcessor
from .vector_store import VectorStore
from .rag_pipeline import RAGPipeline


class DocumentManager:
    """Manages document loading, processing, and retrieval"""
    
    def __init__(self, model_name: Optional[str] = None):
        self.loaders = [
            YouTubeLoader(),
            WebLoader(),
            PDFLoader(),
            TextLoader(),  # Text loader should be last as fallback
        ]
        self.processor = DocumentProcessor()
        self.vector_store = VectorStore()
        self.rag_pipeline = RAGPipeline(model_name)
    
    def load_document(self, source: str) -> Dict:
        """
        Load a document from various sources
        
        Args:
            source: Source identifier (URL, file path, text, etc.)
            
        Returns:
            Loaded document dictionary
        """
        for loader in self.loaders:
            if loader.can_load(source):
                return loader.load(source)
        
        raise ValueError(f"No loader found for source: {source}")
    
    def add_document(self, source: str) -> Dict:
        """
        Load, process, and store a document
        
        Args:
            source: Source identifier
            
        Returns:
            Dictionary with processing results
        """
        # Load document
        document = self.load_document(source)
        
        # Process into chunks
        chunks = self.processor.process_document(document)
        
        # Store in vector database
        self.vector_store.add_documents(chunks)
        
        return {
            "status": "success",
            "source": source,
            "num_chunks": len(chunks),
            "metadata": document.get("metadata", {})
        }
    
    def search(self, query: str, n_results: int = 5) -> List[Dict]:
        """Search for relevant documents"""
        return self.vector_store.search(query, n_results)
    
    def generate_summary(self, source: Optional[str] = None) -> str:
        """
        Generate summary of stored documents or a specific source
        
        Args:
            source: Optional source to summarize. If None, summarizes all stored documents.
            
        Returns:
            Summary text
        """
        if source:
            document = self.load_document(source)
            context = document["content"]
        else:
            # Get all documents
            all_docs = self.vector_store.get_all_documents()
            context = "\n\n".join([doc["content"] for doc in all_docs])
        
        return self.rag_pipeline.generate_summary(context)
    
    def answer_question(self, question: str, n_context: int = 5) -> str:
        """
        Answer a question using RAG
        
        Args:
            question: Question to answer
            n_context: Number of context chunks to retrieve
            
        Returns:
            Answer text
        """
        # Search for relevant context
        context_chunks = self.search(question, n_results=n_context)
        
        if not context_chunks:
            return "No relevant context found. Please add documents first."
        
        # Generate answer
        return self.rag_pipeline.generate_answer(question, context_chunks)
    
    def generate_questions(self, num_questions: int = 5) -> List[str]:
        """
        Generate questions about stored documents
        
        Args:
            num_questions: Number of questions to generate
            
        Returns:
            List of questions
        """
        all_docs = self.vector_store.get_all_documents()
        if not all_docs:
            return ["No documents available. Please add documents first."]
        
        context = "\n\n".join([doc["content"] for doc in all_docs[:10]])  # Limit context
        return self.rag_pipeline.generate_questions(context, num_questions)
    
    def change_model(self, model_key: str):
        """Change the LLM model"""
        self.rag_pipeline.change_model(model_key)
    
    def clear_documents(self):
        """Clear all stored documents"""
        self.vector_store.clear()

