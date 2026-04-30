from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from dependencies import get_db, get_movie_service
from schemas import MovieCreate, MovieResponse
from services.movie_service import MovieService

router = APIRouter(prefix="/movies", tags=["movies"])

@router.post("/", response_model=MovieResponse)
def create_movie(
    movie: MovieCreate, 
    db: Session = Depends(get_db),
    movie_service: MovieService = Depends(get_movie_service)
):
    return movie_service.create_movie(db, movie)

@router.get("/", response_model=List[MovieResponse])
def read_movies(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db),
    movie_service: MovieService = Depends(get_movie_service)
):
    return movie_service.get_movies(db, skip, limit)

@router.get("/{movie_id}", response_model=MovieResponse)
def read_movie(
    movie_id: int, 
    db: Session = Depends(get_db),
    movie_service: MovieService = Depends(get_movie_service)
):
    movie = movie_service.get_movie_by_id(db, movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie

@router.put("/{movie_id}", response_model=MovieResponse)
def update_movie(
    movie_id: int, 
    movie_update: MovieCreate, 
    db: Session = Depends(get_db),
    movie_service: MovieService = Depends(get_movie_service)
):
    return movie_service.update_movie(db, movie_id, movie_update)

@router.delete("/{movie_id}")
def delete_movie(
    movie_id: int, 
    db: Session = Depends(get_db),
    movie_service: MovieService = Depends(get_movie_service)
):
    movie_service.delete_movie(db, movie_id)
    return {"message": "Movie deleted successfully"}