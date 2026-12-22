import uuid
from datetime import datetime, timedelta, timezone

import pytest
from fastapi.testclient import TestClient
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

from app.database import Base, get_engine
from app.main import app
from app.models.user import PasswordResetToken, RefreshToken, User
from app.services.auth import (
    authenticate_user,
    consume_password_reset_token,
    create_access_token,
    create_refresh_token_record,
    create_user,
    decode_access_token,
    generate_password_reset_token,
    get_user_by_email,
    hash_password,
    hash_token,
    request_password_reset,
    revoke_refresh_token,
    rotate_refresh_token,
    validate_password_reset_token,
    validate_refresh_token,
    verify_password,
)


@pytest.fixture(scope="module")
def test_engine():
    """Create test database engine."""
    engine = get_engine()
    Base.metadata.create_all(bind=engine)
    yield engine
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def db_session(test_engine):
    """Create a database session for each test."""
    from sqlalchemy.orm import sessionmaker
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def client():
    """Create a test client."""
    return TestClient(app)


@pytest.fixture
def test_user(db_session: Session) -> User:
    """Create a test user."""
    user = create_user(
        db_session,
        email="authtest@example.com",
        password="ValidPassword123!",
        role="user",
    )
    return user


class TestPasswordHashing:
    """Tests for password hashing - AC-1."""

    def test_password_is_hashed_not_stored_plaintext(self, db_session: Session):
        """AC-1: Signup stores a password hash and never stores plaintext."""
        plaintext = "SecurePassword123!"
        user = create_user(db_session, "hash@example.com", plaintext)
        
        # Password hash is stored
        assert user.password_hash is not None
        assert user.password_hash != ""
        
        # Plaintext is NOT stored
        assert user.password_hash != plaintext
        
        # Hash is bcrypt format
        assert user.password_hash.startswith("$2b$")

    def test_verify_password_works(self, db_session: Session):
        """Password verification works correctly."""
        plaintext = "AnotherPassword456!"
        hashed = hash_password(plaintext)
        
        assert verify_password(plaintext, hashed) is True
        assert verify_password("wrong_password", hashed) is False

    def test_user_response_never_contains_password(self, client: TestClient):
        """AC-1: User response never returns the submitted password."""
        response = client.post(
            "/auth/signup",
            json={
                "email": "no-password@example.com",
                "password": "NeverReturnedPassword123!",
            },
        )
        
        if response.status_code == 201:
            data = response.json()
            assert "password" not in data
            assert "password_hash" not in data
            assert "email" in data
            assert "id" in data


