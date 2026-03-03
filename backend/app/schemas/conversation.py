"""Conversation & message schemas."""

from datetime import datetime

from pydantic import BaseModel, Field


class ConversationCreate(BaseModel):
    title: str | None = None
    agent_type: str = "copilot"


class ConversationResponse(BaseModel):
    id: str
    user_id: str
    title: str | None = None
    agent_type: str
    created_at: datetime

    model_config = {"from_attributes": True}


class MessageCreate(BaseModel):
    content: str = Field(max_length=10000)


class MessageResponse(BaseModel):
    id: str
    conversation_id: str
    role: str
    content: str
    sources: list[dict] = []
    created_at: datetime

    model_config = {"from_attributes": True}


class ChatRequest(BaseModel):
    message: str = Field(max_length=10000)
    stream: bool = False
