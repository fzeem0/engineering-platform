"""Repeatable seed data: HotelOps project and its pinned version 1.0.0."""

import logging

from sqlalchemy import select

from app.config import settings
from app.db import SessionLocal
from app.logging import configure_logging
from app.models import Project, ProjectVersion

configure_logging(settings.log_level)
log = logging.getLogger("seed")

HOTELOPS = {
    "slug": "hotelops",
    "title": "HotelOps: Hotel Management Infrastructure",
    "description": "Deploy a hotel booking application with PostgreSQL, Nginx, TLS and backups.",
    "level": "foundation",
    "version": "1.0.0",
    "spec": "Deploy the supplied Flask application on a Linux VM you control.",
    "prerequisites": "Linux basics, SSH, Git, Docker Compose, DNS basics.",
    "repo_url": None,
    "verifier_version": "0.1.0",
}


def seed() -> None:
    with SessionLocal() as db:
        project = db.scalar(select(Project).where(Project.slug == HOTELOPS["slug"]))
        if project is None:
            project = Project(
                slug=HOTELOPS["slug"],
                title=HOTELOPS["title"],
                description=HOTELOPS["description"],
                level=HOTELOPS["level"],
            )
            db.add(project)
            db.flush()
            log.info("project created", extra={"slug": project.slug})

        exists = db.scalar(
            select(ProjectVersion).where(
                ProjectVersion.project_id == project.id,
                ProjectVersion.version == HOTELOPS["version"],
            )
        )
        if exists is None:
            db.add(
                ProjectVersion(
                    project_id=project.id,
                    version=HOTELOPS["version"],
                    spec=HOTELOPS["spec"],
                    prerequisites=HOTELOPS["prerequisites"],
                    repo_url=HOTELOPS["repo_url"],
                    verifier_version=HOTELOPS["verifier_version"],
                )
            )
            log.info("project version created", extra={"version": HOTELOPS["version"]})

        db.commit()
    log.info("seed finished")


if __name__ == "__main__":
    seed()
