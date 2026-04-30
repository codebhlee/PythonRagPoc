from .movies import router as movies_router
from .links import router as links_router
from .rating import router as ratings_router
from .tags import router as tags_router
from .search import router as search_router

__all__ = ["movies_router", "links_router", "ratings_router", "tags_router", "search_router"]