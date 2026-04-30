from typing import Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException
from models import Movie, Link
from schemas import LinkCreate

class LinkService:
    """링크 관련 비즈니스 로직 서비스"""
    
    @staticmethod
    def create_link(db: Session, link_data: LinkCreate) -> Link:
        """새 링크 생성"""
        # 영화가 존재하는지 확인
        movie = db.query(Movie).filter(Movie.movie_id == link_data.movie_id).first()
        if not movie:
            raise HTTPException(status_code=404, detail="Movie not found")
        
        db_link = Link(**link_data.dict())
        db.add(db_link)
        db.commit()
        db.refresh(db_link)
        return db_link
    
    @staticmethod
    def get_link_by_movie_id(db: Session, movie_id: int) -> Optional[Link]:
        """영화 ID로 링크 조회"""
        return db.query(Link).filter(Link.movie_id == movie_id).first()
    
    @staticmethod
    def update_link(db: Session, movie_id: int, link_update: LinkCreate) -> Link:
        """링크 정보 업데이트"""
        db_link = LinkService.get_link_by_movie_id(db, movie_id)
        if not db_link:
            raise HTTPException(status_code=404, detail="Link not found")
        
        for key, value in link_update.dict().items():
            setattr(db_link, key, value)
        
        db.commit()
        db.refresh(db_link)
        return db_link