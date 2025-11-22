"""
Document processor for chunking and preparing documents
"""
from typing import List, Dict
import tiktoken
from config import CHUNK_SIZE, CHUNK_OVERLAP


class DocumentProcessor:
    """Process documents into chunks for vector storage"""
    
    def __init__(self, chunk_size: int = CHUNK_SIZE, chunk_overlap: int = CHUNK_OVERLAP):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.tokenizer = tiktoken.get_encoding("cl100k_base")
    
    def chunk_text(self, text: str, metadata: Dict = None) -> List[Dict]:
        """
        Split text into chunks with overlap
        
        Args:
            text: Text to chunk
            metadata: Metadata to attach to each chunk
            
        Returns:
            List of chunk dictionaries with content and metadata
        """
        if metadata is None:
            metadata = {}
        
        # Simple character-based chunking (can be improved with token-based)
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + self.chunk_size
            chunk_text = text[start:end]
            
            # Try to break at sentence boundary
            if end < len(text):
                # Look for sentence endings near the chunk end
                for i in range(min(100, len(text) - end)):
                    if text[end + i] in '.!?\n':
                        end = end + i + 1
                        break
            
            chunks.append({
                "content": chunk_text.strip(),
                "metadata": {
                    **metadata,
                    "chunk_index": len(chunks),
                    "start_char": start,
                    "end_char": end,
                }
            })
            
            start = end - self.chunk_overlap
            if start >= len(text):
                break
        
        return chunks
    
    def process_document(self, document: Dict) -> List[Dict]:
        """
        Process a document into chunks
        
        Args:
            document: Document dictionary with 'content' and 'metadata' keys
            
        Returns:
            List of processed chunks
        """
        content = document.get("content", "")
        metadata = document.get("metadata", {})
        
        if not content:
            return []
        
        return self.chunk_text(content, metadata)

