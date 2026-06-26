"""Exception classes."""

from app.exceptions.app_exceptions import (
    AIJobApplierException,
    AuthenticationException,
    AuthorizationException,
    NotFoundException,
    ConflictException,
    ValidationException,
    ExternalServiceException,
    ApifyException,
    AIServiceException,
    EmailServiceException,
    DatabaseException,
)

__all__ = [
    "AIJobApplierException",
    "AuthenticationException",
    "AuthorizationException",
    "NotFoundException",
    "ConflictException",
    "ValidationException",
    "ExternalServiceException",
    "ApifyException",
    "AIServiceException",
    "EmailServiceException",
    "DatabaseException",
]
