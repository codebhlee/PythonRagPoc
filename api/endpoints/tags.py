from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from dependencies import get_db
from schemas import TagCreate, TagResponse
from services import TagService

router = APIRouter(prefix="/tags", tags=["tags"])

@router.post("/", response_model=TagResponse)
def create_tag(tag: TagCreate, db: Session = Depends(get_db)):
    return TagService.create_tag(db, tag)

@router.get("/{user_id}/{movie_id}/{tag}", response_model=TagResponse)
def read_tag(user_id: int, movie_id: int, tag: str, db: Session = Depends(get_db)):
    db_tag = TagService.get_tag(db, user_id, movie_id, tag)
    if not db_tag:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Tag not found")
    return db_tag