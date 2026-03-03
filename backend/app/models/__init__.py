"""Model registry — import all models for Alembic and app-wide use."""

from app.models.base import Base, TimestampMixin, generate_uuid
from app.models.user import User
from app.models.health_profile import HealthProfile
from app.models.medication import Medication
from app.models.appointment import Appointment
from app.models.conversation import Conversation
from app.models.message import Message
from app.models.diagnosis_gap import DiagnosisGap
from app.models.screening import Screening

__all__ = [
    "Base",
    "TimestampMixin",
    "generate_uuid",
    "User",
    "HealthProfile",
    "Medication",
    "Appointment",
    "Conversation",
    "Message",
    "DiagnosisGap",
    "Screening",
]
