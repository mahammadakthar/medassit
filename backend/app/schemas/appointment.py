"""Appointment schemas."""

from pydantic import BaseModel, Field


class AppointmentCreate(BaseModel):
    doctor_name: str = Field(max_length=200)
    specialty: str | None = None
    facility: str | None = None
    appointment_date: str
    reason: str | None = None


class AppointmentUpdate(BaseModel):
    doctor_name: str | None = None
    specialty: str | None = None
    facility: str | None = None
    appointment_date: str | None = None
    reason: str | None = None
    status: str | None = None
    post_visit_notes: str | None = None


class AppointmentResponse(BaseModel):
    id: str
    user_id: str
    doctor_name: str
    specialty: str | None = None
    facility: str | None = None
    appointment_date: str
    reason: str | None = None
    status: str
    pre_visit_brief: str | None = None
    post_visit_notes: str | None = None

    model_config = {"from_attributes": True}
