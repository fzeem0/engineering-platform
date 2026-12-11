from fastapi.testclient import TestClient


def test_register_sets_session_cookie(client: TestClient) -> None:
    response = client.post(
        "/auth/register", json={"email": "a@example.com", "password": "correct-horse-9"}
    )
    assert response.status_code == 201
    assert response.json()["email"] == "a@example.com"
    assert "platform_session" in response.cookies

    me = client.get("/auth/me")
    assert me.status_code == 200
    assert me.json()["role"] == "learner"


def test_register_rejects_duplicate_and_short_password(client: TestClient) -> None:
    body = {"email": "dup@example.com", "password": "correct-horse-9"}
    assert client.post("/auth/register", json=body).status_code == 201
    assert client.post("/auth/register", json=body).status_code == 409
    assert (
        client.post(
            "/auth/register", json={"email": "b@example.com", "password": "short"}
        ).status_code
        == 422
    )


def test_login_rejects_wrong_password(client: TestClient) -> None:
    client.post("/auth/register", json={"email": "c@example.com", "password": "correct-horse-9"})
    client.post("/auth/logout")
    bad = client.post("/auth/login", json={"email": "c@example.com", "password": "wrong-pass-11"})
    assert bad.status_code == 401
    good = client.post(
        "/auth/login", json={"email": "c@example.com", "password": "correct-horse-9"}
    )
    assert good.status_code == 200


def test_catalog_is_public(client: TestClient) -> None:
    listing = client.get("/projects")
    assert listing.status_code == 200
    assert [p["slug"] for p in listing.json()] == ["hotelops"]
    detail = client.get("/projects/hotelops")
    assert detail.status_code == 200
    assert detail.json()["version"] == "1.0.0"
    assert client.get("/projects/nope").status_code == 404


def test_attempt_requires_sign_in(client: TestClient) -> None:
    assert client.post("/projects/hotelops/attempts").status_code == 401
    assert client.get("/attempts").status_code == 401


def test_start_attempt_is_idempotent_and_persisted(signed_in: TestClient) -> None:
    first = signed_in.post("/projects/hotelops/attempts")
    assert first.status_code == 201
    assert first.json()["created"] is True

    second = signed_in.post("/projects/hotelops/attempts")
    assert second.json()["attempt_id"] == first.json()["attempt_id"]
    assert second.json()["created"] is False

    mine = signed_in.get("/attempts")
    assert mine.status_code == 200
    rows = mine.json()
    assert len(rows) == 1
    assert rows[0]["project"] == "hotelops"
    assert rows[0]["state"] == "in_progress"


def test_logout_clears_session(signed_in: TestClient) -> None:
    assert signed_in.get("/auth/me").status_code == 200
    assert signed_in.post("/auth/logout").status_code == 204
    assert signed_in.get("/auth/me").status_code == 401
