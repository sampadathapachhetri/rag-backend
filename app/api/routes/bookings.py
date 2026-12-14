
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.booking import BookingRequest, BookingResponse
from app.services.booking import booking_service


router = APIRouter(
    prefix="/api/v1/bookings",
    tags=["Interview Bookings"],
)


@router.post("/", response_model=BookingResponse)
def create_booking(
    request: BookingRequest,
    db: Session = Depends(get_db),
) -> BookingResponse:
    """Collect interview booking details across messages."""

    try:
        return booking_service.process_booking_message(
            message=request.message,
            session_id=request.session_id,
            db=db,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Failed to process interview booking.",
        ) from error
