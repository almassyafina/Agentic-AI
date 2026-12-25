from datetime import date, timedelta

from app.agent.guardrails import evaluate_booking_guardrail


def test_booking_more_than_seven_days_requires_approval():
    booking_date = (
        date.today() + timedelta(days=10)
    ).isoformat()

    need_hitl, reason = evaluate_booking_guardrail(
        {"nim": "2301001", "name": "Raka", "fine_amount": 0},
        start_hour=9,
        end_hour=11,
        booking_date=booking_date,
    )

    assert need_hitl is True
    assert "hari ke depan" in reason.lower()


def test_booking_tomorrow_does_not_require_approval():
    booking_date = (
        date.today() + timedelta(days=1)
    ).isoformat()

    need_hitl, reason = evaluate_booking_guardrail(
        {"nim": "2301001", "name": "Raka", "fine_amount": 0},
        start_hour=9,
        end_hour=11,
        booking_date=booking_date,
    )

    assert need_hitl is False