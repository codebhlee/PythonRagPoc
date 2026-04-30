from typing import Generator
from fastapi import Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from vector_db import get_vector_db, VectorDBManager
from services.movie_service import MovieService
from services.search_service import SearchService

def get_db() -> Generator[Session, None, None]:
    """
    데이터베이스 세션 의존성 함수
    각 요청마다 새로운 세션을 생성하고 요청 종료 후 자동으로 닫음
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_vector_db_manager() -> VectorDBManager:
    """
    벡터 DB 매니저 의존성 함수
    싱글톤 인스턴스 반환
    """
    return get_vector_db()

def get_movie_service(vector_db: VectorDBManager = Depends(get_vector_db_manager)) -> MovieService:
    """
    MovieService 의존성 함수
    """
    return MovieService(vector_db)

def get_search_service(vector_db: VectorDBManager = Depends(get_vector_db_manager)) -> SearchService:
    """
    SearchService 의존성 함수
    """
    return SearchService(vector_db)