"""Screening model."""

from sqlalchemy import Column, String, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship

from app.models.base import Base, TimestampMixin, generate_uuid


class Screening(Base, TimestampMixin):
    __tablename__ = "screenings"
    __table_args__ = (
        CheckConstraint(
            "status IN ('on_track', 'due_soon', 'overdue', 'completed')",
            name="ck_screening_status",
        ),
    )

    id = Column(String, primary_key=True, default=generate_uuid)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    screening_name = Column(String(200), nullable=False)
    recommended_frequency = Column(String(100), nullable=True)
    last_completed = Column(String(10), nullable=True)  # YYYY-MM-DD
    next_due = Column(String(10), nullable=True)
    guideline_source = Column(String(100), nullable=True)
    status = Column(String(20), nullable=False, default="on_track")

    # Relationship
    user = relationship("User", back_populates="screenings")

    def __repr__(self) -> str:
        return f"<Screening {self.screening_name}>"
