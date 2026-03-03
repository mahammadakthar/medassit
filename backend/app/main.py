"""FastAPI application entry point."""

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.core.logging_config import setup_logging
from app.core.middleware import register_exception_handlers, register_cors
from app.api.router import api_router

logger = logging.getLogger("app")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup / shutdown lifecycle."""
    setup_logging()
    logger.info("MedAssist backend starting up")
    yield
    logger.info("MedAssist backend shutting down")


app = FastAPI(
    title="MedAssist API",
    description="AI-Powered Health Advocacy Platform",
    version="0.1.0",
    lifespan=lifespan,
)

# Register middleware
register_cors(app)
register_exception_handlers(app)

# Register API routes
app.include_router(api_router)


@app.get("/health", tags=["System"])
async def health_check():
    """Health check endpoint."""
    return {"status": "ok"}
