from sqlalchemy import Column, Integer, String, ForeignKey, BigInteger
from sqlalchemy.orm import relationship
from database import Base

class Tag(Base):
    __tablename__ = "tags"
    
    user_id = Column(Integer, primary_key=True)
    movie_id = Column(Integer, ForeignKey("movies.movie_id"), primary_key=True)
    tag = Column(String, primary_key=True)
    ts = Column(BigInteger)
    
    # 관계
    movie = relationship("Movie", back_populates="tags")