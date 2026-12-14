
from fastapi import APIRouter, HTTPException

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.rag import rag_service

router = APIRouter(
    prefix="/api/v1/chat",
    tags=["Chat"],
)

@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    """Answer a question using conversational RAG."""

    try:
        result = rag_service.ask(
            question=request.question,
            session_id=request.session_id,
        )

        return ChatResponse(**result)

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Failed to generate chat response.",
        ) from error