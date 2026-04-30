from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Link(Base):
    __tablename__ = "links"
    
    movie_id = Column(Integer, ForeignKey("movies.movie_id"), primary_key=True)
    imdb_id = Column(String)
    tmdb_id = Column(Integer)
    
    # 관계
    movie = relationship("Movie", back_populates="links")