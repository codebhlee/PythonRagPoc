from pydantic import BaseModel
from typing import Optional

class TagBase(BaseModel):
    tag: str
    ts: Optional[int] = None

class TagCreate(TagBase):
    user_id: int
    movie_id: int

class TagResponse(TagBase):
    user_id: int
    movie_id: int
    
    class Config:
        from_attributes = True