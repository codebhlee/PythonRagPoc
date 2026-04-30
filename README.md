# FastAPI Movie Database CRUD 프로젝트

PostgreSQL 데이터베이스와 FastAPI를 사용한 영화 데이터 CRUD 애플리케이션입니다.

## 프로젝트 구조

```
.
├── main.py              # FastAPI 앱 메인 파일
├── config.py            # Pydantic Settings 설정 관리
├── database.py          # PostgreSQL 데이터베이스 연결 설정
├── vector_db.py         # Qdrant 벡터 데이터베이스 관리
├── dependencies.py      # 의존성 주입 함수
├── exceptions.py       # 커스텀 예외 클래스
├── seed_data.py         # 샘플 데이터 생성 스크립트
├── requirements.txt     # 필요한 패키지 목록
├── .env                 # 환경 변수 파일 (gitignore됨)
├── .gitignore           # git 무시 파일 목록
├── create_tables.sql    # PostgreSQL 테이블 생성 SQL
├── README.md            # 프로젝트 설명
├── models/              # SQLAlchemy 데이터베이스 모델
│   ├── __init__.py
│   ├── movie.py
│   ├── link.py
│   ├── rating.py
│   └── tag.py
├── schemas/            # Pydantic 요청/응답 스키마
│   ├── __init__.py
│   ├── movie.py
│   ├── link.py
│   ├── rating.py
│   └── tag.py
├── api/                # API 라우터 구조
│   ├── __init__.py
│   ├── api.py          # 메인 API 라우터
│   └── endpoints/      # 엔드포인트 라우터
│       ├── __init__.py
│       ├── movies.py
│       ├── links.py
│       ├── ratings.py
│       ├── tags.py
│       └── search.py   # 벡터 검색 엔드포인트
├── services/           # 비즈니스 로직 서비스 레이어
│   ├── __init__.py
│   ├── movie_service.py
│   ├── link_service.py
│   ├── rating_service.py
│   └── tag_service.py
└── utils/              # 유틸리티 함수
    ├── __init__.py
    └── validators.py
```

## 데이터베이스 테이블 구조

### movies 테이블
```sql
CREATE TABLE IF NOT EXISTS movies (
    movie_id   INTEGER PRIMARY KEY,
    title      TEXT    NOT NULL,
    genres     TEXT,
    embedding  REAL[]  -- 384차원 float 벡터
);
```

### links 테이블
```sql
CREATE TABLE IF NOT EXISTS links (
    movie_id   INTEGER PRIMARY KEY REFERENCES movies(movie_id),
    imdb_id    TEXT,
    tmdb_id    INTEGER
);
```

### ratings 테이블
```sql
CREATE TABLE IF NOT EXISTS ratings (
    user_id    INTEGER NOT NULL,
    movie_id   INTEGER NOT NULL REFERENCES movies(movie_id),
    rating     NUMERIC(2,1) NOT NULL,
    ts         BIGINT,
    PRIMARY KEY (user_id, movie_id)
);
```

### tags 테이블
```sql
CREATE TABLE IF NOT EXISTS tags (
    user_id    INTEGER NOT NULL,
    movie_id   INTEGER NOT NULL REFERENCES movies(movie_id),
    tag        TEXT    NOT NULL,
    ts         BIGINT,
    PRIMARY KEY (user_id, movie_id, tag)
);
```

## 설치 및 실행 방법

### 1. 가상환경 생성 및 패키지 설치
```bash
# 필요한 패키지 설치
pip install -r requirements.txt
```

### 2. PostgreSQL 데이터베이스 설정
1. PostgreSQL 설치 및 실행
2. 데이터베이스 생성:
```sql
CREATE DATABASE movie_db;
```

3. 환경변수 설정 (선택사항):
```bash
# Windows PowerShell
$env:DATABASE_URL="postgresql://postgres:password@localhost:5432/movie_db"

# Linux/Mac
export DATABASE_URL="postgresql://postgres:password@localhost:5432/movie_db"
```

### 3. 데이터베이스 테이블 생성
```bash
python database.py
```

### 4. 샘플 데이터 생성
```bash
python seed_data.py
```

### 5. FastAPI 서버 실행
```bash
uvicorn main:app --reload
```

서버가 실행되면 http://localhost:8000 에서 API를 사용할 수 있습니다.

## API 엔드포인트

### 기본 엔드포인트
- `GET /` - API 정보 확인
- `GET /docs` - Swagger UI 문서 (자동 생성)
- `GET /redoc` - ReDoc 문서

### Movies CRUD (API 버전: `/api/v1/movies`)
- `POST /api/v1/movies/` - 영화 생성
- `GET /api/v1/movies/` - 모든 영화 조회
- `GET /api/v1/movies/{movie_id}` - 특정 영화 조회
- `PUT /api/v1/movies/{movie_id}` - 영화 수정
- `DELETE /api/v1/movies/{movie_id}` - 영화 삭제

### Links CRUD (API 버전: `/api/v1/links`)
- `POST /api/v1/links/` - 링크 생성
- `GET /api/v1/links/{movie_id}` - 특정 영화 링크 조회

### Ratings CRUD (API 버전: `/api/v1/ratings`)
- `POST /api/v1/ratings/` - 평점 생성
- `GET /api/v1/ratings/{user_id}/{movie_id}` - 특정 평점 조회

### Tags CRUD (API 버전: `/api/v1/tags`)
- `POST /api/v1/tags/` - 태그 생성
- `GET /api/v1/tags/{user_id}/{movie_id}/{tag}` - 특정 태그 조회

