from database import SessionLocal
from models import Movie, Link, Rating, Tag
from vector_db import get_vector_db
import random

def create_sample_data():
    db = SessionLocal()
    vector_db = get_vector_db()
    
    try:
        # 샘플 영화 데이터
        movies = [
            Movie(
                movie_id=1,
                title="The Shawshank Redemption",
                genres="Drama",
                embedding=[random.uniform(-1, 1) for _ in range(384)]
            ),
            Movie(
                movie_id=2,
                title="The Godfather",
                genres="Crime,Drama",
                embedding=[random.uniform(-1, 1) for _ in range(384)]
            ),
            Movie(
                movie_id=3,
                title="The Dark Knight",
                genres="Action,Crime,Drama",
                embedding=[random.uniform(-1, 1) for _ in range(384)]
            ),
            Movie(
                movie_id=4,
                title="Pulp Fiction",
                genres="Crime,Drama",
                embedding=[random.uniform(-1, 1) for _ in range(384)]
            ),
            Movie(
                movie_id=5,
                title="Forrest Gump",
                genres="Drama,Romance",
                embedding=[random.uniform(-1, 1) for _ in range(384)]
            ),
        ]
        
        # 샘플 링크 데이터
        links = [
            Link(movie_id=1, imdb_id="tt0111161", tmdb_id=278),
            Link(movie_id=2, imdb_id="tt0068646", tmdb_id=238),
            Link(movie_id=3, imdb_id="tt0468569", tmdb_id=155),
            Link(movie_id=4, imdb_id="tt0110912", tmdb_id=680),
            Link(movie_id=5, imdb_id="tt0109830", tmdb_id=13),
        ]
        
        # 샘플 평점 데이터
        ratings = [
            Rating(user_id=1, movie_id=1, rating=4.5, ts=1640995200),
            Rating(user_id=1, movie_id=2, rating=5.0, ts=1641081600),
            Rating(user_id=2, movie_id=1, rating=4.0, ts=1641168000),
            Rating(user_id=2, movie_id=3, rating=4.5, ts=1641254400),
            Rating(user_id=3, movie_id=4, rating=4.0, ts=1641340800),
            Rating(user_id=3, movie_id=5, rating=4.5, ts=1641427200),
        ]
        
        # 샘플 태그 데이터
        tags = [
            Tag(user_id=1, movie_id=1, tag="prison", ts=1640995200),
            Tag(user_id=1, movie_id=1, tag="hope", ts=1640995200),
            Tag(user_id=2, movie_id=2, tag="mafia", ts=1641081600),
            Tag(user_id=2, movie_id=3, tag="batman", ts=1641168000),
            Tag(user_id=3, movie_id=4, tag="non-linear", ts=1641254400),
            Tag(user_id=3, movie_id=5, tag="inspirational", ts=1641340800),
        ]
        
        # 데이터베이스에 추가
        for movie in movies:
            db.merge(movie)
        
        for link in links:
            db.merge(link)
            
        for rating in ratings:
            db.merge(rating)
            
        for tag in tags:
            db.merge(tag)
        
        db.commit()
        print("Sample data created successfully in PostgreSQL!")
        
        # 벡터 데이터베이스에 영화 데이터 저장
        print("Saving movie vectors to Qdrant...")
        for movie in movies:
            try:
                vector_db.upsert_movie_vector(
                    movie_id=movie.movie_id,
                    title=movie.title,
                    genres=movie.genres
                )
                print(f"  - Saved vector for movie: {movie.title}")
            except Exception as e:
                print(f"  - Failed to save vector for movie {movie.title}: {e}")
        
        print("Vector data saved successfully to Qdrant!")
        
    except Exception as e:
        print(f"Error creating sample data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_sample_data()