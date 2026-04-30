from sqlalchemy import Column, Integer, String
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import relationship
from sqlalchemy.sql.sqltypes import Float
from database import Base

class Movie(Base):
    __tablename__ = "movies"
    
    movie_id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    genres = Column(String)
    embedding = Column(ARRAY(Float))  # 384차원 float 벡터
    
    # 관계
    links = relationship("Link", back_populates="movie", cascade="all, delete-orphan")
    ratings = relationship("Rating", back_populates="movie", cascade="all, delete-orphan")
    tags = relationship("Tag", back_populates="movie", cascade="all, delete-orphan")