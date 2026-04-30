from fastapi import APIRouter
from .endpoints import movies_router, links_router, ratings_router, tags_router, search_router

# 메인 API 라우터 생성
api_router = APIRouter()

# 모든 라우터를 메인 라우터에 포함
api_router.include_router(movies_router)
api_router.include_router(links_router)
api_router.include_router(ratings_router)
api_router.include_router(tags_router)
api_router.include_router(search_router)