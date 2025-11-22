"""
YouTube loader for YouTube videos
"""
import re
from typing import Dict
from youtube_transcript_api import YouTubeTranscriptApi
from .base_loader import BaseLoader


class YouTubeLoader(BaseLoader):
    """Loader for YouTube videos"""
    
    def _extract_video_id(self, url_or_id: str) -> str:
        """Extract video ID from YouTube URL or return ID if already extracted"""
        # Pattern to match YouTube URLs
        patterns = [
            r'(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([^&\n?#]+)',
            r'^([a-zA-Z0-9_-]{11})$'  # Direct video ID
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url_or_id)
            if match:
                return match.group(1) if match.groups() else match.group(0)
        
        return url_or_id
    
    def load(self, source: str) -> Dict[str, any]:
        """
        Load YouTube video transcript
        
        Args:
            source: YouTube URL or video ID
            
        Returns:
            Dictionary with content and metadata
        """
        try:
            video_id = self._extract_video_id(source)
            
            # Try to get transcript
            transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
            
            # Combine all transcript entries
            text_content = " ".join([entry['text'] for entry in transcript_list])
            
            return {
                "content": text_content,
                "metadata": {
                    "source_type": "youtube",
                    "video_id": video_id,
                    "url": f"https://www.youtube.com/watch?v={video_id}",
                    "num_segments": len(transcript_list),
                    "length": len(text_content),
                }
            }
        except Exception as e:
            raise ValueError(f"Error loading YouTube video {source}: {str(e)}")
    
    def can_load(self, source: str) -> bool:
        """Check if source is a YouTube URL or video ID"""
        if isinstance(source, str):
            youtube_pattern = r'(youtube\.com|youtu\.be)'
            video_id_pattern = r'^[a-zA-Z0-9_-]{11}$'
            return bool(re.search(youtube_pattern, source) or re.match(video_id_pattern, source))
        return False

