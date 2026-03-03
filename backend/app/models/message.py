"""Message model."""

import json
from sqlalchemy import Column, String, Text, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship

from app.models.base import Base, TimestampMixin, generate_uuid


class Message(Base, TimestampMixin):
    __tablename__ = "messages"
    __table_args__ = (
        CheckConstraint(
            "role IN ('user', 'assistant', 'system')",
            name="ck_message_role",
        ),
    )

    id = Column(String, primary_key=True, default=generate_uuid)
    conversation_id = Column(
        String, ForeignKey("conversations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    role = Column(String(10), nullable=False)
    content = Column(Text, nullable=False)
    _sources = Column("sources", Text, default="[]")
    _metadata_json = Column("metadata_json", Text, nullable=True)

    # Relationship
    conversation = relationship("Conversation", back_populates="messages")

    @property
    def sources(self) -> list[dict]:
        return json.loads(self._sources) if self._sources else []

    @sources.setter
    def sources(self, value: list[dict]) -> None:
        self._sources = json.dumps(value)

    @property
    def msg_metadata(self) -> dict | None:
        return json.loads(self._metadata_json) if self._metadata_json else None

    @msg_metadata.setter
    def msg_metadata(self, value: dict | None) -> None:
        self._metadata_json = json.dumps(value) if value else None

    def __repr__(self) -> str:
        return f"<Message {self.role} in {self.conversation_id[:8]}>"