### Vector Search (API 버전: `/api/v1/search`)
- `GET /api/v1/search/similar/by-text` - 텍스트 쿼리와 유사한 영화 검색
- `GET /api/v1/search/similar/by-movie/{movie_id}` - 특정 영화와 유사한 영화 검색
- `GET /api/v1/search/vector-db-info` - 벡터 데이터베이스 정보 조회

## 샘플 요청 예시

### 영화 생성
```bash
curl -X POST "http://localhost:8000/api/v1/movies/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Inception",
    "genres": "Action,Sci-Fi,Thriller",
    "embedding": [0.1, 0.2, 0.3, ...]  # 384차원 벡터
  }'
```

### 영화 조회
```bash
curl "http://localhost:8000/api/v1/movies/1"
```

### 평점 생성
```bash
curl -X POST "http://localhost:8000/api/v1/ratings/" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "movie_id": 1,
    "rating": 4.5,
    "ts": 1640995200
  }'
```

### 벡터 검색 (텍스트 기반)
```bash
curl "http://localhost:8000/api/v1/search/similar/by-text?query=action%20movie&limit=5"
```

### 벡터 검색 (영화 ID 기반)
```bash
curl "http://localhost:8000/api/v1/search/similar/by-movie/1?limit=5"
```

### 벡터 데이터베이스 정보 조회
```bash
curl "http://localhost:8000/api/v1/search/vector-db-info"
```

## 개발 환경
- Python 3.13.5
- FastAPI 0.136.1
- SQLAlchemy 2.0.39
- PostgreSQL
- Qdrant (벡터 데이터베이스)
- Uvicorn 0.46.0
- Pydantic Settings 2.6.1
- python-dotenv 1.1.0
- Sentence Transformers 5.4.1
- PyTorch 2.11.0

## 설정 관리
이 프로젝트는 Pydantic Settings를 사용하여 설정을 관리합니다:

1. **기본 설정**: `config.py`에 정의된 기본값
2. **환경 변수**: `.env` 파일로 오버라이드 가능
3. **우선순위**: 환경 변수 > .env 파일 > 기본값

### 주요 설정 항목
- `DB_USERNAME`: PostgreSQL 사용자 이름 (기본값: devuser)
- `DB_PASSWORD`: PostgreSQL 비밀번호 (기본값: devpassword)
- `DB_HOST`: PostgreSQL 호스트 (기본값: localhost)
- `DB_PORT`: PostgreSQL 포트 (기본값: 5432)
- `DB_NAME`: PostgreSQL 데이터베이스 이름 (기본값: movie_db)
- `QDRANT_HOST`: Qdrant 호스트 (기본값: localhost)
- `QDRANT_PORT`: Qdrant 포트 (기본값: 6333)
- `QDRANT_COLLECTION`: Qdrant 컬렉션 이름 (기본값: movies)
- `EMBEDDING_MODEL`: 임베딩 모델 (기본값: sentence-transformers/all-MiniLM-L6-v2)
- `EMBEDDING_DIMENSION`: 임베딩 차원 (기본값: 384)

## 벡터 검색 기능
이 프로젝트는 Qdrant 벡터 데이터베이스를 사용하여 영화의 의미적 검색을 지원합니다:

1. **자동 임베딩**: 영화가 생성되면 제목과 장르가 자동으로 임베딩되어 Qdrant에 저장됩니다
2. **실시간 업데이트**: 영화 정보가 업데이트되면 벡터도 자동으로 업데이트됩니다
3. **유사성 검색**: 텍스트 쿼리나 특정 영화와 유사한 영화를 검색할 수 있습니다
4. **하이브리드 아키텍처**: PostgreSQL (구조화된 데이터) + Qdrant (벡터 데이터)

## 참고사항
- `embedding` 필드는 384차원 float 벡터 배열입니다
- 모든 외래키 관계는 자동으로 처리됩니다
- API는 자동으로 Swagger 문서를 생성합니다
- 벡터 검색은 Qdrant 서버가 실행 중일 때만 작동합니다


## Qdrant 벡터 데이터베이스 설치 및 실행

### Docker를 사용한 설치 (권장)
```bash
# Qdrant Docker 컨테이너 실행
docker run -p 6333:6333 -p 6334:6334 \
    -v $(pwd)/qdrant_storage:/qdrant/storage \
    qdrant/qdrant
```

### Windows에서 직접 설치
1. [Qdrant 릴리스 페이지](https://github.com/qdrant/qdrant/releases)에서 Windows용 바이너리 다운로드
2. 압축 해제 후 실행:
```bash
# Qdrant 서버 실행
./qdrant.exe
```

### Qdrant 서버 확인
```bash
# Qdrant 서버 상태 확인
curl http://localhost:6333
```

## 벡터 검색 작동 방식
1. 영화가 생성되면 제목과 장르가 결합된 텍스트가 임베딩 모델을 통해 벡터로 변환됩니다
2. 벡터는 Qdrant에 저장되고 PostgreSQL에는 원본 데이터가 저장됩니다
3. 검색 시 쿼리 텍스트가 같은 임베딩 모델을 통해 벡터로 변환됩니다
4. Qdrant는 코사인 유사도를 기반으로 가장 유사한 벡터를 찾습니다
5. 검색 결과는 PostgreSQL에서 상세 정보를 조회하여 반환됩니다

## 문제 해결
1. **Qdrant 연결 오류**: Qdrant 서버가 실행 중인지 확인하세요
2. **임베딩 모델 다운로드 오류**: 인터넷 연결을 확인하고 모델이 자동으로 다운로드됩니다
3. **벡터 저장 실패**: 벡터 DB 오류는 로깅만 하고 CRUD 작업은 계속 진행됩니다