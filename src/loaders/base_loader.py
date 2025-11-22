"""
Base loader class for document loaders
"""
from abc import ABC, abstractmethod
from typing import List, Dict


class BaseLoader(ABC):
    """Base class for all document loaders"""
    
    @abstractmethod
    def load(self, source: str) -> Dict[str, any]:
        """
        Load content from source
        
        Args:
            source: Source identifier (URL, file path, text, etc.)
            
        Returns:
            Dictionary with 'content' and 'metadata' keys
        """
        pass
    
    @abstractmethod
    def can_load(self, source: str) -> bool:
        """
        Check if this loader can handle the given source
        
        Args:
            source: Source identifier
            
        Returns:
            True if this loader can handle the source
        """
        pass

