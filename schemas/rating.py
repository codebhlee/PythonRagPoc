from pydantic import BaseModel
from typing import Optional

class RatingBase(BaseModel):
    rating: float
    ts: Optional[int] = None

class RatingCreate(RatingBase):
    user_id: int
    movie_id: int

class RatingResponse(RatingBase):
    user_id: int
    movie_id: int
    
    class Config:
        from_attributes = True