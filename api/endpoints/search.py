from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from dependencies import get_db, get_search_service
from services.search_service import SearchService

router = APIRouter(prefix="/search", tags=["search"])

@router.get("/similar/by-text")
def search_similar_movies_by_text(
    query: str,
    limit: int = 10,
    db: Session = Depends(get_db),
    search_service: SearchService = Depends(get_search_service)
) -> List[Dict[str, Any]]:
    """
    텍스트 쿼리와 유사한 영화 검색 (벡터 검색)
    
    - **query**: 검색할 텍스트 (영화 제목, 장르, 키워드 등)
    - **limit**: 반환할 결과 수 (기본값: 10)
    """
    return search_service.search_similar_movies_by_text(db, query, limit)

@router.get("/similar/by-movie/{movie_id}")
def search_similar_movies_by_movie_id(
    movie_id: int,
    limit: int = 10,
    db: Session = Depends(get_db),
    search_service: SearchService = Depends(get_search_service)
) -> List[Dict[str, Any]]:
    """
    특정 영화와 유사한 영화 검색 (벡터 검색)
    
    - **movie_id**: 기준이 될 영화 ID
    - **limit**: 반환할 결과 수 (기본값: 10)
    """
    return search_service.search_similar_movies_by_movie_id(db, movie_id, limit)

@router.get("/hybrid")
def hybrid_search(
    keyword: str,
    limit: int = 10,
    db: Session = Depends(get_db),
    search_service: SearchService = Depends(get_search_service)
) -> List[Dict[str, Any]]:
    """
    하이브리드 검색 (키워드 매칭 + 벡터 검색)
    
    - **keyword**: 검색할 키워드
    - **limit**: 반환할 결과 수 (기본값: 10)
    """
    return search_service.search_movies_by_keyword(db, keyword, limit)

@router.get("/vector-db-info")
def get_vector_db_info(
    search_service: SearchService = Depends(get_search_service)
) -> Dict[str, Any]:
    """
    벡터 데이터베이스 정보 조회
    
    - 컬렉션 이름
    - 벡터 수
    - 상태
    - 차원 수
    """
    return search_service.get_vector_db_info()