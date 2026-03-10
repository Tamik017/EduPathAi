from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class TagBase(BaseModel):
    name: str
    category: Optional[str] = None

class Tag(TagBase):
    id: int
    
    class Config:
        from_attributes = True

class MaterialBase(BaseModel):
    title: str
    description: Optional[str] = None
    content_type: str
    difficulty_level: str
    duration_minutes: Optional[int] = None
    author: Optional[str] = None
    url: Optional[str] = None

class MaterialCreate(MaterialBase):
    tags: List[int] = []

class Material(MaterialBase):
    id: int
    created_at: datetime
    tags: List[Tag] = []
    
    class Config:
        from_attributes = True

class MaterialWithScore(Material):
    relevance_score: int = 0