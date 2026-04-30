import re
from typing import List, Optional
from fastapi import HTTPException

def validate_embedding(embedding: Optional[List[float]]) -> None:
    """
    임베딩 벡터 유효성 검사
    - 384차원인지 확인
    - 모든 값이 float인지 확인
    """
    if embedding is None:
        return
    
    if len(embedding) != 384:
        raise HTTPException(
            status_code=400,
            detail=f"Embedding must be 384-dimensional, got {len(embedding)} dimensions"
        )
    
    for i, value in enumerate(embedding):
        if not isinstance(value, (int, float)):
            raise HTTPException(
                status_code=400,
                detail=f"Embedding value at index {i} must be a number, got {type(value).__name__}"
            )

def validate_rating(rating: float) -> None:
    """
    평점 유효성 검사 (0.0 - 5.0 사이)
    """
    if not 0.0 <= rating <= 5.0:
        raise HTTPException(
            status_code=400,
            detail="Rating must be between 0.0 and 5.0"
        )

def validate_timestamp(ts: Optional[int]) -> None:
    """
    타임스탬프 유효성 검사
    """
    if ts is None:
        return
    
    if ts < 0:
        raise HTTPException(
            status_code=400,
            detail="Timestamp must be a positive integer"
        )

def sanitize_string(text: str) -> str:
    """
    문자열 정리 (공백 제거, 특수 문자 제한)
    """
    # 양쪽 공백 제거
    text = text.strip()
    
    # 여러 공백을 하나로
    text = re.sub(r'\s+', ' ', text)
    
    return text

def validate_genres(genres: Optional[str]) -> None:
    """
    장르 문자열 유효성 검사
    """
    if genres is None:
        return
    
    # 쉼표로 구분된 문자열인지 확인
    if not isinstance(genres, str):
        raise HTTPException(
            status_code=400,
            detail="Genres must be a string"
        )
    
    # 각 장르가 비어있지 않은지 확인
    genre_list = [g.strip() for g in genres.split(',') if g.strip()]
    if not genre_list:
        raise HTTPException(
            status_code=400,
            detail="Genres must contain at least one valid genre"
        )