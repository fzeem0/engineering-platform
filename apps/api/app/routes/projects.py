from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app.deps import CurrentUser, Db
from app.models import Project, ProjectAttempt, ProjectCheck, ProjectVersion
from app.schemas import CheckOut, ProjectDetailOut, ProjectOut

router = APIRouter(prefix="/projects", tags=["projects"])


def _latest_version(db: Db, project: Project) -> ProjectVersion | None:
    return db.scalar(
        select(ProjectVersion)
        .where(ProjectVersion.project_id == project.id)
        .order_by(ProjectVersion.created_at.desc())
        .limit(1)
    )


@router.get("", response_model=list[ProjectOut])
def list_projects(db: Db) -> list[ProjectOut]:
    projects = db.scalars(
        select(Project).where(Project.status == "published").order_by(Project.title)
    ).all()
    out: list[ProjectOut] = []
    for project in projects:
        version = _latest_version(db, project)
        out.append(
            ProjectOut(
                slug=project.slug,
                title=project.title,
                description=project.description,
                level=project.level,
                version=version.version if version else "unpublished",
            )
        )
    return out


@router.get("/{slug}", response_model=ProjectDetailOut)
def get_project(slug: str, db: Db) -> ProjectDetailOut:
    project = db.scalar(select(Project).where(Project.slug == slug))
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    version = _latest_version(db, project)
    if version is None:
        raise HTTPException(status_code=409, detail="Project has no published version")
    return ProjectDetailOut(
        slug=project.slug,
        title=project.title,
        description=project.description,
        level=project.level,
        version=version.version,
        spec=version.spec,
        prerequisites=version.prerequisites,
        verifier_version=version.verifier_version,
    )


@router.post("/{slug}/attempts", status_code=status.HTTP_201_CREATED, response_model=dict)
def start_attempt(slug: str, db: Db, user: CurrentUser) -> dict:
    project = db.scalar(select(Project).where(Project.slug == slug))
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    version = _latest_version(db, project)
    if version is None:
        raise HTTPException(status_code=409, detail="Project has no published version")

    existing = db.scalar(
        select(ProjectAttempt).where(
            ProjectAttempt.user_id == user.id,
            ProjectAttempt.project_version_id == version.id,
        )
    )
    if existing is not None:
        return {"attempt_id": str(existing.id), "state": existing.state, "created": False}

    attempt = ProjectAttempt(user_id=user.id, project_version_id=version.id)
    db.add(attempt)
    db.commit()
    db.refresh(attempt)
    return {"attempt_id": str(attempt.id), "state": attempt.state, "created": True}


@router.get("/{slug}/checks", response_model=list[CheckOut])
def project_checks(slug: str, db: Db) -> list[CheckOut]:
    """Acceptance checks for the latest version of a project."""
    project = db.scalar(select(Project).where(Project.slug == slug))
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    version = _latest_version(db, project)
    if version is None:
        raise HTTPException(status_code=409, detail="Project has no published version")

    rows = db.scalars(
        select(ProjectCheck)
        .where(ProjectCheck.project_version_id == version.id)
        .order_by(ProjectCheck.check_id)
    ).all()
    return [
        CheckOut(id=row.check_id, description=row.description, implemented=row.implemented)
        for row in rows
    ]
