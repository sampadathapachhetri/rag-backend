
import json
from datetime import date

from pydantic import ValidationError
from sqlalchemy.orm import Session

from app.integrations.groq_client import groq_service
from app.integrations.redis_client import redis_service
from app.schemas.booking import BookingDetails, BookingResponse
from app.models.booking import Booking


class BookingService:
    """Extract, manage and save interview bookings."""

    def extract_booking_details(
        self,
        message: str,
    ) -> BookingDetails:
        """Extract structured booking information."""

        prompt = f"""
You are an interview booking assistant.

Extract booking information from the user's message.

Today's date is {date.today().isoformat()}.

Return ONLY a valid JSON object with these exact keys:
- name
- email
- interview_date
- interview_time

Rules:
1. Use null for missing information.
2. Never invent missing information.
3. Format interview_date as YYYY-MM-DD.
4. Format interview_time as HH:MM using 24-hour time.
5. Resolve relative dates using today's date when possible.
6. If a date or time is ambiguous, return null.
7. Return no Markdown or explanations.

User message:
{message}

JSON:
"""

        response = groq_service.generate_response(prompt)

        try:
            details = json.loads(response)
            return BookingDetails.model_validate(details)

        except (json.JSONDecodeError, ValidationError) as error:
            raise ValueError(
                "Could not extract valid booking information."
            ) from error

    def save_booking(
        self,
        details: BookingDetails,
        db: Session,
    ) -> Booking:
        """Save completed booking information to SQLite."""

        if not all([
            details.name,
            details.email,
            details.interview_date,
            details.interview_time,
        ]):
            raise ValueError("Booking information is incomplete.")

        booking = Booking(
            name=details.name,
            email=str(details.email),
            interview_date=details.interview_date.isoformat(),
            interview_time=details.interview_time.strftime("%H:%M"),
        )

        db.add(booking)
        db.commit()
        db.refresh(booking)

        return booking

    def process_booking_message(
        self,
        message: str,
        session_id: str,
        db: Session,
    ) -> BookingResponse:
        """Collect booking details across multiple messages."""

        previous_details = redis_service.get_pending_booking(
            session_id
        )

        new_details = self.extract_booking_details(message)

        updated_details = {
            **previous_details,
            **new_details.model_dump(
                mode="json",
                exclude_none=True,
            ),
        }

        details = BookingDetails.model_validate(updated_details)

        required_fields = [
            details.name,
            details.email,
            details.interview_date,
            details.interview_time,
        ]

        if not all(required_fields):
            redis_service.save_pending_booking(
                session_id,
                details.model_dump(
                    mode="json",
                    exclude_none=True,
                ),
            )

            return BookingResponse(
                message="Some booking details are missing. Please provide them.",
                booking=details,
            )

        booking = self.save_booking(details, db)

        redis_service.clear_pending_booking(session_id)

        return BookingResponse(
            message="Interview booking saved successfully.",
            booking_id=booking.id,
            booking=details,
        )


booking_service = BookingService()
