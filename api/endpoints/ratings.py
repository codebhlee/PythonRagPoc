from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from dependencies import get_db
from schemas import RatingCreate, RatingResponse
from services import RatingService

router = APIRouter(prefix="/ratings", tags=["ratings"])

@router.post("/", response_model=RatingResponse)
def create_rating(rating: RatingCreate, db: Session = Depends(get_db)):
    return RatingService.create_rating(db, rating)

@router.get("/{user_id}/{movie_id}", response_model=RatingResponse)
def read_rating(user_id: int, movie_id: int, db: Session = Depends(get_db)):
    rating = RatingService.get_rating(db, user_id, movie_id)
    if not rating:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Rating not found")
    return rating