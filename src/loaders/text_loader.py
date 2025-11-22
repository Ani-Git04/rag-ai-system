"""
Text loader for plain text input
"""
from typing import Dict
from .base_loader import BaseLoader


class TextLoader(BaseLoader):
    """Loader for plain text content"""
    
    def load(self, source: str) -> Dict[str, any]:
        """
        Load text content
        
        Args:
            source: Plain text content
            
        Returns:
            Dictionary with content and metadata
        """
        return {
            "content": source,
            "metadata": {
                "source_type": "text",
                "length": len(source),
            }
        }
    
    def can_load(self, source: str) -> bool:
        """Text loader can handle any string input"""
        return isinstance(source, str) and len(source.strip()) > 0

