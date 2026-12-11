"""Unit tests that need no database."""

import app as hotelops


def test_health_returns_ok():
    client = hotelops.app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_ready_reports_database_down_when_unreachable():
    client = hotelops.app.test_client()
    response = client.get("/ready")
    assert response.status_code == 503
    assert response.get_json()["database"] == "down"


def test_booking_rejects_bad_dates():
    client = hotelops.app.test_client()
    response = client.post(
        "/bookings",
        json={"room_id": 1, "guest_name": "A", "check_in": "2026-05-10", "check_out": "2026-05-09"},
    )
    assert response.status_code == 400


def test_booking_rejects_missing_fields():
    client = hotelops.app.test_client()
    assert client.post("/bookings", json={"room_id": 1}).status_code == 400
