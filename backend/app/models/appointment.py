"""Appointment model."""

from sqlalchemy import Column, String, Text, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship

from app.models.base import Base, TimestampMixin, generate_uuid


class Appointment(Base, TimestampMixin):
    __tablename__ = "appointments"
    __table_args__ = (
        CheckConstraint(
            "status IN ('upcoming', 'completed', 'cancelled')",
            name="ck_appointment_status",
        ),
    )

    id = Column(String, primary_key=True, default=generate_uuid)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    doctor_name = Column(String(200), nullable=False)
    specialty = Column(String(100), nullable=True)
    facility = Column(String(200), nullable=True)
    appointment_date = Column(String, nullable=False)  # ISO datetime string
    reason = Column(Text, nullable=True)
    status = Column(String(20), default="upcoming", nullable=False)
    pre_visit_brief = Column(Text, nullable=True)  # Stored as JSON string
    post_visit_notes = Column(Text, nullable=True)

    # Relationship
    user = relationship("User", back_populates="appointments")

    def __repr__(self) -> str:
        return f"<Appointment {self.doctor_name} on {self.appointment_date}>"
