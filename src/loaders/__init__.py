"""
Document loaders for various input types
"""
from .text_loader import TextLoader
from .pdf_loader import PDFLoader
from .web_loader import WebLoader
from .youtube_loader import YouTubeLoader

__all__ = ["TextLoader", "PDFLoader", "WebLoader", "YouTubeLoader"]

