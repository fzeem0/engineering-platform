from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.db import Base, get_db
from app.main import app
from app.models import Project, ProjectCheck, ProjectVersion


@pytest.fixture()
def client(tmp_path) -> Iterator[TestClient]:
    engine = create_engine(f"sqlite+pysqlite:///{tmp_path}/test.db")
    Base.metadata.create_all(engine)
    TestingSession = sessionmaker(bind=engine, expire_on_commit=False, autoflush=False)

    def override_get_db() -> Iterator[Session]:
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    with TestingSession() as db:
        project = Project(
            slug="hotelops",
            title="HotelOps: Hotel Management Infrastructure",
            description="Deploy a hotel booking application.",
            level="foundation",
        )
        db.add(project)
        db.flush()
        version = ProjectVersion(
            project_id=project.id,
            version="1.0.0",
            spec="Deploy the supplied Flask application on a Linux VM.",
            prerequisites="Linux, SSH, Git, Docker Compose.",
            verifier_version="0.1.0",
        )
        db.add(version)
        db.flush()
        db.add(
            ProjectCheck(
                project_version_id=version.id,
                check_id="hotelops.check.01",
                description="App health endpoint",
                implemented=True,
                spec={
                    "kind": "http",
                    "request": {
                        "path": "/health",
                        "expect_status": 200,
                        "expect_body_contains": "ok",
                    },
                },
            )
        )
        db.add(
            ProjectCheck(
                project_version_id=version.id,
                check_id="hotelops.check.02",
                description="Nginx upstream response",
                implemented=True,
                spec={
                    "kind": "http",
                    "request": {
                        "path": "/",
                        "expect_status": 200,
                        "expect_header": {"server": "nginx"},
                    },
                },
            )
        )
        db.add(
            ProjectCheck(
                project_version_id=version.id,
                check_id="hotelops.check.03",
                description="Backup restore",
                implemented=False,
            )
        )
        db.commit()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture()
def signed_in(client: TestClient) -> TestClient:
    response = client.post(
        "/auth/register", json={"email": "learner@example.com", "password": "correct-horse-9"}
    )
    assert response.status_code == 201, response.text
    return client
