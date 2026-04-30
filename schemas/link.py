from pydantic import BaseModel
from typing import Optional

class LinkBase(BaseModel):
    imdb_id: Optional[str] = None
    tmdb_id: Optional[int] = None

class LinkCreate(LinkBase):
    movie_id: int

class LinkResponse(LinkBase):
    movie_id: int
    
    class Config:
        from_attributes = True