"""Run acceptance checks, read results, store evidence."""

import hashlib
import uuid as uuid_lib

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app import verifier
from app.deps import CurrentUser, Db
from app.models import (
    CheckRun,
    Evidence,
    Project,
    ProjectAttempt,
    ProjectCheck,
    ProjectVersion,
)
from app.redaction import redact
from app.schemas import (
    CheckRunOut,
    EvidenceCreate,
    EvidenceOut,
    ResultsOut,
    VerifyOut,
    VerifyRequest,
)

router = APIRouter(prefix="/projects", tags=["verification"])

EVIDENCE_KINDS = {"note", "output", "log", "link"}


def _project_and_version(db: Db, slug: str) -> tuple[Project, ProjectVersion]:
    project = db.scalar(select(Project).where(Project.slug == slug))
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    version = db.scalar(
        select(ProjectVersion)
        .where(ProjectVersion.project_id == project.id)
        .order_by(ProjectVersion.created_at.desc())
        .limit(1)
    )
    if version is None:
        raise HTTPException(status_code=409, detail="Project has no published version")
    return project, version


def _attempt(db: Db, user, version: ProjectVersion) -> ProjectAttempt:
    attempt = db.scalar(
        select(ProjectAttempt).where(
            ProjectAttempt.user_id == user.id,
            ProjectAttempt.project_version_id == version.id,
        )
    )
    if attempt is None:
        attempt = ProjectAttempt(user_id=user.id, project_version_id=version.id)
        db.add(attempt)
        db.flush()
    return attempt


@router.post("/{slug}/verify", response_model=VerifyOut)
def verify_project(slug: str, payload: VerifyRequest, db: Db, user: CurrentUser) -> VerifyOut:
    """Run the runnable checks against the learner's own target URL."""
    _project, version = _project_and_version(db, slug)
    attempt = _attempt(db, user, version)

    try:
        target = verifier.validate_target(payload.target_url)
    except verifier.TargetError as exc:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    checks = db.scalars(
        select(ProjectCheck)
        .where(ProjectCheck.project_version_id == version.id)
        .order_by(ProjectCheck.check_id)
    ).all()
    definitions = [
        {
            "id": row.check_id,
            "description": row.description,
            "implemented": row.implemented,
            "spec": row.spec or {},
        }
        for row in checks
    ]

    results = verifier.run_checks(definitions, target)
    batch_id = uuid_lib.uuid4()
    for result in results:
        db.add(
            CheckRun(
                attempt_id=attempt.id,
                batch_id=batch_id,
                check_id=result.check_id,
                status=result.status,
                detail=result.detail,
                duration_ms=result.duration_ms,
                target_url=target,
            )
        )

    passed = sum(1 for r in results if r.status == "pass")
    failed = sum(1 for r in results if r.status == "fail")
    errors = sum(1 for r in results if r.status == "error")
    skipped = sum(1 for r in results if r.status == "skipped")

    if passed and not failed and not errors:
        attempt.state = "verified"
    elif failed or errors:
        attempt.state = "needs_work"
    db.commit()

    return VerifyOut(
        attempt_id=attempt.id,
        state=attempt.state,
        batch_id=batch_id,
        target_url=target,
        passed=passed,
        failed=failed + errors,
        skipped=skipped,
        results=[
            CheckRunOut(
                check_id=r.check_id, status=r.status, detail=r.detail, duration_ms=r.duration_ms
            )
            for r in results
        ],
    )


@router.get("/{slug}/results", response_model=ResultsOut | None)
def latest_results(slug: str, db: Db, user: CurrentUser) -> ResultsOut | None:
    """Results of the most recent verification batch for this learner."""
    _project, version = _project_and_version(db, slug)
    attempt = _attempt(db, user, version)

    batch_id = db.scalar(
        select(CheckRun.batch_id)
        .where(CheckRun.attempt_id == attempt.id)
        .order_by(CheckRun.created_at.desc())
        .limit(1)
    )
    if batch_id is None:
        return None

    rows = db.scalars(
        select(CheckRun)
        .where(CheckRun.attempt_id == attempt.id, CheckRun.batch_id == batch_id)
        .order_by(CheckRun.check_id)
    ).all()
    first = rows[0]
    return ResultsOut(
        batch_id=batch_id,
        target_url=first.target_url,
        ran_at=first.created_at,
        results=[
            CheckRunOut(
                check_id=row.check_id,
                status=row.status,
                detail=row.detail,
                duration_ms=row.duration_ms,
            )
            for row in rows
        ],
    )


@router.post("/{slug}/evidence", status_code=status.HTTP_201_CREATED, response_model=EvidenceOut)
def add_evidence(slug: str, payload: EvidenceCreate, db: Db, user: CurrentUser) -> EvidenceOut:
    _project, version = _project_and_version(db, slug)
    if payload.kind not in EVIDENCE_KINDS:
        raise HTTPException(status_code=400, detail=f"Kind must be one of {sorted(EVIDENCE_KINDS)}")
    attempt = _attempt(db, user, version)

    clean = redact(payload.content)
    row = Evidence(
        attempt_id=attempt.id,
        title=payload.title,
        kind=payload.kind,
        content=clean,
        sha256=hashlib.sha256(clean.encode()).hexdigest(),
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return _evidence_out(row)


@router.get("/{slug}/evidence", response_model=list[EvidenceOut])
def list_evidence(slug: str, db: Db, user: CurrentUser) -> list[EvidenceOut]:
    _project, version = _project_and_version(db, slug)
    attempt = _attempt(db, user, version)
    rows = db.scalars(
        select(Evidence)
        .where(Evidence.attempt_id == attempt.id)
        .order_by(Evidence.created_at.desc())
    ).all()
    return [_evidence_out(row) for row in rows]


def _evidence_out(row: Evidence) -> EvidenceOut:
    return EvidenceOut(
        id=row.id,
        title=row.title,
        kind=row.kind,
        sha256=row.sha256,
        size=len(row.content.encode()),
        created_at=row.created_at,
    )
