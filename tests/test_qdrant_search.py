
from app.integrations.qdrant_client import qdrant_service
from app.services.embeddings import embedding_service


def test_search_chunks():
    question = "What is artificial intelligence?"

    query_embedding = embedding_service.generate_embedding(
        question
    )

    results = qdrant_service.search_chunks(
        query_embedding=query_embedding,
        limit=5,
    )

    assert len(results) > 0

    for result in results:
        assert result.payload is not None
        assert "text" in result.payload
