from fastapi.testclient import TestClient

from app.main import app


class BrokenSession:
    def execute(self, *_args, **_kwargs):
        raise RuntimeError("database unreachable")


def test_health_needs_no_database() -> None:
    with TestClient(app) as client:
        response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_ready_reports_database_down() -> None:
    from app.db import get_db

    app.dependency_overrides[get_db] = lambda: BrokenSession()
    try:
        with TestClient(app) as client:
            response = client.get("/ready")
    finally:
        app.dependency_overrides.clear()
    assert response.status_code == 503
    assert response.json() == {"status": "unavailable", "database": "down"}
