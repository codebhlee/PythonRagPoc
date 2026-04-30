from pydantic import BaseModel
from typing import List, Optional

class MovieBase(BaseModel):
    title: str
    genres: Optional[str] = None
    embedding: Optional[List[float]] = None

class MovieCreate(MovieBase):
    pass

class MovieResponse(MovieBase):
    movie_id: int
    
    class Config:
        from_attributes = True