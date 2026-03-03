"""Health profile schemas."""

from pydantic import BaseModel, Field


class HealthProfileCreate(BaseModel):
    date_of_birth: str | None = None
    sex: str | None = None
    blood_type: str | None = None
    height_cm: float | None = Field(None, ge=30, le=300)
    weight_kg: float | None = Field(None, ge=1, le=500)
    allergies: list[str] = []
    conditions: list[str] = []
    family_history: list[str] = []


class HealthProfileUpdate(BaseModel):
    date_of_birth: str | None = None
    sex: str | None = None
    blood_type: str | None = None
    height_cm: float | None = Field(None, ge=30, le=300)
    weight_kg: float | None = Field(None, ge=1, le=500)
    allergies: list[str] | None = None
    conditions: list[str] | None = None
    family_history: list[str] | None = None


class HealthProfileResponse(BaseModel):
    id: str
    user_id: str
    date_of_birth: str | None = None
    sex: str | None = None
    blood_type: str | None = None
    height_cm: float | None = None
    weight_kg: float | None = None
    allergies: list[str] = []
    conditions: list[str] = []
    family_history: list[str] = []

    model_config = {"from_attributes": True}
