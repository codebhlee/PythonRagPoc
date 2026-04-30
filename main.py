from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import init_db
from vector_db import get_vector_db
from config import settings
from api.api import api_router

# FastAPI 앱 생성
app = FastAPI(
    title=settings.app_name,
    description="영화 데이터베이스 CRUD API with Vector Search",
    version=settings.app_version,
    debug=settings.debug
)

# CORS 미들웨어 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 데이터베이스 초기화
@app.on_event("startup")
def startup():
    # PostgreSQL 데이터베이스 테이블 생성
    init_db()
    
    # Qdrant 벡터 데이터베이스 컬렉션 초기화
    try:
        vector_db = get_vector_db()
        vector_db.initialize_collection()
        print("Vector database initialized successfully")
    except Exception as e:
        print(f"Warning: Failed to initialize vector database: {e}")

# API 라우터 포함
app.include_router(api_router, prefix="/api/v1")

# 루트 엔드포인트
@app.get("/")
def read_root():
    return {
        "message": "Movie Database API with Vector Search",
        "version": settings.app_version,
        "docs": "/docs",
        "api": "/api/v1",
        "features": {
            "crud": "Movies, Links, Ratings, Tags",
            "vector_search": "Semantic search using Qdrant",
            "embeddings": f"Using {settings.embedding_model}"
        }
    }