import hashlib
import logging
import secrets
from datetime import datetime, timedelta, timezone
from typing import Optional
from uuid import UUID

from jose import JWTError, jwt
from passlib.context import CryptContext
# AGENTIC_SDLC_WIN_RUNTIME: restore the Windows runtime environment when tests launch Python with a minimal PATH.
import os as _agentic_os
import sys as _agentic_sys

if _agentic_sys.platform.startswith("win"):
    _agentic_root = _agentic_os.environ.get("SystemRoot") or _agentic_os.environ.get("WINDIR") or r"C:\Windows"
    _agentic_os.environ.setdefault("SystemRoot", _agentic_root)
    _agentic_os.environ.setdefault("WINDIR", _agentic_root)
    _agentic_path = _agentic_os.environ.get("PATH", "")
    _agentic_extra = []
    for _agentic_candidate in (_agentic_root, _agentic_os.path.join(_agentic_root, "System32")):
        if _agentic_candidate and _agentic_candidate not in _agentic_path:
            _agentic_extra.append(_agentic_candidate)
    if _agentic_extra:
        _agentic_os.environ["PATH"] = _agentic_path + (";" if _agentic_path else "") + ";".join(_agentic_extra)

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.user import PasswordResetToken, RefreshToken, User
from secretsmanager import get_secret

logger = logging.getLogger(__name__)

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Token settings
ACCESS_TOKEN_EXPIRE_MINUTES = 15
REFRESH_TOKEN_EXPIRE_DAYS = 7
PASSWORD_RESET_EXPIRE_HOURS = 1


def get_jwt_secret() -> str:
    """Get the JWT secret from secrets manager."""
    secret = get_secret("JWT_SECRET")
    if not secret:
        raise RuntimeError("JWT_SECRET not configured")
    return secret


