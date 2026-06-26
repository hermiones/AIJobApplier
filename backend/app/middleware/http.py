"""Request and exception middleware."""

import time
from typing import Callable

from fastapi import Request, Response
from starlette.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware

from app.core.config import settings
from app.core.logging import get_logger


logger = get_logger(__name__)


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    """Middleware to log incoming requests and responses."""
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        """Log request and response."""
        if not settings.enable_request_logging:
            return await call_next(request)
        
        start_time = time.time()
        
        # Log incoming request
        logger.info(
            "incoming_request",
            method=request.method,
            path=request.url.path,
            client=request.client.host if request.client else None,
        )
        
        try:
            response = await call_next(request)
        except Exception as exc:
            logger.exception(
                "request_exception",
                method=request.method,
                path=request.url.path,
                exception=str(exc),
            )
            raise
        
        # Log response
        process_time = time.time() - start_time
        logger.info(
            "outgoing_response",
            method=request.method,
            path=request.url.path,
            status_code=response.status_code,
            duration_ms=round(process_time * 1000, 2),
        )
        
        response.headers["X-Process-Time"] = str(process_time)
        return response


class ExceptionMiddleware(BaseHTTPMiddleware):
    """Middleware to handle exceptions and return proper HTTP responses."""
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        """Handle exceptions during request processing."""
        if not settings.enable_exception_middleware:
            return await call_next(request)
        
        try:
            return await call_next(request)
        except Exception as exc:
            logger.exception(
                "unhandled_exception",
                method=request.method,
                path=request.url.path,
                exception_type=type(exc).__name__,
            )
            raise


def setup_cors(app) -> None:
    """
    Setup CORS middleware.
    
    Args:
        app: FastAPI application instance
    """
    if not settings.enable_cors:
        return
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )


def setup_middleware(app) -> None:
    """
    Setup all middleware.
    
    Args:
        app: FastAPI application instance
    """
    # Add middleware in reverse order of desired execution
    if settings.enable_exception_middleware:
        app.add_middleware(ExceptionMiddleware)
    
    if settings.enable_request_logging:
        app.add_middleware(RequestLoggingMiddleware)
    
    setup_cors(app)
