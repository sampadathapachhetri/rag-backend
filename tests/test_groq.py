
from app.integrations.groq_client import groq_service


def test_groq_response():
    response = groq_service.generate_response(
        "Explain artificial intelligence in one sentence."
    )

    assert isinstance(response, str)
    assert len(response) > 0

    print("\nGroq response:", response)
