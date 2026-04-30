from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List
from pydantic import computed_field
import os

class Settings(BaseSettings):
    # PostgreSQL 데이터베이스 설정 (개별 필드)
    db_username: str = "devuser"
    db_password: str = "devpassword"
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = "movie_db"
    
    # Qdrant 벡터 데이터베이스 설정
    qdrant_host: str = "localhost"
    qdrant_port: int = 6333
    qdrant_collection: str = "movies"
    
    # 임베딩 모델 설정
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    embedding_dimension: int = 384
    
    # 애플리케이션 설정
    app_name: str = "Movie Database API"
    app_version: str = "1.0.0"
    debug: bool = True
    
    # 서버 설정
    host: str = "0.0.0.0"
    port: int = 8000
    
    # CORS 설정
    cors_origins: List[str] = ["http://localhost:3000", "http://localhost:8000"]
    
    # 모델 설정
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )
    
    @computed_field
    @property
    def database_url(self) -> str:
        """PostgreSQL 데이터베이스 연결 URL을 동적으로 생성"""
        return f"postgresql://{self.db_username}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"
    
    @computed_field
    @property
    def qdrant_url(self) -> str:
        """Qdrant 벡터 데이터베이스 연결 URL"""
        return f"http://{self.qdrant_host}:{self.qdrant_port}"

# 설정 인스턴스 생성
settings = Settings()