from qdrant_client import QdrantClient
from qdrant_client.http import models
from sentence_transformers import SentenceTransformer
from typing import List, Dict, Any, Optional
import numpy as np
from config import settings
from exceptions import DatabaseException

class VectorDBManager:
    """Qdrant 벡터 데이터베이스 관리 클래스"""
    
    def __init__(self):
        self.client = QdrantClient(url=settings.qdrant_url)
        self.embedding_model = SentenceTransformer(settings.embedding_model)
        self.collection_name = settings.qdrant_collection
        self.dimension = settings.embedding_dimension
        
    def initialize_collection(self) -> None:
        """컬렉션 초기화 (존재하지 않으면 생성)"""
        try:
            # 컬렉션이 존재하는지 확인
            collections = self.client.get_collections().collections
            collection_names = [col.name for col in collections]
            
            if self.collection_name not in collection_names:
                # 컬렉션 생성
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=models.VectorParams(
                        size=self.dimension,
                        distance=models.Distance.COSINE
                    )
                )
                print(f"Collection '{self.collection_name}' created successfully")
            else:
                print(f"Collection '{self.collection_name}' already exists")
                
        except Exception as e:
            raise DatabaseException("collection initialization", str(e))
    
    def generate_embedding(self, text: str) -> List[float]:
        """텍스트를 벡터 임베딩으로 변환"""
        try:
            # 텍스트 임베딩 생성
            embedding = self.embedding_model.encode(text)
            return embedding.tolist()
        except Exception as e:
            raise DatabaseException("embedding generation", str(e))
    
    def generate_movie_embedding(self, title: str, genres: Optional[str] = None) -> List[float]:
        """영화 제목과 장르를 결합하여 임베딩 생성"""
        # 텍스트 조합
        if genres:
            text = f"{title} {genres}"
        else:
            text = title
        
        return self.generate_embedding(text)
    
    def upsert_movie_vector(self, movie_id: int, title: str, genres: Optional[str] = None) -> None:
        """영화 벡터를 Qdrant에 저장 또는 업데이트"""
        try:
            # 임베딩 생성
            vector = self.generate_movie_embedding(title, genres)
            
            # 페이로드 준비
            payload = {
                "movie_id": movie_id,
                "title": title,
                "genres": genres or "",
                "text": f"{title} {genres}" if genres else title
            }
            
            # 포인트 업서트
            self.client.upsert(
                collection_name=self.collection_name,
                points=[
                    models.PointStruct(
                        id=movie_id,
                        vector=vector,
                        payload=payload
                    )
                ]
            )
            
        except Exception as e:
            raise DatabaseException("vector upsert", str(e))
    
    def search_similar_movies(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """텍스트 쿼리와 유사한 영화 검색"""
        try:
            # 쿼리 임베딩 생성
            query_vector = self.generate_embedding(query)
            
            # 유사성 검색
            search_result = self.client.search(
                collection_name=self.collection_name,
                query_vector=query_vector,
                limit=limit
            )
            
            # 결과 포맷팅
            results = []
            for hit in search_result:
                results.append({
                    "movie_id": hit.payload.get("movie_id"),
                    "title": hit.payload.get("title"),
                    "genres": hit.payload.get("genres"),
                    "score": hit.score
                })
            
            return results
            
        except Exception as e:
            raise DatabaseException("vector search", str(e))
    
    def search_similar_movies_by_id(self, movie_id: int, limit: int = 10) -> List[Dict[str, Any]]:
        """특정 영화와 유사한 영화 검색"""
        try:
            # 영화 벡터 검색
            movie_point = self.client.retrieve(
                collection_name=self.collection_name,
                ids=[movie_id]
            )
            
            if not movie_point:
                return []
            
            # 벡터 추출
            movie_vector = movie_point[0].vector
            
            # 유사성 검색
            search_result = self.client.search(
                collection_name=self.collection_name,
                query_vector=movie_vector,
                limit=limit + 1  # 자기 자신 포함
            )
            
            # 결과 포맷팅 (자기 자신 제외)
            results = []
            for hit in search_result:
                if hit.payload.get("movie_id") != movie_id:
                    results.append({
                        "movie_id": hit.payload.get("movie_id"),
                        "title": hit.payload.get("title"),
                        "genres": hit.payload.get("genres"),
                        "score": hit.score
                    })
            
            return results[:limit]
            
        except Exception as e:
            raise DatabaseException("vector search by ID", str(e))
    
    def delete_movie_vector(self, movie_id: int) -> None:
        """영화 벡터 삭제"""
        try:
            self.client.delete(
                collection_name=self.collection_name,
                points_selector=models.PointIdsList(
                    points=[movie_id]
                )
            )
        except Exception as e:
            raise DatabaseException("vector deletion", str(e))
    
    def get_collection_info(self) -> Dict[str, Any]:
        """컬렉션 정보 조회"""
        try:
            collection_info = self.client.get_collection(self.collection_name)
            return {
                "name": collection_info.name,
                "vectors_count": collection_info.vectors_count,
                "status": collection_info.status,
                "dimension": self.dimension
            }
        except Exception as e:
            raise DatabaseException("collection info retrieval", str(e))

# 벡터 DB 매니저 인스턴스 (싱글톤)
_vector_db_instance = None

def get_vector_db() -> VectorDBManager:
    """벡터 DB 매니저 인스턴스 생성 (의존성 주입용)"""
    global _vector_db_instance
    if _vector_db_instance is None:
        _vector_db_instance = VectorDBManager()
    return _vector_db_instance