"""Application configuration loaded from environment variables."""

from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings. Values are read from environment variables or .env file."""

    # --- Groq API ---
    GROQ_API_KEY: str = Field(default="", description="Groq API key")
    GROQ_MODEL: str = "llama-3.3-70b-versatile"
    GROQ_FALLBACK_MODEL: str = "mixtral-8x7b-32768"
    GROQ_MAX_TOKENS: int = 4096
    GROQ_TEMPERATURE: float = 0.7
    GROQ_TIMEOUT: int = 30

    # --- Database ---
    DATABASE_URL: str = "sqlite+aiosqlite:///./medassist.db"
    DATABASE_ECHO: bool = False

    # --- ChromaDB ---
    CHROMA_PERSIST_DIR: str = "./chroma_data"
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"

    # --- JWT ---
    JWT_SECRET: str = "dev-secret-change-in-production"
    JWT_REFRESH_SECRET: str = "dev-refresh-secret-change-in-production"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_MINUTES: int = 60
    JWT_REFRESH_DAYS: int = 7

    # --- CORS ---
    CORS_ORIGINS: str = "http://localhost:5173"

    # --- Logging ---
    LOG_LEVEL: str = "DEBUG"
    LOG_FILE: str = "logs/medassist.log"

    # --- Server ---
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    RELOAD: bool = True

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8", "extra": "ignore"}


settings = Settings()
