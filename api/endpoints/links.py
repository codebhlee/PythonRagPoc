from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from dependencies import get_db
from schemas import LinkCreate, LinkResponse
from services import LinkService

router = APIRouter(prefix="/links", tags=["links"])

@router.post("/", response_model=LinkResponse)
def create_link(link: LinkCreate, db: Session = Depends(get_db)):
    return LinkService.create_link(db, link)

@router.get("/{movie_id}", response_model=LinkResponse)
def read_link(movie_id: int, db: Session = Depends(get_db)):
    link = LinkService.get_link_by_movie_id(db, movie_id)
    if not link:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Link not found")
    return link