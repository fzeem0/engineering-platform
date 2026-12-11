from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=10, max_length=128)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class UserOut(BaseModel):
    id: UUID
    email: str
    role: str

    model_config = {"from_attributes": True}


class ProjectOut(BaseModel):
    slug: str
    title: str
    description: str
    level: str
    version: str


class ProjectDetailOut(ProjectOut):
    spec: str
    prerequisites: str
    verifier_version: str


class AttemptOut(BaseModel):
    id: UUID
    project: str
    project_title: str
    version: str
    state: str
    started_at: datetime

    model_config = {"from_attributes": True}


class CheckOut(BaseModel):
    id: str
    description: str
    implemented: bool


class VerifyRequest(BaseModel):
    target_url: str = Field(min_length=8, max_length=500)


class CheckRunOut(BaseModel):
    check_id: str
    status: str
    detail: str
    duration_ms: int


class VerifyOut(BaseModel):
    attempt_id: UUID
    state: str
    batch_id: UUID
    target_url: str
    passed: int
    failed: int
    skipped: int
    results: list[CheckRunOut]


class ResultsOut(BaseModel):
    batch_id: UUID
    target_url: str
    ran_at: datetime
    results: list[CheckRunOut]


class EvidenceCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    kind: str = "note"
    content: str = Field(min_length=1, max_length=200_000)


class EvidenceOut(BaseModel):
    id: UUID
    title: str
    kind: str
    sha256: str
    size: int
    created_at: datetime
