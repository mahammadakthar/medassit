"""Diagnosis gap model."""

import json
from sqlalchemy import Column, String, Text, ForeignKey, CheckConstraint, DateTime
from sqlalchemy.orm import relationship

from app.models.base import Base, TimestampMixin, generate_uuid


class DiagnosisGap(Base, TimestampMixin):
    __tablename__ = "diagnosis_gaps"
    __table_args__ = (
        CheckConstraint(
            "gap_type IN ('missing_screening', 'symptom_pattern', 'medication_conflict', 'guideline_deviation')",
            name="ck_gap_type",
        ),
        CheckConstraint(
            "severity IN ('low', 'medium', 'high', 'critical')",
            name="ck_gap_severity",
        ),
        CheckConstraint(
            "status IN ('new', 'acknowledged', 'resolved', 'dismissed')",
            name="ck_gap_status",
        ),
    )

    id = Column(String, primary_key=True, default=generate_uuid)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    gap_type = Column(String(30), nullable=False)
    title = Column(String(300), nullable=False)
    description = Column(Text, nullable=True)
    severity = Column(String(10), nullable=False, default="medium")
    _evidence = Column("evidence", Text, default="[]")
    recommended_action = Column(Text, nullable=True)
    status = Column(String(20), nullable=False, default="new")
    resolved_at = Column(DateTime(timezone=True), nullable=True)

    # Relationship
    user = relationship("User", back_populates="diagnosis_gaps")

    @property
    def evidence(self) -> list[dict]:
        return json.loads(self._evidence) if self._evidence else []

    @evidence.setter
    def evidence(self, value: list[dict]) -> None:
        self._evidence = json.dumps(value)

    def __repr__(self) -> str:
        return f"<DiagnosisGap {self.title[:30]}>"
