"""
Logging configuration using structlog.

Provides structured logging with JSON output for production
and human-readable format for development.
"""

import json
import logging
import sys
from typing import Any

import structlog

from app.core.config import settings


def setup_logging() -> None:
    """
    Configure structured logging for the application.
    
    Sets up:
    - Structlog for structured logging
    - JSON output for production, text for development
    - Optional file logging
    - Standard library logging integration
    """
    
    # Determine if we should use JSON formatting
    use_json = settings.log_format == "json"
    
    # Configure standard library logging
    logging.basicConfig(
        format="%(message)s",
        stream=sys.stdout,
        level=getattr(logging, settings.log_level),
    )
    
    # Structlog configuration
    structlog.configure(
        processors=[
            structlog.stdlib.filter_by_level,
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.stdlib.PositionalArgumentsFormatter(),
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.UnicodeDecoder(),
            structlog.processors.JSONRenderer() if use_json else structlog.dev.ConsoleRenderer(),
        ],
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )
    
    # Get structlog logger
    logger = structlog.get_logger()
    logger.info(
        "Logging initialized",
        environment=settings.environment,
        log_level=settings.log_level,
        format=settings.log_format
    )


def get_logger(name: str) -> structlog.stdlib.BoundLogger:
    """
    Get a structlog logger instance.
    
    Args:
        name: Logger name (typically __name__ from calling module)
        
    Returns:
        structlog.stdlib.BoundLogger: Logger instance
    """
    return structlog.get_logger(name)


class RequestContextFilter(logging.Filter):
    """
    Filter to add request context to log records.
    
    Useful for adding request IDs, user IDs, etc. to logs.
    """
    
    def filter(self, record: logging.LogRecord) -> bool:
        """Add context to log record."""
        # This can be extended to add request-specific context
        return True


def log_exception(
    logger: structlog.stdlib.BoundLogger,
    exception: Exception,
    **kwargs: Any
) -> None:
    """
    Log an exception with additional context.
    
    Args:
        logger: Structlog logger instance
        exception: Exception to log
        **kwargs: Additional context to include in log
    """
    logger.exception(
        "Exception occurred",
        exception_type=type(exception).__name__,
        exception_message=str(exception),
        **kwargs
    )
