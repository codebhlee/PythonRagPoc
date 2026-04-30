from typing import Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException
from models import Movie, Rating
from schemas import RatingCreate

class RatingService:
    """평점 관련 비즈니스 로직 서비스"""
    
    @staticmethod
    def create_rating(db: Session, rating_data: RatingCreate) -> Rating:
        """새 평점 생성"""
        # 영화가 존재하는지 확인
        movie = db.query(Movie).filter(Movie.movie_id == rating_data.movie_id).first()
        if not movie:
            raise HTTPException(status_code=404, detail="Movie not found")
        
        db_rating = Rating(**rating_data.dict())
        db.add(db_rating)
        db.commit()
        db.refresh(db_rating)
        return db_rating
    
    @staticmethod
    def get_rating(db: Session, user_id: int, movie_id: int) -> Optional[Rating]:
        """사용자 ID와 영화 ID로 평점 조회"""
        return db.query(Rating).filter(
            Rating.user_id == user_id,
            Rating.movie_id == movie_id
        ).first()
    
    @staticmethod
    def get_ratings_by_movie(db: Session, movie_id: int, skip: int = 0, limit: int = 100):
        """영화 ID로 모든 평점 조회"""
        return db.query(Rating).filter(
            Rating.movie_id == movie_id
        ).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_ratings_by_user(db: Session, user_id: int, skip: int = 0, limit: int = 100):
        """사용자 ID로 모든 평점 조회"""
        return db.query(Rating).filter(
            Rating.user_id == user_id
        ).offset(skip).limit(limit).all()
    
    @staticmethod
    def update_rating(db: Session, user_id: int, movie_id: int, rating_update: RatingCreate) -> Rating:
        """평점 정보 업데이트"""
        db_rating = RatingService.get_rating(db, user_id, movie_id)
        if not db_rating:
            raise HTTPException(status_code=404, detail="Rating not found")
        
        for key, value in rating_update.dict().items():
            setattr(db_rating, key, value)
        
        db.commit()
        db.refresh(db_rating)
        return db_rating
    
    @staticmethod
    def delete_rating(db: Session, user_id: int, movie_id: int) -> bool:
        """평점 삭제"""
        db_rating = RatingService.get_rating(db, user_id, movie_id)
        if not db_rating:
            raise HTTPException(status_code=404, detail="Rating not found")
        
        db.delete(db_rating)
        db.commit()
        return True