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
