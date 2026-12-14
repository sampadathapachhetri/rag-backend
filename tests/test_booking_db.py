
from datetime import date, time

from app.db.database import SessionLocal
from app.models.booking import Booking
from app.schemas.booking import BookingDetails
from app.services.booking import booking_service


def test_save_booking():
    db = SessionLocal()

    try:
        details = BookingDetails(
            name="Alex Sharma",
            email="alex@example.com",
            interview_date=date(2026, 12, 20),
            interview_time=time(14, 0),
        )

        booking = booking_service.save_booking(
            details=details,
            db=db,
        )

        assert booking.id is not None
        assert booking.name == "Alex Sharma"
        assert booking.email == "alex@example.com"
        assert booking.interview_date == "2026-12-20"
        assert booking.interview_time == "14:00"

        print("\nSaved booking ID:", booking.id)

        db.delete(booking)
        db.commit()

    finally:
        db.close()
