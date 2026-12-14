
from app.services.embeddings import embedding_service


def test_single_embedding():
    text = "Artificial intelligence is transforming technology."

    vector = embedding_service.generate_embedding(text)

    assert len(vector) == 384
    assert all(isinstance(value, float) for value in vector)


def test_multiple_embeddings():
    texts = [
        "Machine learning uses data.",
        "Python is a programming language.",
    ]

    vectors = embedding_service.generate_embeddings(texts)

    assert len(vectors) == 2
    assert all(len(vector) == 384 for vector in vectors)
