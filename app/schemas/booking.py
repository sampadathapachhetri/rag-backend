
from datetime import date, time
from pydantic import BaseModel, EmailStr, Field


class BookingDetails(BaseModel):
    """Extracted interview booking information."""

    name: str | None = None
    email: EmailStr | None = None
    interview_date: date | None = None
    interview_time: time | None = None


class BookingResponse(BaseModel):
    """Response returned after booking."""

    message: str
    booking_id: int | None = None
    booking: BookingDetails | None = None


class BookingRequest(BaseModel):
    """Incoming interview booking request."""

    message: str = Field(
        ...,
        min_length=1,
        description="User's booking message",
    )

    session_id: str = Field(
        ...,
        min_length=1,
        description="Unique conversation session ID",
    )
