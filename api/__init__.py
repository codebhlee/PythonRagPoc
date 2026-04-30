from .endpoints.movies import router as movies_router
from .endpoints.links import router as links_router
from .endpoints.ratings import router as ratings_router
from .endpoints.tags import router as tags_router

__all__ = ["movies_router", "links_router", "ratings_router", "tags_router"]