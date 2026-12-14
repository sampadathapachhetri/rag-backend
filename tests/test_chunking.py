
from app.services.chunking import (
    fixed_chunking,
    recursive_chunking,
)


def test_fixed_chunking():
    text = "A" * 2500

    chunks = fixed_chunking(
        text,
        chunk_size=1000,
        overlap=200,
    )

    assert len(chunks) == 4
    assert len(chunks[0]) == 1000


def test_recursive_chunking():
    text = (
        "Machine learning is useful. "
        "Artificial intelligence is growing.\n\n"
        "Data science involves statistics."
    )

    chunks = recursive_chunking(
        text,
        chunk_size=50,
        overlap=10,
    )

    assert len(chunks) > 1
    assert all(len(chunk) <= 50 for chunk in chunks)
