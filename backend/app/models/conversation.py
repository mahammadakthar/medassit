"""Conversation model."""

from sqlalchemy import Column, String, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship

from app.models.base import Base, TimestampMixin, generate_uuid


class Conversation(Base, TimestampMixin):
    __tablename__ = "conversations"
    __table_args__ = (
        CheckConstraint(
            "agent_type IN ('copilot', 'drug_optimization', 'gap_detector', 'pre_visit', 'appointment_copilot')",
            name="ck_conversation_agent_type",
        ),
    )

    id = Column(String, primary_key=True, default=generate_uuid)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    title = Column(String(200), nullable=True)
    agent_type = Column(String(30), nullable=False, default="copilot")

    # Relationship
    user = relationship("User", back_populates="conversations")
    messages = relationship(
        "Message",
        back_populates="conversation",
        cascade="all, delete-orphan",
        order_by="Message.created_at",
    )

    def __repr__(self) -> str:
        return f"<Conversation {self.id[:8]} ({self.agent_type})>"
