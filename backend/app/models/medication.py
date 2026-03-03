"""Medication model."""

import json
from sqlalchemy import Column, String, Boolean, Text, ForeignKey, Index
from sqlalchemy.orm import relationship

from app.models.base import Base, TimestampMixin, generate_uuid


class Medication(Base, TimestampMixin):
    __tablename__ = "medications"

    id = Column(String, primary_key=True, default=generate_uuid)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(200), nullable=False)
    dosage = Column(String(100), nullable=True)
    frequency = Column(String(100), nullable=True)
    prescribing_reason = Column(String(500), nullable=True)
    start_date = Column(String(10), nullable=True)  # YYYY-MM-DD
    end_date = Column(String(10), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    _generic_alternatives = Column("generic_alternatives", Text, default="[]")
    _interactions = Column("interactions", Text, default="[]")

    # Relationship
    user = relationship("User", back_populates="medications")

    @property
    def generic_alternatives(self) -> list[dict]:
        return json.loads(self._generic_alternatives) if self._generic_alternatives else []

    @generic_alternatives.setter
    def generic_alternatives(self, value: list[dict]) -> None:
        self._generic_alternatives = json.dumps(value)

    @property
    def interactions(self) -> list[dict]:
        return json.loads(self._interactions) if self._interactions else []

    @interactions.setter
    def interactions(self, value: list[dict]) -> None:
        self._interactions = json.dumps(value)

    def __repr__(self) -> str:
        return f"<Medication {self.name}>"
