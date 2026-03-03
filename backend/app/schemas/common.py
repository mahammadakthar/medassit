"""Common schemas shared across the API."""

from pydantic import BaseModel


class ErrorDetail(BaseModel):
    code: int
    message: str
    details: dict = {}


class ErrorResponse(BaseModel):
    error: ErrorDetail


class PaginatedResponse(BaseModel):
    items: list
    total: int
    page: int
    per_page: int
    total_pages: int
