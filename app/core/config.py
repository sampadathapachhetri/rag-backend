
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Palm Mind RAG API"
    debug: bool = True

    groq_api_key: str = ""

    qdrant_url: str = "http://localhost:6333"
    qdrant_collection: str = "palmind_documents"

    redis_url: str = "redis://localhost:6379/0"

    database_url: str = "sqlite:///./palmind.db"

    embedding_model: str = (
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )


settings = Settings()
