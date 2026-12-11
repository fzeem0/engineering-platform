import json

from fastapi.testclient import TestClient

from app import seed


def test_checks_endpoint_lists_acceptance_checks(client: TestClient) -> None:
    response = client.get("/projects/hotelops/checks")
    assert response.status_code == 200
    rows = response.json()
    assert [row["id"] for row in rows] == [
        "hotelops.check.01",
        "hotelops.check.02",
        "hotelops.check.03",
    ]
    assert rows[0]["implemented"] is True
    assert rows[2]["implemented"] is False


def test_checks_endpoint_404_for_unknown_project(client: TestClient) -> None:
    assert client.get("/projects/nope/checks").status_code == 404


def test_seed_loader_reads_meta_and_checks(tmp_path, monkeypatch) -> None:
    folder = tmp_path / "01-demo"
    (folder / "verify").mkdir(parents=True)
    (folder / "meta.json").write_text(
        json.dumps(
            {
                "slug": "demo",
                "title": "Demo Project",
                "track": "core",
                "level": "foundation",
                "tech": ["Linux", "Docker"],
                "verifier_version": "0.1.0",
            }
        )
    )
    (folder / "verify" / "checks.json").write_text(
        json.dumps(
            {"checks": [{"id": "demo.check.01", "description": "Health", "implemented": False}]}
        )
    )
    monkeypatch.setattr(seed, "PROJECTS_DIR", tmp_path)

    loaded = seed.load_from_disk()
    assert len(loaded) == 1
    assert loaded[0]["slug"] == "demo"
    assert loaded[0]["checks"][0]["id"] == "demo.check.01"
