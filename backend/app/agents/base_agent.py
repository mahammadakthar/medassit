"""Base agent class — shared configuration for all AI agents."""

import logging
from typing import AsyncGenerator

from app.services.groq_llm_service import groq_service
from app.services.rag_service import RAGService

logger = logging.getLogger("app.agents")

MEDICAL_DISCLAIMER = (
    "\n\n---\n⚕️ **Medical Disclaimer:** This information is for educational purposes only "
    "and is not a substitute for professional medical advice, diagnosis, or treatment. "
    "Always consult a qualified healthcare provider."
)

SAFETY_GUARDRAILS = """
CRITICAL SAFETY RULES — NEVER VIOLATE:
1. NEVER provide specific dosage recommendations without citing a source.
2. NEVER diagnose conditions — only suggest possibilities.
3. ALWAYS recommend consulting a healthcare provider for serious symptoms.
4. ALWAYS include the medical disclaimer in responses.
5. If symptoms suggest an emergency (chest pain, difficulty breathing, severe bleeding), 
   IMMEDIATELY advise calling 911 / emergency services.
6. NEVER recommend stopping prescribed medication without consulting a doctor.
7. Cite sources with [Source N] notation when referencing medical information.
"""


class BaseAgent:
    """Abstract base for all MedAssist AI agents."""

    def __init__(
        self,
        system_prompt: str,
        collection_name: str = "patient_health_history",
    ):
        self.system_prompt = SAFETY_GUARDRAILS + "\n\n" + system_prompt
        self.rag_service = RAGService(collection_name)

    async def respond(self, user_message: str, conversation_history: list[dict] | None = None) -> tuple[str, list[dict]]:
        """Generate a response using RAG pipeline."""
        # Retrieve relevant context
        contexts = self.rag_service.retrieve_context(user_message)

        # Build messages
        messages = [{"role": "system", "content": self.system_prompt}]

        # Add context
        if contexts:
            context_text = "\n\n".join(
                f"[Source {i+1}]: {ctx['content']}" for i, ctx in enumerate(contexts)
            )
            messages.append({
                "role": "system",
                "content": f"Relevant context from patient records:\n\n{context_text}",
            })

        # Add conversation history
        if conversation_history:
            messages.extend(conversation_history[-10:])  # Last 10 messages

        messages.append({"role": "user", "content": user_message})

        # Generate response
        response = await groq_service.chat(messages)
        response += MEDICAL_DISCLAIMER

        # Build source citations
        sources = [
            {"index": i + 1, "content": ctx["content"][:200], "metadata": ctx["metadata"]}
            for i, ctx in enumerate(contexts)
        ]

        return response, sources

    async def stream_respond(
        self, user_message: str, conversation_history: list[dict] | None = None
    ) -> AsyncGenerator[str, None]:
        """Stream a response token by token."""
        messages = [{"role": "system", "content": self.system_prompt}]

        if conversation_history:
            messages.extend(conversation_history[-10:])

        messages.append({"role": "user", "content": user_message})

        async for token in groq_service.stream(messages):
            yield token

        yield MEDICAL_DISCLAIMER
