
from qdrant_client.models import Filter, FieldCondition, MatchValue

from app.integrations.qdrant_client import qdrant_service


def test_store_and_retrieve_chunk():
    document_id = 9999

    chunks = ["Artificial intelligence uses machine learning."]
    embeddings = [[0.01] * 384]

    qdrant_service.store_chunks(
        chunks=chunks,
        embeddings=embeddings,
        document_id=document_id,
        filename="test.txt",
    )

    records, _ = qdrant_service.client.scroll(
        collection_name=qdrant_service.collection_name,
        scroll_filter=Filter(
            must=[
                FieldCondition(
                    key="document_id",
                    match=MatchValue(value=document_id),
                )
            ]
        ),
        limit=10,
        with_payload=True,
    )

    assert len(records) == 1
    assert records[0].payload["text"] == chunks[0]
    assert records[0].payload["filename"] == "test.txt"
