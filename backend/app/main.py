"""
FastAPI application factory and startup/shutdown handlers.

Initializes:
- FastAPI app with configured middleware
- Database connection and migrations
- Logging system
- Event handlers for startup/shutdown
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.core.logging import setup_logging
from app.db import init_db, close_db
from app.middleware import setup_middleware
from app.api.v1 import router as api_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan context manager.
    
    Handles startup and shutdown events.
    """
    # Startup
    setup_logging()
    logger = __import__("app.core.logging", fromlist=["get_logger"]).get_logger(__name__)
    
    logger.info("Starting AIJOBAPPLIER application", version=settings.app_version)
    
    # Initialize database unless we are running test coverage or integration tests directly
    if settings.environment != "test":
        await init_db()
        logger.info("Database initialized")
    else:
        logger.info("Skipping database initialization in test environment")

    yield
    
    # Shutdown
    logger.info("Shutting down AIJOBAPPLIER application")
    await close_db()
    logger.info("Database connection closed")


def create_app() -> FastAPI:
    """
    Create and configure FastAPI application.
    
    Returns:
        FastAPI: Configured application instance
    """
    # Create FastAPI app with lifespan
    app = FastAPI(
        title=settings.api_title,
        description=settings.api_description,
        version=settings.app_version,
        lifespan=lifespan,
        debug=settings.debug,
    )
    
    # Setup middleware
    setup_middleware(app)
    
    # Health check endpoint
    @app.get("/health")
    async def health_check():
        """
        Health check endpoint.
        
        Returns:
            dict: Health status
        """
        return {
            "status": "ok",
            "version": settings.app_version,
            "environment": settings.environment,
        }
    
    # Root endpoint
    @app.get("/")
    async def root():
        """
        Root endpoint.
        
        Returns:
            dict: API information
        """
        return {
            "name": settings.app_name,
            "version": settings.app_version,
            "docs_url": "/docs",
            "redoc_url": "/redoc",
        }

    app.include_router(api_router, prefix=settings.api_prefix)

    return app


# Create app instance
app = create_app()


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug,
        log_level=settings.log_level.lower(),
    )
