-- PostgreSQL 데이터베이스 생성
CREATE DATABASE movie_db;

-- movies 테이블
CREATE TABLE IF NOT EXISTS movies (
    movie_id   INTEGER PRIMARY KEY,
    title      TEXT    NOT NULL,
    genres     TEXT,
    embedding  REAL[]  -- 384차원 float 벡터
);

-- links 테이블
CREATE TABLE IF NOT EXISTS links (
    movie_id   INTEGER PRIMARY KEY REFERENCES movies(movie_id),
    imdb_id    TEXT,
    tmdb_id    INTEGER
);

-- ratings 테이블
CREATE TABLE IF NOT EXISTS ratings (
    user_id    INTEGER NOT NULL,
    movie_id   INTEGER NOT NULL REFERENCES movies(movie_id),
    rating     NUMERIC(2,1) NOT NULL,
    ts         BIGINT,
    PRIMARY KEY (user_id, movie_id)
);

-- tags 테이블
CREATE TABLE IF NOT EXISTS tags (
    user_id    INTEGER NOT NULL,
    movie_id   INTEGER NOT NULL REFERENCES movies(movie_id),
    tag        TEXT    NOT NULL,
    ts         BIGINT,
    PRIMARY KEY (user_id, movie_id, tag)
);

-- 인덱스 생성 (성능 향상)
CREATE INDEX idx_movies_title ON movies(title);
CREATE INDEX idx_ratings_user_id ON ratings(user_id);
CREATE INDEX idx_ratings_movie_id ON ratings(movie_id);
CREATE INDEX idx_tags_movie_id ON tags(movie_id);
CREATE INDEX idx_tags_tag ON tags(tag);