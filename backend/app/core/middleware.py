"""Middleware: error handler and CORS configuration."""

import logging
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.config import settings
from app.core.exceptions import MedAssistError

logger = logging.getLogger("app.middleware")

# Map internal error codes to HTTP status codes
_ERROR_STATUS_MAP: list[tuple[range, int]] = [
    (range(1000, 1100), 400),   # Validation → 400
    (range(1100, 1200), 401),   # Authentication → 401
    (range(1200, 1300), 403),   # Authorization → 403
    (range(1300, 1400), 404),   # Not found → 404
    (range(1400, 1500), 502),   # External API → 502
    (range(1500, 1600), 503),   # LLM → 503
    (range(1600, 1700), 422),   # Business logic → 422
    (range(1700, 1800), 500),   # Vector store → 500
]


def _code_to_status(code: int) -> int:
    for code_range, status in _ERROR_STATUS_MAP:
        if code in code_range:
            return status
    return 500


def register_exception_handlers(app: FastAPI) -> None:
    """Register all exception handlers on the FastAPI app."""

    @app.exception_handler(MedAssistError)
    async def medassist_error_handler(_request: Request, exc: MedAssistError) -> JSONResponse:
        status_code = _code_to_status(exc.code)
        logger.error("MedAssistError %d: %s", exc.code, exc.message)
        return JSONResponse(
            status_code=status_code,
            content={
                "error": {
                    "code": exc.code,
                    "message": exc.message,
                    "details": exc.details,
                }
            },
        )

    @app.exception_handler(StarletteHTTPException)
    async def http_error_handler(_request: Request, exc: StarletteHTTPException) -> JSONResponse:
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": {
                    "code": exc.status_code,
                    "message": str(exc.detail),
                    "details": {},
                }
            },
        )

    @app.exception_handler(Exception)
    async def generic_error_handler(_request: Request, exc: Exception) -> JSONResponse:
        logger.exception("Unhandled error: %s", exc)
        return JSONResponse(
            status_code=500,
            content={
                "error": {
                    "code": 500,
                    "message": "An unexpected error occurred.",
                    "details": {},
                }
            },
        )


def register_cors(app: FastAPI) -> None:
    """Register CORS middleware."""
    origins = [o.strip() for o in settings.CORS_ORIGINS.split(",") if o.strip()]
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
        allow_headers=["Authorization", "Content-Type"],
        max_age=600,
    )
