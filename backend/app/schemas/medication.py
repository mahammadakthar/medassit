"""Medication schemas."""

from pydantic import BaseModel, Field


class MedicationCreate(BaseModel):
    name: str = Field(max_length=200)
    dosage: str | None = None
    frequency: str | None = None
    prescribing_reason: str | None = None
    start_date: str | None = None
    end_date: str | None = None
    is_active: bool = True


class MedicationUpdate(BaseModel):
    name: str | None = None
    dosage: str | None = None
    frequency: str | None = None
    prescribing_reason: str | None = None
    start_date: str | None = None
    end_date: str | None = None
    is_active: bool | None = None


class MedicationResponse(BaseModel):
    id: str
    user_id: str
    name: str
    dosage: str | None = None
    frequency: str | None = None
    prescribing_reason: str | None = None
    start_date: str | None = None
    end_date: str | None = None
    is_active: bool
    generic_alternatives: list[dict] = []
    interactions: list[dict] = []

    model_config = {"from_attributes": True}
