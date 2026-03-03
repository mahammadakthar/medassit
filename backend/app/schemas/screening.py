"""Screening schemas."""

from pydantic import BaseModel


class ScreeningCreate(BaseModel):
    screening_name: str
    recommended_frequency: str | None = None
    last_completed: str | None = None
    next_due: str | None = None
    guideline_source: str | None = None
    status: str = "on_track"


class ScreeningUpdate(BaseModel):
    last_completed: str | None = None
    next_due: str | None = None
    status: str | None = None


class ScreeningResponse(BaseModel):
    id: str
    user_id: str
    screening_name: str
    recommended_frequency: str | None = None
    last_completed: str | None = None
    next_due: str | None = None
    guideline_source: str | None = None
    status: str

    model_config = {"from_attributes": True}
