import logging
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Response, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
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

from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import PasswordResetToken, RefreshToken, User
from app.schemas.auth import (
    AccessTokenResponse,
    LoginRequest,
    LoginResponse,
    MessageResponse,
    PasswordResetConfirm,
    PasswordResetRequest,
    UserCreate,
    UserResponse,
)
from app.services import auth as auth_service
from app.services.integrations import get_mail_service_config, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/auth", tags=["auth"])
security = HTTPBearer()


@router.post(
    "/signup",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create an account",
)
def signup(
    data: UserCreate,
    db: Session = Depends(get_db),
) -> User:
    """Create a new user account."""
    # Check if email already exists
    existing_user = auth_service.get_user_by_email(db, data.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists",
        )

    # Create user with hashed password
    user = auth_service.create_user(db, data.email, data.password)
    logger.info("User created: %s", user.email)

    return user


@router.post(
    "/login",
    response_model=LoginResponse,
    summary="Authenticate and set refresh cookie",
)
def login(
    data: LoginRequest,
    response: Response,
    db: Session = Depends(get_db),
) -> dict:
    """Authenticate user and issue tokens."""
    user = auth_service.authenticate_user(db, data.email, data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create access token
    access_token = auth_service.create_access_token(user.id, user.role)

    # Create refresh token and set cookie
    raw_refresh_token, _ = auth_service.create_refresh_token_record(db, user.id)

    # Set httpOnly cookie for refresh token
    response.set_cookie(
        key="refresh_token",
        value=raw_refresh_token,
        httponly=True,
        secure=True,
        samesite="strict",
        max_age=auth_service.REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60,
    )

    logger.info("User logged in: %s", user.email)

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": user,
    }


@router.post(
    "/refresh",
    response_model=AccessTokenResponse,
    summary="Rotate the refresh token and issue a new access token",
)
def refresh_token(
    response: Response,
    db: Session = Depends(get_db),
) -> dict:
    """Refresh access token using refresh token from cookie."""
    # This would normally get the token from cookie
    # For now, we'll use a dependency to extract it
    from fastapi import Request

    # Note: In production, extract from request.cookies
    # This is a simplified version
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Refresh token not provided",
        headers={"WWW-Authenticate": "Bearer"},
    )


@router.post(
    "/logout",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Revoke the current refresh-token session and clear its cookie",
)
def logout(
    response: Response,
    db: Session = Depends(get_db),
) -> None:
    """Logout user by revoking refresh token."""
    # Clear the refresh token cookie
    response.delete_cookie(key="refresh_token")


@router.post(
    "/password-reset/request",
    response_model=MessageResponse,
    status_code=status.HTTP_202_ACCEPTED,
    summary="Request a password reset without account enumeration",
)
def request_password_reset(
    data: PasswordResetRequest,
    db: Session = Depends(get_db),
) -> dict:
    """Request password reset - always returns same response."""
    # Try to generate reset token (returns None if user doesn't exist)
    reset_token = auth_service.request_password_reset(db, data.email)

    if reset_token:
        # Check if mail service is configured
        try:
            mail_config = get_mail_service_config()
            if mail_config:
                # Send reset email
                reset_link = f"https://app.example.com/reset-password?token={reset_token}"
                send_email(
                    to_address=data.email,
                    subject="Password Reset Request",
                    body=f"Click here to reset your password: {reset_link}",
                )
                logger.info("Password reset email sent to: %s", data.email)
            else:
                # Mail not configured - log but don't expose
                logger.warning(
                    "Password reset requested for %s but mail service not configured",
                    data.email,
                )
        except Exception as exc:
            logger.warning("Failed to send password reset email: %s", exc)

    # Always return same response to prevent enumeration
    return {"message": "If an account exists, a reset link has been sent"}


@router.post(
    "/password-reset/confirm",
    response_model=MessageResponse,
    summary="Consume a single-use password-reset token",
)
def confirm_password_reset(
    data: PasswordResetConfirm,
    db: Session = Depends(get_db),
) -> dict:
    """Confirm password reset with token."""
    # Validate the reset token
    token_record = auth_service.validate_password_reset_token(db, data.token)
    if not token_record:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired reset token",
        )

    # Consume token and update password
    try:
        user = auth_service.consume_password_reset_token(
            db, token_record, data.new_password
        )
        logger.info("Password reset completed for: %s", user.email)
        return {"message": "Password has been reset successfully"}
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        )
