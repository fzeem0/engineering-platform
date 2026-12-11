from fastapi import APIRouter
from sqlalchemy import select

from app.deps import CurrentUser, Db
from app.models import Project, ProjectAttempt, ProjectVersion
from app.schemas import AttemptOut

router = APIRouter(prefix="/attempts", tags=["attempts"])


@router.get("", response_model=list[AttemptOut])
def my_attempts(db: Db, user: CurrentUser) -> list[AttemptOut]:
    rows = db.execute(
        select(ProjectAttempt, ProjectVersion, Project)
        .join(ProjectVersion, ProjectVersion.id == ProjectAttempt.project_version_id)
        .join(Project, Project.id == ProjectVersion.project_id)
        .where(ProjectAttempt.user_id == user.id)
        .order_by(ProjectAttempt.started_at.desc())
    ).all()

    return [
        AttemptOut(
            id=attempt.id,
            project=project.slug,
            project_title=project.title,
            version=version.version,
            state=attempt.state,
            started_at=attempt.started_at,
        )
        for attempt, version, project in rows
    ]
