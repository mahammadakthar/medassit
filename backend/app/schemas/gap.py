"""Diagnosis gap schemas."""

from pydantic import BaseModel


class GapResponse(BaseModel):
    id: str
    user_id: str
    gap_type: str
    title: str
    description: str | None = None
    severity: str
    evidence: list[dict] = []
    recommended_action: str | None = None
    status: str

    model_config = {"from_attributes": True}


class GapStatusUpdate(BaseModel):
    status: str  # new, acknowledged, resolved, dismissed