class TestSignup:
    """Tests for user signup."""

    def test_signup_creates_user(self, client: TestClient):
        """Signup creates a new user."""
        response = client.post(
            "/auth/signup",
            json={
                "email": "newuser@example.com",
                "password": "NewUserPassword123!",
            },
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["email"] == "newuser@example.com"
        assert "id" in data
        assert data["role"] == "user"

    def test_signup_rejects_duplicate_email(self, client: TestClient, test_user: User):
        """Signup rejects duplicate email with 409."""
        response = client.post(
            "/auth/signup",
            json={
                "email": test_user.email,
                "password": "AnotherPassword123!",
            },
        )
        
        assert response.status_code == 409

    def test_signup_validates_email_format(self, client: TestClient):
        """Signup validates email format."""
        response = client.post(
            "/auth/signup",
            json={
                "email": "not-an-email",
                "password": "ValidPassword123!",
            },
        )
        
        assert response.status_code == 422

    def test_signup_validates_password_length(self, client: TestClient):
        """Signup validates minimum password length."""
        response = client.post(
            "/auth/signup",
            json={
                "email": "shortpass@example.com",
                "password": "short",
            },
        )
        
        assert response.status_code == 422


class TestLogin:
    """Tests for user login - AC-2."""

    def test_login_returns_access_token(self, client: TestClient, test_user: User):
        """AC-2: Valid login returns a short-lived access token."""
        response = client.post(
            "/auth/login",
            json={
                "email": test_user.email,
                "password": "ValidPassword123!",
            },
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert "user" in data
        assert data["user"]["email"] == test_user.email

    def test_login_sets_refresh_token_cookie(self, client: TestClient, test_user: User):
        """AC-2: Login sets refresh token in httpOnly cookie."""
        response = client.post(
            "/auth/login",
            json={
                "email": test_user.email,
                "password": "ValidPassword123!",
            },
        )
        
        assert response.status_code == 200
        # Check for Set-Cookie header
        assert "set-cookie" in response.headers or "Set-Cookie" in response.headers

    def test_login_rejects_invalid_credentials(self, client: TestClient, test_user: User):
        """AC-2: Invalid credentials are rejected."""
        response = client.post(
            "/auth/login",
            json={
                "email": test_user.email,
                "password": "WrongPassword123!",
            },
        )
        
        assert response.status_code == 401

    def test_login_rejects_nonexistent_user(self, client: TestClient):
        """Login rejects nonexistent user."""
        response = client.post(
            "/auth/login",
            json={
                "email": "nonexistent@example.com",
                "password": "SomePassword123!",
            },
        )
        
        assert response.status_code == 401


class TestRefreshToken:
    """Tests for refresh token handling - AC-4, AC-5."""

    def test_refresh_token_hash_stored(self, db_session: Session, test_user: User):
        """AC-4: Database contains only SHA-256 hash of refresh token."""
        raw_token, token_record = create_refresh_token_record(db_session, test_user.id)
        
        # Raw token is returned
        assert raw_token is not None
        assert len(raw_token) > 32
        
        # Token record has hash, not raw token
        assert token_record.token_hash is not None
        assert token_record.token_hash != raw_token
        assert len(token_record.token_hash) == 64  # SHA-256 hex digest
        
        # Hash matches
        expected_hash = hash_token(raw_token)
        assert token_record.token_hash == expected_hash

    def test_refresh_token_rotation(self, db_session: Session, test_user: User):
        """AC-4: Successful refresh rotates the token."""
        raw_token, old_record = create_refresh_token_record(db_session, test_user.id)
        
        # Validate the token
        validated = validate_refresh_token(db_session, raw_token)
        assert validated is not None
        assert validated.id == old_record.id
        
        # Rotate the token
        new_raw_token, new_record = rotate_refresh_token(db_session, old_record)
        
        # New token is different
        assert new_raw_token != raw_token
        assert new_record.id != old_record.id
        
        # Old token is revoked
        db_session.refresh(old_record)
        assert old_record.revoked_at is not None

    def test_rotated_token_cannot_be_reused(self, db_session: Session, test_user: User):
        """AC-4: Prior token is invalidated after rotation."""
        raw_token, old_record = create_refresh_token_record(db_session, test_user.id)
        
        # Rotate
        rotate_refresh_token(db_session, old_record)
        
        # Try to validate old token
        validated = validate_refresh_token(db_session, raw_token)
        assert validated is None

    def test_logout_revokes_token(self, db_session: Session, test_user: User):
        """AC-5: Logout revokes the current refresh token."""
        raw_token, token_record = create_refresh_token_record(db_session, test_user.id)
        
        # Logout (revoke)
        from app.services.auth import revoke_refresh_token
        result = revoke_refresh_token(db_session, raw_token)
        assert result is True
        
        # Token is revoked
        db_session.refresh(token_record)
        assert token_record.revoked_at is not None

    def test_revoked_token_rejected(self, db_session: Session, test_user: User):
        """AC-5: Subsequent attempt to use revoked token is rejected."""
        raw_token, token_record = create_refresh_token_record(db_session, test_user.id)
        
        # Revoke
        revoke_refresh_token(db_session, raw_token)
        
        # Try to validate
        validated = validate_refresh_token(db_session, raw_token)
        assert validated is None


class TestPasswordReset:
    """Tests for password reset - AC-6, AC-7."""

    def test_reset_request_same_response_existing_user(self, client: TestClient, test_user: User):
        """AC-6: Password reset for existing account returns 202."""
        response = client.post(
            "/auth/password-reset/request",
            json={"email": test_user.email},
        )
        
        assert response.status_code == 202
        data = response.json()
        assert "message" in data

    def test_reset_request_same_response_nonexistent_user(self, client: TestClient):
        """AC-6: Password reset for nonexistent account returns same response."""
        response = client.post(
            "/auth/password-reset/request",
            json={"email": "nonexistent@example.com"},
        )
        
        assert response.status_code == 202
        data = response.json()
        assert "message" in data
        # Same message structure as existing user
        assert "reset" in data["message"].lower() or "account" in data["message"].lower()

    def test_reset_token_hash_stored(self, db_session: Session, test_user: User):
        """AC-7: Only token hash is stored."""
        raw_token = generate_password_reset_token(db_session, test_user.id)
        
        # Find the token record
        token_hash = hash_token(raw_token)
        token_record = (
            db_session.query(PasswordResetToken)
            .filter(PasswordResetToken.token_hash == token_hash)
            .first()
        )
        
        assert token_record is not None
        assert token_record.token_hash != raw_token
        assert len(token_record.token_hash) == 64

    def test_reset_token_single_use(self, db_session: Session, test_user: User):
        """AC-7: Reset token cannot be used twice."""
        raw_token = generate_password_reset_token(db_session, test_user.id)
        
        # First use - should succeed
        token_record = validate_password_reset_token(db_session, raw_token)
        assert token_record is not None
        
        # Consume token
        consume_password_reset_token(db_session, token_record, "NewPassword123!")
        
        # Second use - should fail
        token_record = validate_password_reset_token(db_session, raw_token)
        assert token_record is None

    def test_expired_reset_token_rejected(self, db_session: Session, test_user: User):
        """AC-7: Expired reset token cannot be used."""
        # Create token that's already expired
        from datetime import datetime, timezone
        import secrets
        
        raw_token = secrets.token_urlsafe(32)
        token_hash = hash_token(raw_token)
        
        expired_token = PasswordResetToken(
            user_id=test_user.id,
            token_hash=token_hash,
            expires_at=datetime.now(timezone.utc) - timedelta(hours=1),
        )
        db_session.add(expired_token)
        db_session.commit()
        
        # Should not validate
        validated = validate_password_reset_token(db_session, raw_token)
        assert validated is None


class TestJWTToken:
    """Tests for JWT access token handling."""

    def test_access_token_contains_user_id_and_role(self, test_user: User):
        """Access token contains correct claims."""
        token = create_access_token(test_user.id, test_user.role)
        payload = decode_access_token(token)
        
        assert payload is not None
        assert payload["sub"] == str(test_user.id)
        assert payload["role"] == test_user.role
        assert payload["type"] == "access"

    def test_access_token_expires(self, test_user: User):
        """Access token has expiration."""
        token = create_access_token(test_user.id, test_user.role)
        payload = decode_access_token(token)
        
        assert payload is not None
        assert "exp" in payload
        assert "iat" in payload

    def test_invalid_token_returns_none(self):
        """Invalid token returns None."""
        payload = decode_access_token("invalid_token_here")
        assert payload is None
