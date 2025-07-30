from pydantic import BaseModel
from typing import List, Optional

class ExtractRequest(BaseModel):
    video_path: str = None
    audio_path: str = None

class StoreRequest(BaseModel):
    transcript: str = None
    audio_file: str = None
    json_data: dict = None

class RetrieveRequest(BaseModel):
    meeting_titles: Optional[List[str]] = None
