
from app.integrations.redis_client import redis_service


def test_save_and_retrieve_message():
    session_id = "test_session_001"

    redis_service.client.delete(f"chat:{session_id}")

    redis_service.save_message(
        session_id,
        "user",
        "Hello!",
    )

    redis_service.save_message(
        session_id,
        "assistant",
        "Hi! How can I help?",
    )

    history = redis_service.get_history(session_id)

    assert len(history) == 2
    assert history[0] == "user: Hello!"
    assert history[1] == "assistant: Hi! How can I help?"

    redis_service.client.delete(f"chat:{session_id}")
