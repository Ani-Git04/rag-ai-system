"""
Web loader for web pages and articles
"""
import requests
from bs4 import BeautifulSoup
from typing import Dict
from .base_loader import BaseLoader


class WebLoader(BaseLoader):
    """Loader for web pages and articles"""
    
    def load(self, source: str) -> Dict[str, any]:
        """
        Load web page content
        
        Args:
            source: URL of the web page
            
        Returns:
            Dictionary with content and metadata
        """
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(source, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            # Extract text
            text_content = soup.get_text()
            
            # Clean up whitespace
            lines = (line.strip() for line in text_content.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text_content = ' '.join(chunk for chunk in chunks if chunk)
            
            # Extract title
            title = soup.find('title')
            title_text = title.get_text() if title else "Untitled"
            
            return {
                "content": text_content,
                "metadata": {
                    "source_type": "web",
                    "url": source,
                    "title": title_text,
                    "length": len(text_content),
                }
            }
        except Exception as e:
            raise ValueError(f"Error loading web page {source}: {str(e)}")
    
    def can_load(self, source: str) -> bool:
        """Check if source is a valid URL"""
        if isinstance(source, str):
            return source.startswith(('http://', 'https://'))
        return False

