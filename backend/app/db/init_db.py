"""Database initialization script.

Usage:
    python -m app.db.init_db
"""

import asyncio
from app.models import Base
from app.db.session import engine


async def init_database():
    """Create all database tables."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✓ SQLite database tables created")


def init_chromadb():
    """Initialize ChromaDB collections."""
    from app.db.chromadb_client import init_collections
    init_collections()
    print("✓ ChromaDB collections initialized")


async def main():
    print("Initializing MedAssist database...")
    await init_database()
    init_chromadb()
    print("\nDone! Database is ready.")


if __name__ == "__main__":
    asyncio.run(main())
