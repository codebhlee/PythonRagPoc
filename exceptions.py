from fastapi import HTTPException
from typing import Any, Dict

class MovieDatabaseException(HTTPException):
    """영화 데이터베이스 기본 예외 클래스"""
    
    def __init__(self, status_code: int, detail: str, extra: Dict[str, Any] = None):
        super().__init__(status_code=status_code, detail=detail)
        self.extra = extra or {}

class NotFoundException(MovieDatabaseException):
    """리소스를 찾을 수 없을 때 발생하는 예외"""
    
    def __init__(self, resource_type: str, resource_id: Any, extra: Dict[str, Any] = None):
        detail = f"{resource_type} with ID {resource_id} not found"
        super().__init__(status_code=404, detail=detail, extra=extra)

class ValidationException(MovieDatabaseException):
    """데이터 유효성 검사 실패 시 발생하는 예외"""
    
    def __init__(self, field: str, message: str, extra: Dict[str, Any] = None):
        detail = f"Validation error for field '{field}': {message}"
        super().__init__(status_code=400, detail=detail, extra=extra)

class DatabaseException(MovieDatabaseException):
    """데이터베이스 오류 발생 시 예외"""
    
    def __init__(self, operation: str, error: str, extra: Dict[str, Any] = None):
        detail = f"Database error during {operation}: {error}"
        super().__init__(status_code=500, detail=detail, extra=extra)

class DuplicateResourceException(MovieDatabaseException):
    """중복 리소스 생성 시 발생하는 예외"""
    
    def __init__(self, resource_type: str, identifier: Any, extra: Dict[str, Any] = None):
        detail = f"{resource_type} with identifier {identifier} already exists"
        super().__init__(status_code=409, detail=detail, extra=extra)

class UnauthorizedException(MovieDatabaseException):
    """인증/권한 오류 발생 시 예외"""
    
    def __init__(self, message: str = "Unauthorized access", extra: Dict[str, Any] = None):
        super().__init__(status_code=401, detail=message, extra=extra)

class ForbiddenException(MovieDatabaseException):
    """접근 금지 오류 발생 시 예외"""
    
    def __init__(self, message: str = "Access forbidden", extra: Dict[str, Any] = None):
        super().__init__(status_code=403, detail=message, extra=extra)