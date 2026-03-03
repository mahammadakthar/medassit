"""ChromaDB service for vector operations."""

import logging
from app.db.chromadb_client import get_or_create_collection
from app.core.exceptions import VectorStoreError

logger = logging.getLogger("app.services.chromadb")


class ChromaDBService:
    """CRUD operations on ChromaDB collections."""

    def __init__(self, collection_name: str):
        try:
            self.collection = get_or_create_collection(collection_name)
        except Exception as e:
            raise VectorStoreError(f"Failed to access collection {collection_name}: {e}")

    def add(self, documents: list[str], ids: list[str], metadatas: list[dict] | None = None) -> None:
        """Add documents to the collection."""
        try:
            self.collection.add(documents=documents, ids=ids, metadatas=metadatas)
        except Exception as e:
            raise VectorStoreError(f"Failed to add documents: {e}")

    def query(
        self,
        query_text: str,
        n_results: int = 5,
        where: dict | None = None,
    ) -> dict:
        """Query the collection with text."""
        try:
            # ChromaDB throws if collection is empty
            if self.collection.count() == 0:
                return {"documents": [[]], "metadatas": [[]], "distances": [[]]}
            kwargs = {"query_texts": [query_text], "n_results": min(n_results, self.collection.count())}
            if where:
                kwargs["where"] = where
            return self.collection.query(**kwargs)
        except Exception as e:
            logger.warning("ChromaDB query failed (returning empty): %s", e)
            return {"documents": [[]], "metadatas": [[]], "distances": [[]]}

    def delete(self, ids: list[str]) -> None:
        """Delete documents by IDs."""
        try:
            self.collection.delete(ids=ids)
        except Exception as e:
            raise VectorStoreError(f"Failed to delete documents: {e}")

    def count(self) -> int:
        """Return document count."""
        return self.collection.count()
