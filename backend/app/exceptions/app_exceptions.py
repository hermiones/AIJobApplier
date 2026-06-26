"""Custom exceptions for AIJOBAPPLIER."""

from fastapi import HTTPException, status


class AIJobApplierException(Exception):
    """Base exception for AIJOBAPPLIER."""
    pass


class AuthenticationException(HTTPException):
    """Raised when authentication fails."""
    
    def __init__(self, detail: str = "Authentication failed"):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=detail,
            headers={"WWW-Authenticate": "Bearer"},
        )


class AuthorizationException(HTTPException):
    """Raised when user lacks required permissions."""
    
    def __init__(self, detail: str = "Not authorized to perform this action"):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=detail,
        )


class NotFoundException(HTTPException):
    """Raised when resource is not found."""
    
    def __init__(self, detail: str = "Resource not found"):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=detail,
        )


class ConflictException(HTTPException):
    """Raised when resource already exists."""
    
    def __init__(self, detail: str = "Resource already exists"):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=detail,
        )


class ValidationException(HTTPException):
    """Raised on validation errors."""
    
    def __init__(self, detail: str = "Validation failed"):
        super().__init__(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=detail,
        )


class ExternalServiceException(AIJobApplierException):
    """Raised when external service fails."""
    pass


class ApifyException(ExternalServiceException):
    """Raised when Apify API fails."""
    pass


class AIServiceException(ExternalServiceException):
    """Raised when AI service fails."""
    pass


class EmailServiceException(ExternalServiceException):
    """Raised when email service fails."""
    pass


class DatabaseException(AIJobApplierException):
    """Raised when database operation fails."""
    pass
