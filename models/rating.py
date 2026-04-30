from sqlalchemy import Column, Integer, ForeignKey, Numeric, BigInteger
from sqlalchemy.orm import relationship
from database import Base

class Rating(Base):
    __tablename__ = "ratings"
    
    user_id = Column(Integer, primary_key=True)
    movie_id = Column(Integer, ForeignKey("movies.movie_id"), primary_key=True)
    rating = Column(Numeric(2, 1), nullable=False)
    ts = Column(BigInteger)
    
    # 관계
    movie = relationship("Movie", back_populates="ratings")