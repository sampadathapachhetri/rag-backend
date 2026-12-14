
from groq import Groq

from app.core.config import settings


class GroqService:
    """Handle communication with the Groq LLM."""

    def __init__(self) -> None:
        if not settings.groq_api_key:
            raise ValueError("GROQ_API_KEY is not configured.")

        self.client = Groq(
            api_key=settings.groq_api_key
        )

        self.model = "openai/gpt-oss-20b"

    def generate_response(
        self,
        prompt: str,
    ) -> str:
        """Generate an AI response using Groq."""

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            temperature=0.3,
            max_tokens=1024,
        )

        return response.choices[0].message.content or ""


groq_service = GroqService()
