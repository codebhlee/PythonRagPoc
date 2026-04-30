from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from models import Movie
from schemas import MovieCreate
from exceptions import NotFoundException
from utils.validators import validate_embedding, validate_genres, sanitize_string
from vector_db import VectorDBManager

class MovieService:
    """영화 관련 비즈니스 로직 서비스"""
    
    def __init__(self, vector_db: VectorDBManager):
        self.vector_db = vector_db
    
    def create_movie(self, db: Session, movie_data: MovieCreate) -> Movie:
        """새 영화 생성"""
        # 데이터 유효성 검사
        validate_embedding(movie_data.embedding)
        validate_genres(movie_data.genres)
        
        # 데이터 정리
        movie_dict = movie_data.dict()
        movie_dict["title"] = sanitize_string(movie_dict["title"])
        if movie_dict.get("genres"):
            movie_dict["genres"] = sanitize_string(movie_dict["genres"])
        
        db_movie = Movie(**movie_dict)
        db.add(db_movie)
        db.commit()
        db.refresh(db_movie)
        
        # 벡터 데이터베이스에 저장
        try:
            self.vector_db.upsert_movie_vector(
                movie_id=db_movie.movie_id,
                title=db_movie.title,
                genres=db_movie.genres
            )
        except Exception as e:
            # 벡터 DB 저장 실패는 로깅만 하고 계속 진행
            print(f"Warning: Failed to save movie vector: {e}")
        
        return db_movie
    
    def get_movies(self, db: Session, skip: int = 0, limit: int = 100) -> List[Movie]:
        """모든 영화 조회"""
        return db.query(Movie).offset(skip).limit(limit).all()
    
    def get_movie_by_id(self, db: Session, movie_id: int) -> Optional[Movie]:
        """ID로 영화 조회"""
        return db.query(Movie).filter(Movie.movie_id == movie_id).first()
    
    def update_movie(self, db: Session, movie_id: int, movie_update: MovieCreate) -> Movie:
        """영화 정보 업데이트"""
        # 데이터 유효성 검사
        validate_embedding(movie_update.embedding)
        validate_genres(movie_update.genres)
        
        db_movie = self.get_movie_by_id(db, movie_id)
        if not db_movie:
            raise NotFoundException("Movie", movie_id)
        
        # 데이터 정리
        update_dict = movie_update.dict()
        update_dict["title"] = sanitize_string(update_dict["title"])
        if update_dict.get("genres"):
            update_dict["genres"] = sanitize_string(update_dict["genres"])
        
        for key, value in update_dict.items():
            setattr(db_movie, key, value)
        
        db.commit()
        db.refresh(db_movie)
        
        # 벡터 데이터베이스 업데이트
        try:
            self.vector_db.upsert_movie_vector(
                movie_id=db_movie.movie_id,
                title=db_movie.title,
                genres=db_movie.genres
            )
        except Exception as e:
            # 벡터 DB 업데이트 실패는 로깅만 하고 계속 진행
            print(f"Warning: Failed to update movie vector: {e}")
        
        return db_movie
    
    def delete_movie(self, db: Session, movie_id: int) -> bool:
        """영화 삭제"""
        db_movie = self.get_movie_by_id(db, movie_id)
        if not db_movie:
            raise NotFoundException("Movie", movie_id)
        
        db.delete(db_movie)
        db.commit()
        
        # 벡터 데이터베이스에서 삭제
        try:
            self.vector_db.delete_movie_vector(movie_id)
        except Exception as e:
            # 벡터 DB 삭제 실패는 로깅만 하고 계속 진행
            print(f"Warning: Failed to delete movie vector: {e}")
        
        return True
    
    def search_movies_by_title(self, db: Session, title: str) -> List[Movie]:
        """제목으로 영화 검색"""
        return db.query(Movie).filter(Movie.title.ilike(f"%{title}%")).all()