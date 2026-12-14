
from app.services.booking import booking_service

def test_booking_extraction():
    message = (
        "My name is Alex Sharma. "
        "My email is alex@example.com. "
        "I want an interview on December 20, 2026, "
        "at 2 PM."
    )

    result = booking_service.extract_booking_details(message)

    assert result.name == "Alex Sharma"
    assert result.email == "alex@example.com"
    assert result.interview_date is not None
    assert result.interview_date.isoformat() == "2026-12-20"
    assert result.interview_time is not None
    assert result.interview_time.strftime("%H:%M") == "14:00"

    print("\nExtracted booking:", result.model_dump())

def test_missing_booking_details():
    message = "I want to book an interview. My name is Alex."

    result = booking_service.extract_booking_details(message)

    assert result.name == "Alex"
    assert result.email is None
    assert result.interview_date is None
    assert result.interview_time is None