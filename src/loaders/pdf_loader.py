"""
PDF loader for PDF documents
"""
import os
from typing import Dict
from pypdf import PdfReader
from .base_loader import BaseLoader


class PDFLoader(BaseLoader):
    """Loader for PDF documents"""
    
    def load(self, source: str) -> Dict[str, any]:
        """
        Load PDF content
        
        Args:
            source: Path to PDF file or PDF file content
            
        Returns:
            Dictionary with content and metadata
        """
        if os.path.isfile(source):
            # Load from file path
            reader = PdfReader(source)
            text_content = ""
            for page in reader.pages:
                text_content += page.extract_text() + "\n"
            
            return {
                "content": text_content,
                "metadata": {
                    "source_type": "pdf",
                    "file_path": source,
                    "num_pages": len(reader.pages),
                    "length": len(text_content),
                }
            }
        else:
            raise ValueError(f"PDF file not found: {source}")
    
    def can_load(self, source: str) -> bool:
        """Check if source is a PDF file"""
        if isinstance(source, str):
            return source.lower().endswith('.pdf') and os.path.isfile(source)
        return False

