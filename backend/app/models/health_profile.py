"""Health profile model."""

import json
from sqlalchemy import Column, String, Float, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.models.base import Base, TimestampMixin, generate_uuid


class HealthProfile(Base, TimestampMixin):
    __tablename__ = "health_profiles"

    id = Column(String, primary_key=True, default=generate_uuid)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    date_of_birth = Column(String(10), nullable=True)  # YYYY-MM-DD
    sex = Column(String(10), nullable=True)  # male, female, other
    blood_type = Column(String(5), nullable=True)
    height_cm = Column(Float, nullable=True)
    weight_kg = Column(Float, nullable=True)
    _allergies = Column("allergies", Text, default="[]")
    _conditions = Column("conditions", Text, default="[]")
    _family_history = Column("family_history", Text, default="[]")

    # Relationship
    user = relationship("User", back_populates="health_profile")

    # --- JSON list property helpers ---
    @property
    def allergies(self) -> list[str]:
        return json.loads(self._allergies) if self._allergies else []

    @allergies.setter
    def allergies(self, value: list[str]) -> None:
        self._allergies = json.dumps(value)

    @property
    def conditions(self) -> list[str]:
        return json.loads(self._conditions) if self._conditions else []

    @conditions.setter
    def conditions(self, value: list[str]) -> None:
        self._conditions = json.dumps(value)

    @property
    def family_history(self) -> list[str]:
        return json.loads(self._family_history) if self._family_history else []

    @family_history.setter
    def family_history(self, value: list[str]) -> None:
        self._family_history = json.dumps(value)

    def __repr__(self) -> str:
        return f"<HealthProfile user_id={self.user_id}>"
