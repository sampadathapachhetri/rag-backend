
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        description="The user's question",
    )

    session_id: str = Field(
        ...,
        min_length=1,
        description="Unique conversation session ID",
    )


class ChatResponse(BaseModel):
    question: str
    answer: str
    session_id: str
