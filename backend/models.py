from pydantic import BaseModel
from typing import List, Optional

# Data models for the notes app
# These define the structure of requests and responses

class NoteCreate(BaseModel):
    """Model for creating a new note"""
    title: str
    content: str

class NoteResponse(BaseModel):
    """Model for note response"""
    id: int
    title: str
    content: str

class NoteUpdate(BaseModel):
    """Model for updating a note"""
    title: Optional[str] = None
    content: Optional[str] = None

class SearchRequest(BaseModel):
    """Model for search requests"""
    query: str
    top_k: int = 5

class SearchResponse(BaseModel):
    """Model for search responses"""
    notes: List[NoteResponse]
    scores: List[float]