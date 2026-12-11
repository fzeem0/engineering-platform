import hashlib

import httpx
import pytest
from fastapi.testclient import TestClient

from app import verifier
from app.redaction import redact


def _mock_client(responses: dict[str, httpx.Response]):
    transport = httpx.MockTransport(
        lambda request: responses.get(request.url.path, httpx.Response(404))
    )
    return lambda timeout: httpx.Client(transport=transport)


def test_validate_target_rejects_unsafe_urls() -> None:
    for bad in ("file:///etc/passwd", "http://169.254.169.254/latest/meta-data", "not-a-url"):
        with pytest.raises(verifier.TargetError):
            verifier.validate_target(bad)


def test_http_check_pass(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        verifier,
        "_new_client",
        _mock_client({"/health": httpx.Response(200, text="ok")}),
    )
    result = verifier.run_http_check(
        "c1",
        {"kind": "http", "request": {"path": "/health", "expect_status": 200}},
        "http://127.0.0.1:8081",
    )
    assert result.status == "pass"


def test_http_check_fail_on_status(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(verifier, "_new_client", _mock_client({"/health": httpx.Response(502)}))
    result = verifier.run_http_check(
        "c1",
        {"kind": "http", "request": {"path": "/health", "expect_status": 200}},
        "http://127.0.0.1:8081",
    )
    assert result.status == "fail"
    assert "502" in result.detail


def test_unimplemented_checks_are_skipped() -> None:
    results = verifier.run_checks([{"id": "c1", "implemented": False}], "http://127.0.0.1:8081")
    assert results[0].status == "skipped"


def test_redaction_removes_secrets() -> None:
    text = redact("password=hunter2\nAWS AKIAABCDEFGHIJKLMNOP\nend")
    assert "hunter2" not in text
    assert "AKIAABCDEFGHIJKLMNOP" not in text


def test_verify_requires_sign_in(client: TestClient) -> None:
    response = client.post(
        "/projects/hotelops/verify", json={"target_url": "http://127.0.0.1:8081"}
    )
    assert response.status_code == 401


def test_verify_rejects_file_scheme(signed_in: TestClient) -> None:
    response = signed_in.post(
        "/projects/hotelops/verify", json={"target_url": "file:///etc/passwd"}
    )
    assert response.status_code == 400


def test_verify_runs_checks_and_stores_results(
    signed_in: TestClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(
        verifier,
        "_new_client",
        _mock_client(
            {
                "/health": httpx.Response(200, text="ok"),
                "/": httpx.Response(200, headers={"server": "nginx/1.24"}),
            }
        ),
    )
    response = signed_in.post(
        "/projects/hotelops/verify", json={"target_url": "http://127.0.0.1:8081"}
    )
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["passed"] == 2
    assert body["failed"] == 0
    assert body["state"] == "verified"

    latest = signed_in.get("/projects/hotelops/results").json()
    assert latest["batch_id"] == body["batch_id"]
    statuses = {row["check_id"]: row["status"] for row in latest["results"]}
    assert statuses["hotelops.check.01"] == "pass"
    assert statuses["hotelops.check.02"] == "pass"
    assert statuses["hotelops.check.03"] == "skipped"


def test_evidence_is_stored_with_redacted_hash(signed_in: TestClient) -> None:
    text = "db password=hunter2 restored in 3s"
    response = signed_in.post(
        "/projects/hotelops/evidence",
        json={"title": "Restore output", "kind": "output", "content": text},
    )
    assert response.status_code == 201, response.text
    expected = hashlib.sha256(redact(text).encode()).hexdigest()
    assert response.json()["sha256"] == expected

    listed = signed_in.get("/projects/hotelops/evidence").json()
    assert [row["title"] for row in listed] == ["Restore output"]


def test_evidence_rejects_unknown_kind(signed_in: TestClient) -> None:
    response = signed_in.post(
        "/projects/hotelops/evidence",
        json={"title": "x", "kind": "video", "content": "y"},
    )
    assert response.status_code == 400
