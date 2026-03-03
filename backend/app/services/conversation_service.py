"""Conversation service."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.conversation import Conversation
from app.models.message import Message
from app.schemas.conversation import ConversationCreate
from app.core.exceptions import NotFoundError


class ConversationService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def list_by_user(self, user_id: str) -> list[Conversation]:
        result = await self.db.execute(
            select(Conversation)
            .where(Conversation.user_id == user_id)
            .order_by(Conversation.updated_at.desc())
        )
        return list(result.scalars().all())

    async def get(self, conversation_id: str, user_id: str) -> Conversation:
        result = await self.db.execute(
            select(Conversation)
            .options(selectinload(Conversation.messages))
            .where(Conversation.id == conversation_id, Conversation.user_id == user_id)
        )
        conv = result.scalar_one_or_none()
        if conv is None:
            raise NotFoundError("Conversation", conversation_id)
        return conv

    async def create(self, user_id: str, data: ConversationCreate) -> Conversation:
        conv = Conversation(user_id=user_id, **data.model_dump())
        self.db.add(conv)
        await self.db.commit()
        await self.db.refresh(conv)
        return conv

    async def delete(self, conversation_id: str, user_id: str) -> None:
        conv = await self.get(conversation_id, user_id)
        await self.db.delete(conv)
        await self.db.commit()

    async def add_message(
        self, conversation_id: str, user_id: str, role: str, content: str, sources: list[dict] | None = None
    ) -> Message:
        """Add a message to a conversation."""
        # Verify ownership
        await self.get(conversation_id, user_id)

        msg = Message(
            conversation_id=conversation_id,
            role=role,
            content=content,
        )
        if sources:
            msg.sources = sources
        self.db.add(msg)
        await self.db.commit()
        await self.db.refresh(msg)
        return msg

    async def send_message(self, conversation_id: str, user_id: str, content: str) -> Message:
        """Save user message, route to appropriate AI agent, return assistant response."""
        from app.agents.router import get_agent

        # Load conversation with messages for history
        conv = await self.get(conversation_id, user_id)

        # Save user message
        await self.add_message(conversation_id, user_id, "user", content)

        # Build conversation history from existing messages
        history = [{"role": m.role, "content": m.content} for m in conv.messages[-10:]]

        # Route to appropriate agent
        agent = get_agent(conv.agent_type)

        try:
            response_content, sources = await agent.respond(content, history)
        except Exception:
            response_content = (
                "I apologize, but I'm having trouble processing your request right now. "
                "Please try again in a moment."
            )
            sources = []

        assistant_msg = await self.add_message(
            conversation_id, user_id, "assistant", response_content, sources=sources
        )
        return assistant_msg

