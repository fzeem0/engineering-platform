"""Password hashing and session tokens. Never invent password crypto."""

import hashlib
import secrets

from argon2 import PasswordHasher

_hasher = PasswordHasher()
SESSION_TTL_HOURS = 12


def hash_password(password: str) -> str:
    return _hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return _hasher.verify(password_hash, password)
    except Exception:  # noqa: BLE001
        return False


def new_session_token() -> str:
    return secrets.token_urlsafe(32)


def hash_token(token: str) -> str:
    """Store only a hash of the cookie value, never the token itself."""
    return hashlib.sha256(token.encode()).hexdigest()
