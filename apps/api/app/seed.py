"""Repeatable seed data.

Reads the project specifications from SEED_PROJECTS_DIR (the repository
`projects/` folder mounted read-only). If that folder is missing, it falls back
to a single HotelOps row so the platform still starts.
"""

import json
import logging
import os
from pathlib import Path

from sqlalchemy import select

from app.config import settings
from app.db import SessionLocal
from app.logging import configure_logging
from app.models import Project, ProjectCheck, ProjectVersion

configure_logging(settings.log_level)
log = logging.getLogger("seed")

PROJECTS_DIR = Path(os.environ.get("SEED_PROJECTS_DIR", "/projects"))

FALLBACK = {
    "slug": "hotelops",
    "title": "HotelOps: Hotel Management Infrastructure",
    "description": "Deploy a hotel booking application with PostgreSQL, Nginx, TLS and backups.",
    "level": "foundation",
    "version": "1.0.0",
    "spec": "Deploy the supplied Flask application on a Linux VM you control.",
    "prerequisites": "Linux basics, SSH, Git, Docker Compose, DNS basics.",
    "verifier_version": "0.1.0",
    "checks": [],
}


def load_from_disk() -> list[dict]:
    """Read meta.json and verify/checks.json from every project folder."""
    if not PROJECTS_DIR.is_dir():
        return []
    projects = []
    for folder in sorted(PROJECTS_DIR.glob("[0-9][0-9]-*")):
        meta_path = folder / "meta.json"
        if not meta_path.is_file():
            continue
        meta = json.loads(meta_path.read_text())
        tech = meta.get("tech", [])
        description = f"{meta.get('track', 'project').capitalize()} project. Tools: " + ", ".join(
            tech[:6]
        )
        if len(tech) > 6:
            description += " and more."
        checks = []
        checks_path = folder / "verify" / "checks.json"
        if checks_path.is_file():
            checks = json.loads(checks_path.read_text()).get("checks", [])
        projects.append(
            {
                "slug": meta["slug"],
                "title": meta["title"],
                "description": description,
                "level": meta.get("level", "intermediate"),
                "version": "1.0.0",
                "spec": f"See projects/{folder.name}/README.md in the repository.",
                "prerequisites": "See the project README for prerequisites and tool versions.",
                "verifier_version": meta.get("verifier_version", "0.1.0"),
                "checks": checks,
            }
        )
    return projects


def upsert_project(db, data: dict) -> None:
    project = db.scalar(select(Project).where(Project.slug == data["slug"]))
    if project is None:
        project = Project(
            slug=data["slug"],
            title=data["title"],
            description=data["description"],
            level=data["level"],
        )
        db.add(project)
        db.flush()
        log.info("project created", extra={"slug": project.slug})
    else:
        project.title = data["title"]
        project.description = data["description"]
        project.level = data["level"]

    version = db.scalar(
        select(ProjectVersion).where(
            ProjectVersion.project_id == project.id,
            ProjectVersion.version == data["version"],
        )
    )
    if version is None:
        version = ProjectVersion(
            project_id=project.id,
            version=data["version"],
            spec=data["spec"],
            prerequisites=data["prerequisites"],
            verifier_version=data["verifier_version"],
        )
        db.add(version)
        db.flush()
        log.info("project version created", extra={"slug": project.slug})

    for index, check in enumerate(data.get("checks", []), start=1):
        check_id = check.get("id") or f"{data['slug']}.check.{index:02d}"
        row = db.scalar(
            select(ProjectCheck).where(
                ProjectCheck.project_version_id == version.id,
                ProjectCheck.check_id == check_id,
            )
        )
        if row is None:
            db.add(
                ProjectCheck(
                    project_version_id=version.id,
                    check_id=check_id,
                    description=check.get("description", ""),
                    implemented=bool(check.get("implemented", False)),
                    spec=check.get("spec"),
                )
            )
        else:
            row.description = check.get("description", "")
            row.implemented = bool(check.get("implemented", False))
            row.spec = check.get("spec")


def seed() -> None:
    projects = load_from_disk() or [FALLBACK]
    with SessionLocal() as db:
        for data in projects:
            upsert_project(db, data)
        db.commit()
    log.info("seed finished", extra={"projects": len(projects)})


if __name__ == "__main__":
    seed()
