from datetime import UTC, datetime, timedelta
from typing import Annotated

from fastapi import APIRouter, Cookie, HTTPException, Response, status
from sqlalchemy import select

from app.deps import SESSION_COOKIE, CurrentUser, Db
from app.models import Session as DbSession
from app.models import User
from app.schemas import LoginRequest, RegisterRequest, UserOut
from app.security import (
    SESSION_TTL_HOURS,
    hash_password,
    hash_token,
    new_session_token,
    verify_password,
)

router = APIRouter(prefix="/auth", tags=["auth"])


def _start_session(db: Db, user: User, response: Response) -> None:
    token = new_session_token()
    db.add(
        DbSession(
            user_id=user.id,
            token_hash=hash_token(token),
            expires_at=datetime.now(UTC) + timedelta(hours=SESSION_TTL_HOURS),
        )
    )
    db.commit()
    response.set_cookie(
        SESSION_COOKIE,
        token,
        httponly=True,
        samesite="lax",
        secure=False,  # local HTTP development only
        max_age=SESSION_TTL_HOURS * 3600,
        path="/",
    )


@router.post("/register", status_code=status.HTTP_201_CREATED, response_model=UserOut)
def register(payload: RegisterRequest, db: Db, response: Response) -> User:
    email = payload.email.lower()
    if db.scalar(select(User).where(User.email == email)) is not None:
        raise HTTPException(status_code=409, detail="Email already registered")

    user = User(email=email, password_hash=hash_password(payload.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    _start_session(db, user, response)
    return user


@router.post("/login", response_model=UserOut)
def login(payload: LoginRequest, db: Db, response: Response) -> User:
    user = db.scalar(select(User).where(User.email == payload.email.lower()))
    if user is None or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    if user.status != "active":
        raise HTTPException(status_code=403, detail="Account is not active")
    _start_session(db, user, response)
    return user


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(
    db: Db,
    response: Response,
    user: CurrentUser,
    platform_session: Annotated[str | None, Cookie(alias=SESSION_COOKIE)] = None,
) -> Response:
    if platform_session:
        row = db.scalar(
            select(DbSession).where(DbSession.token_hash == hash_token(platform_session))
        )
        if row is not None:
            db.delete(row)
            db.commit()
    response.delete_cookie(SESSION_COOKIE, path="/")
    response.status_code = status.HTTP_204_NO_CONTENT
    return response


@router.get("/me", response_model=UserOut)
def me(user: CurrentUser) -> User:
    return user
