from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException
from models import Movie, Tag
from schemas import TagCreate

class TagService:
    """태그 관련 비즈니스 로직 서비스"""
    
    @staticmethod
    def create_tag(db: Session, tag_data: TagCreate) -> Tag:
        """새 태그 생성"""
        # 영화가 존재하는지 확인
        movie = db.query(Movie).filter(Movie.movie_id == tag_data.movie_id).first()
        if not movie:
            raise HTTPException(status_code=404, detail="Movie not found")
        
        db_tag = Tag(**tag_data.dict())
        db.add(db_tag)
        db.commit()
        db.refresh(db_tag)
        return db_tag
    
    @staticmethod
    def get_tag(db: Session, user_id: int, movie_id: int, tag: str) -> Optional[Tag]:
        """특정 태그 조회"""
        return db.query(Tag).filter(
            Tag.user_id == user_id,
            Tag.movie_id == movie_id,
            Tag.tag == tag
        ).first()
    
    @staticmethod
    def get_tags_by_movie(db: Session, movie_id: int, skip: int = 0, limit: int = 100) -> List[Tag]:
        """영화 ID로 모든 태그 조회"""
        return db.query(Tag).filter(
            Tag.movie_id == movie_id
        ).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_tags_by_user(db: Session, user_id: int, skip: int = 0, limit: int = 100) -> List[Tag]:
        """사용자 ID로 모든 태그 조회"""
        return db.query(Tag).filter(
            Tag.user_id == user_id
        ).offset(skip).limit(limit).all()
    
    @staticmethod
    def update_tag(db: Session, user_id: int, movie_id: int, tag: str, tag_update: TagCreate) -> Tag:
        """태그 정보 업데이트"""
        db_tag = TagService.get_tag(db, user_id, movie_id, tag)
        if not db_tag:
            raise HTTPException(status_code=404, detail="Tag not found")
        
        for key, value in tag_update.dict().items():
            setattr(db_tag, key, value)
        
        db.commit()
        db.refresh(db_tag)
        return db_tag
    
    @staticmethod
    def delete_tag(db: Session, user_id: int, movie_id: int, tag: str) -> bool:
        """태그 삭제"""
        db_tag = TagService.get_tag(db, user_id, movie_id, tag)
        if not db_tag:
            raise HTTPException(status_code=404, detail="Tag not found")
        
        db.delete(db_tag)
        db.commit()
        return True
    
    @staticmethod
    def search_tags(db: Session, tag_query: str) -> List[Tag]:
        """태그 검색"""
        return db.query(Tag).filter(Tag.tag.ilike(f"%{tag_query}%")).all()