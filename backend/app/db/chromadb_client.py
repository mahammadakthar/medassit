"""ChromaDB client singleton and embedding function."""

import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

from app.core.config import settings

# Embedding function
embedding_function = SentenceTransformerEmbeddingFunction(
    model_name=settings.EMBEDDING_MODEL
)

# Persistent client
chroma_client = chromadb.PersistentClient(path=settings.CHROMA_PERSIST_DIR)

# Collection names
COLLECTIONS = [
    "patient_health_history",
    "medical_knowledge",
    "conversation_memory",
    "gap_detection_context",
]


def get_or_create_collection(name: str):
    """Get or create a ChromaDB collection with the shared embedding function."""
    return chroma_client.get_or_create_collection(
        name=name,
        embedding_function=embedding_function,
    )


def init_collections():
    """Initialize all required ChromaDB collections."""
    for name in COLLECTIONS:
        get_or_create_collection(name)
        print(f"  ✓ ChromaDB collection: {name}")
