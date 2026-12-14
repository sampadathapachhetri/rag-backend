
import json
import redis

from app.core.config import settings


class RedisService:
    """Manage conversational memory using Redis."""

    def __init__(self) -> None:
        self.client = redis.Redis.from_url(
            settings.redis_url,
            decode_responses=True,
        )

    def save_message(
        self,
        session_id: str,
        role: str,
        content: str,
    ) -> None:
        """Save a conversation message."""

        key = f"chat:{session_id}"

        self.client.rpush(
            key,
            f"{role}: {content}",
        )

    def get_history(
        self,
        session_id: str,
    ) -> list[str]:
        """Retrieve conversation history."""

        key = f"chat:{session_id}"

        return self.client.lrange(key, 0, -1)

    def save_pending_booking(
        self,
        session_id: str,
        details: dict,
    ) -> None:
        """Save incomplete booking details."""

        key = f"booking:{session_id}"

        self.client.set(
            key,
            json.dumps(details),
        )

    def get_pending_booking(
        self,
        session_id: str,
    ) -> dict:
        """Retrieve incomplete booking details."""

        key = f"booking:{session_id}"

        data = self.client.get(key)

        return json.loads(data) if data else {}

    def clear_pending_booking(
        self,
        session_id: str,
    ) -> None:
        """Clear pending booking details."""

        key = f"booking:{session_id}"

        self.client.delete(key)


redis_service = RedisService()
