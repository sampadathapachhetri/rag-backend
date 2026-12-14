
from app.services.rag import rag_service
from app.integrations.redis_client import redis_service


def test_rag_pipeline():
    session_id = "test-session-001"

    redis_service.client.delete(f"chat:{session_id}")

    question = "What is artificial intelligence?"

    result = rag_service.ask(
        question=question,
        session_id=session_id,
    )

    assert result["question"] == question
    assert isinstance(result["answer"], str)
    assert len(result["answer"]) > 0

    history = redis_service.get_history(session_id)

    assert len(history) == 2
    assert history[0] == f"user: {question}"
    assert history[1].startswith("assistant: ")

    print("\nConversation history:", history)


def test_multi_turn_memory():
    session_id = "test-session-002"

    redis_service.client.delete(f"chat:{session_id}")

    rag_service.ask(
        question="What is machine learning?",
        session_id=session_id,
    )

    history = redis_service.get_history(session_id)

    assert len(history) == 2
    assert "machine learning" in history[0].lower()
