
from fastapi import FastAPI

from app.api.routes.documents import router as documents_router
from app.db.database import Base, engine
from app.models.document import Document
from app.api.routes.chat import router as chat_router
from app.models.booking import Booking
from app.api.routes.bookings import router as bookings_router

Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Palm Mind RAG API",
    description="Document ingestion and conversational RAG backend",
    version="1.0.0",
)


app.include_router(documents_router)
app.include_router(chat_router)
app.include_router(bookings_router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
