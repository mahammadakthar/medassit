"""Groq LLM service wrapper."""

import logging
from typing import AsyncGenerator

from groq import AsyncGroq, APIError, RateLimitError as GroqRateLimitError

from app.core.config import settings
from app.core.exceptions import LLMError, RateLimitError

logger = logging.getLogger("app.services.groq")


class GroqLLMService:
    """Wrapper around Groq API for chat completions."""

    def __init__(self):
        self.client = AsyncGroq(api_key=settings.GROQ_API_KEY)
        self.model = settings.GROQ_MODEL
        self.fallback_model = settings.GROQ_FALLBACK_MODEL
        self.max_tokens = settings.GROQ_MAX_TOKENS
        self.temperature = settings.GROQ_TEMPERATURE
        self.timeout = settings.GROQ_TIMEOUT

    async def chat(
        self,
        messages: list[dict],
        model: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> str:
        """Send a non-streaming chat completion request."""
        try:
            response = await self.client.chat.completions.create(
                model=model or self.model,
                messages=messages,
                temperature=temperature or self.temperature,
                max_tokens=max_tokens or self.max_tokens,
                timeout=self.timeout,
            )
            return response.choices[0].message.content or ""
        except GroqRateLimitError:
            logger.warning("Rate limit hit on %s, trying fallback", model or self.model)
            if model != self.fallback_model:
                return await self.chat(
                    messages, model=self.fallback_model, temperature=temperature, max_tokens=max_tokens
                )
            raise RateLimitError("Groq API")
        except APIError as e:
            logger.error("Groq API error: %s", e)
            raise LLMError(f"LLM request failed: {e}")

    async def stream(
        self,
        messages: list[dict],
        model: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> AsyncGenerator[str, None]:
        """Stream chat completion tokens."""
        try:
            response = await self.client.chat.completions.create(
                model=model or self.model,
                messages=messages,
                temperature=temperature or self.temperature,
                max_tokens=max_tokens or self.max_tokens,
                timeout=self.timeout,
                stream=True,
            )
            async for chunk in response:
                delta = chunk.choices[0].delta
                if delta and delta.content:
                    yield delta.content
        except GroqRateLimitError:
            raise RateLimitError("Groq API")
        except APIError as e:
            raise LLMError(f"LLM streaming failed: {e}")


# Singleton
groq_service = GroqLLMService()
