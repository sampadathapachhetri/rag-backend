
from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct,
)

from app.core.config import settings


class QdrantService:
    """Manage document vectors in Qdrant."""

    def __init__(self) -> None:
        self.client = QdrantClient(
            url=settings.qdrant_url
        )

        self.collection_name = settings.qdrant_collection

    def create_collection(self) -> None:
        """Create the collection if it does not exist."""

        collections = self.client.get_collections()

        existing_names = [
            collection.name
            for collection in collections.collections
        ]

        if self.collection_name not in existing_names:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=384,
                    distance=Distance.COSINE,
                ),
            )

    def store_chunks(
        self,
        chunks: list[str],
        embeddings: list[list[float]],
        document_id: int,
        filename: str,
    ) -> None:
        """Store document chunks and embeddings."""

        points = []

        for index, (chunk, vector) in enumerate(
            zip(chunks, embeddings)
        ):
            points.append(
                PointStruct(
                    id=document_id * 100000 + index,
                    vector=vector,
                    payload={
                        "document_id": document_id,
                        "filename": filename,
                        "chunk_index": index,
                        "text": chunk,
                    },
                )
            )

        if points:
            self.client.upsert(
                collection_name=self.collection_name,
                points=points,
            )

    def search_chunks(
        self,
        query_embedding: list[float],
        limit: int = 5,
    ) -> list:
        """Retrieve the most relevant document chunks."""

        results = self.client.query_points(
            collection_name=self.collection_name,
            query=query_embedding,
            limit=limit,
            with_payload=True,
        )

        return results.points


qdrant_service = QdrantService()
