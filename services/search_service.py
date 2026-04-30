from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session
from models import Movie
from vector_db import VectorDBManager

class SearchService:
    """검색 관련 비즈니스 로직 서비스"""
    
    def __init__(self, vector_db: VectorDBManager):
        self.vector_db = vector_db
    
    def search_similar_movies_by_text(self, db: Session, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """텍스트 쿼리와 유사한 영화 검색"""
        try:
            # 벡터 DB에서 유사한 영화 검색
            vector_results = self.vector_db.search_similar_movies(query, limit)
            
            # PostgreSQL에서 상세 정보 조회
            results = []
            for result in vector_results:
                movie_id = result["movie_id"]
                movie = db.query(Movie).filter(Movie.movie_id == movie_id).first()
                if movie:
                    results.append({
                        "movie_id": movie.movie_id,
                        "title": movie.title,
                        "genres": movie.genres,
                        "similarity_score": result["score"]
                    })
            
            return results
            
        except Exception as e:
            print(f"Error in vector search: {e}")
            return []
    
    def search_similar_movies_by_movie_id(self, db: Session, movie_id: int, limit: int = 10) -> List[Dict[str, Any]]:
        """특정 영화와 유사한 영화 검색"""
        try:
            # 먼저 영화가 존재하는지 확인
            movie = db.query(Movie).filter(Movie.movie_id == movie_id).first()
            if not movie:
                return []
            
            # 벡터 DB에서 유사한 영화 검색
            vector_results = self.vector_db.search_similar_movies_by_id(movie_id, limit)
            
            # PostgreSQL에서 상세 정보 조회
            results = []
            for result in vector_results:
                similar_movie_id = result["movie_id"]
                similar_movie = db.query(Movie).filter(Movie.movie_id == similar_movie_id).first()
                if similar_movie:
                    results.append({
                        "movie_id": similar_movie.movie_id,
                        "title": similar_movie.title,
                        "genres": similar_movie.genres,
                        "similarity_score": result["score"]
                    })
            
            return results
            
        except Exception as e:
            print(f"Error in vector search by ID: {e}")
            return []
    
    def get_vector_db_info(self) -> Dict[str, Any]:
        """벡터 데이터베이스 정보 조회"""
        try:
            return self.vector_db.get_collection_info()
        except Exception as e:
            print(f"Error getting vector DB info: {e}")
            return {"error": str(e)}
    
    def search_movies_by_keyword(self, db: Session, keyword: str, limit: int = 10) -> List[Dict[str, Any]]:
        """키워드로 영화 검색 (전통적인 검색 + 벡터 검색 결합)"""
        try:
            # 전통적인 검색 (제목/장르에서 키워드 검색)
            traditional_results = db.query(Movie).filter(
                (Movie.title.ilike(f"%{keyword}%")) | 
                (Movie.genres.ilike(f"%{keyword}%"))
            ).limit(limit).all()
            
            # 벡터 검색
            vector_results = self.search_similar_movies_by_text(db, keyword, limit)
            
            # 결과 통합 및 중복 제거
            all_results = []
            seen_ids = set()
            
            # 전통적 검색 결과 추가
            for movie in traditional_results:
                if movie.movie_id not in seen_ids:
                    all_results.append({
                        "movie_id": movie.movie_id,
                        "title": movie.title,
                        "genres": movie.genres,
                        "search_type": "keyword_match",
                        "score": 1.0  # 키워드 매칭 점수
                    })
                    seen_ids.add(movie.movie_id)
            
            # 벡터 검색 결과 추가
            for result in vector_results:
                if result["movie_id"] not in seen_ids:
                    result["search_type"] = "semantic_similarity"
                    all_results.append(result)
                    seen_ids.add(result["movie_id"])
            
            return all_results[:limit]
            
        except Exception as e:
            print(f"Error in hybrid search: {e}")
            return []