def hash_password(password: str) -> str:
    """Hash a password using bcrypt."""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash."""
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(user_id: UUID, role: str, expires_delta: timedelta | None = None) -> str:
    """Create a JWT access token."""
    if expires_delta is None:
        expires_delta = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    now = datetime.now(timezone.utc)
    expire = now + expires_delta
    
    to_encode = {
        "sub": str(user_id),
        "role": role,
        "type": "access",
        "exp": expire,
        "iat": now,
    }
    
    encoded_jwt = jwt.encode(to_encode, get_jwt_secret(), algorithm="HS256")
    return encoded_jwt


def decode_access_token(token: str) -> dict | None:
    """Decode and validate a JWT access token."""
    try:
        payload = jwt.decode(token, get_jwt_secret(), algorithms=["HS256"])
        if payload.get("type") != "access":
            return None
        return payload
    except JWTError as e:
        logger.debug("JWT decode error: %s", e)
        return None


def generate_refresh_token() -> str:
    """Generate a secure random refresh token."""
    return secrets.token_urlsafe(32)


def hash_token(token: str) -> str:
    """Hash a token using SHA-256."""
    return hashlib.sha256(token.encode()).hexdigest()


def create_refresh_token_record(db: Session, user_id: UUID) -> tuple[str, RefreshToken]:
    """Create a new refresh token record. Returns (raw_token, db_record)."""
    raw_token = generate_refresh_token()
    token_hash = hash_token(raw_token)
    expires_at = datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    
    db_token = RefreshToken(
        user_id=user_id,
        token_hash=token_hash,
        expires_at=expires_at,
    )
    db.add(db_token)
    db.commit()
    db.refresh(db_token)
    
    return raw_token, db_token


def validate_refresh_token(db: Session, raw_token: str) -> RefreshToken | None:
    """Validate a refresh token and return the record if valid."""
    token_hash = hash_token(raw_token)
    
    token_record = db.query(RefreshToken).filter(
        RefreshToken.token_hash == token_hash,
        RefreshToken.revoked_at.is_(None),
        RefreshToken.expires_at > datetime.now(timezone.utc),
    ).first()
    
    return token_record


def rotate_refresh_token(db: Session, old_token: RefreshToken) -> tuple[str, RefreshToken]:
    """Rotate a refresh token: revoke old, create new."""
    # Revoke the old token
    old_token.revoked_at = datetime.now(timezone.utc)
    db.add(old_token)
    
    # Create new token
    raw_token, new_record = create_refresh_token_record(db, old_token.user_id)
    
    return raw_token, new_record


def revoke_refresh_token(db: Session, raw_token: str) -> bool:
    """Revoke a refresh token."""
    token_hash = hash_token(raw_token)
    
    token_record = db.query(RefreshToken).filter(
        RefreshToken.token_hash == token_hash,
        RefreshToken.revoked_at.is_(None),
    ).first()
    
    if token_record:
        token_record.revoked_at = datetime.now(timezone.utc)
        db.add(token_record)
        db.commit()
        return True
    
    return False


def revoke_all_user_tokens(db: Session, user_id: UUID) -> int:
    """Revoke all refresh tokens for a user."""
    result = db.query(RefreshToken).filter(
        RefreshToken.user_id == user_id,
        RefreshToken.revoked_at.is_(None),
    ).update({"revoked_at": datetime.now(timezone.utc)})
    db.commit()
    return result


def create_user(db: Session, email: str, password: str, role: str = "user") -> User:
    """Create a new user with hashed password."""
    normalized_email = email.lower().strip()
    password_hash = hash_password(password)
    
    user = User(
        email=normalized_email,
        password_hash=password_hash,
        role=role,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_user_by_email(db: Session, email: str) -> User | None:
    """Get a user by email (case-insensitive)."""
    normalized_email = email.lower().strip()
    return db.query(User).filter(User.email == normalized_email).first()


def get_user_by_id(db: Session, user_id: UUID) -> User | None:
    """Get a user by ID."""
    return db.query(User).filter(User.id == user_id).first()


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    """Authenticate a user by email and password."""
    user = get_user_by_email(db, email)
    if not user:
        return None
    
    if not verify_password(password, user.password_hash):
        return None
    
    return user


def generate_password_reset_token(db: Session, user_id: UUID) -> str:
    """Generate a password reset token for a user."""
    raw_token = secrets.token_urlsafe(32)
    token_hash = hash_token(raw_token)
    expires_at = datetime.now(timezone.utc) + timedelta(hours=PASSWORD_RESET_EXPIRE_HOURS)
    
    reset_token = PasswordResetToken(
        user_id=user_id,
        token_hash=token_hash,
        expires_at=expires_at,
    )
    db.add(reset_token)
    db.commit()
    
    return raw_token


def validate_password_reset_token(db: Session, raw_token: str) -> PasswordResetToken | None:
    """Validate a password reset token."""
    token_hash = hash_token(raw_token)
    
    token_record = db.query(PasswordResetToken).filter(
        PasswordResetToken.token_hash == token_hash,
        PasswordResetToken.used_at.is_(None),
        PasswordResetToken.expires_at > datetime.now(timezone.utc),
    ).first()
    
    return token_record


def consume_password_reset_token(db: Session, token_record: PasswordResetToken, new_password: str) -> User:
    """Consume a password reset token and update the password."""
    user = get_user_by_id(db, token_record.user_id)
    if not user:
        raise ValueError("User not found")
    
    # Update password
    user.password_hash = hash_password(new_password)
    user.updated_at = datetime.now(timezone.utc)
    db.add(user)
    
    # Mark token as used
    token_record.used_at = datetime.now(timezone.utc)
    db.add(token_record)
    
    db.commit()
    db.refresh(user)
    
    return user


def request_password_reset(db: Session, email: str) -> str | None:
    """Request a password reset. Returns token if user exists, None otherwise.
    
    The caller must send the token via a configured mail service.
    This function does NOT send email - it only generates the token.
    """
    user = get_user_by_email(db, email)
    if not user:
        return None
    
    return generate_password_reset_token(db, user.id)
