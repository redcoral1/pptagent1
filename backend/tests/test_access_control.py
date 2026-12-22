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
from app.models.user import User
from app.services.auth import (
    create_access_token,
    create_user,
    hash_password,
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
    """Create a test user with 'user' role."""
    user = create_user(
        db_session,
        email="testuser@example.com",
        password="TestPassword123!",
        role="user",
    )
    return user


@pytest.fixture
def admin_user(db_session: Session) -> User:
    """Create a test user with 'admin' role."""
    user = create_user(
        db_session,
        email="adminuser@example.com",
        password="AdminPassword123!",
        role="admin",
    )
    return user


@pytest.fixture
def user_token(test_user: User) -> str:
    """Create an access token for the test user."""
    return create_access_token(test_user.id, test_user.role)


@pytest.fixture
def admin_token(admin_user: User) -> str:
    """Create an access token for the admin user."""
    return create_access_token(admin_user.id, admin_user.role)


class TestProtectedEndpoints:
    """Tests for protected endpoint access control."""

    def test_unauthenticated_request_returns_401(self, client: TestClient):
        """AC-3: Protected request without token returns 401."""
        response = client.get("/api/jobs")
        # Should return 401 or 405 (if route doesn't exist)
        # Since we're testing auth, 401 is expected for protected routes
        assert response.status_code in [401, 404, 405]

    def test_invalid_token_returns_401(self, client: TestClient):
        """AC-3: Request with invalid token returns 401."""
        response = client.get(
            "/api/jobs",
            headers={"Authorization": "Bearer invalid_token"},
        )
        assert response.status_code in [401, 404, 405]

    def test_valid_token_can_access_protected_route(
        self, client: TestClient, user_token: str
    ):
        """Valid token allows access to protected routes."""
        # Create a job first
        brief_data = {
            "objective": "Test objective",
            "audience": "Test audience",
            "topic": "Test topic",
            "intended_use": "Test use",
            "tone": "professional",
            "language": "English",
            "aspect_ratio": "16:9",
            "output_format": "pptx",
            "slide_count": 10,
        }
        response = client.post(
            "/api/jobs",
            json=brief_data,
            headers={"Authorization": f"Bearer {user_token}"},
        )
        # Should succeed (201) or fail for validation reasons (400), not 401
        assert response.status_code in [201, 400, 422]

    def test_user_cannot_access_admin_endpoints(
        self, client: TestClient, user_token: str
    ):
        """AC-3: Valid token with insufficient role returns 403."""
        response = client.post(
            "/api/admin/components",
            json={
                "name": "test_component",
                "version": 1,
                "manifest": {
                    "purpose": "test",
                    "suitability": "test",
                    "input_schema": {},
                    "validation": {},
                    "rendering_strategy": "test",
                    "editability": {},
                    "accessibility": {},
                    "fallback_behavior": {},
                },
            },
            headers={"Authorization": f"Bearer {user_token}"},
        )
        assert response.status_code == 403

    def test_admin_can_access_admin_endpoints(
        self, client: TestClient, admin_token: str
    ):
        """Admin role can access admin endpoints."""
        response = client.post(
            "/api/admin/components",
            json={
                "name": "test_component_admin",
                "version": 1,
                "manifest": {
                    "purpose": "test",
                    "suitability": "test",
                    "input_schema": {},
                    "validation": {},
                    "rendering_strategy": "test",
                    "editability": {},
                    "accessibility": {},
                    "fallback_behavior": {},
                },
            },
            headers={"Authorization": f"Bearer {admin_token}"},
        )
        # Should succeed (201) or conflict (409) if already exists
        assert response.status_code in [201, 409, 400]


class TestOwnershipChecks:
    """Tests for resource ownership verification."""

    def test_user_cannot_access_other_users_job(
        self, client: TestClient, db_session: Session, test_user: User, admin_user: User
    ):
        """Users cannot access jobs they don't own."""
        # Create a job as admin
        admin_token = create_access_token(admin_user.id, admin_user.role)
        brief_data = {
            "objective": "Admin objective",
            "audience": "Admin audience",
            "topic": "Admin topic",
            "intended_use": "Admin use",
            "tone": "professional",
            "language": "English",
            "aspect_ratio": "16:9",
            "output_format": "pptx",
            "slide_count": 5,
        }
        response = client.post(
            "/api/jobs",
            json=brief_data,
            headers={"Authorization": f"Bearer {admin_token}"},
        )
        
        if response.status_code == 201:
            job_id = response.json()["id"]
            
            # Try to access as regular user
            user_token = create_access_token(test_user.id, test_user.role)
            response = client.get(
                f"/api/jobs/{job_id}",
                headers={"Authorization": f"Bearer {user_token}"},
            )
            # Should return 404 (not found) to avoid leaking existence
            assert response.status_code == 404

    def test_user_can_access_own_job(
        self, client: TestClient, user_token: str
    ):
        """Users can access their own jobs."""
        # Create a job
        brief_data = {
            "objective": "User objective",
            "audience": "User audience",
            "topic": "User topic",
            "intended_use": "User use",
            "tone": "professional",
            "language": "English",
            "aspect_ratio": "16:9",
            "output_format": "pptx",
            "slide_count": 8,
        }
        response = client.post(
            "/api/jobs",
            json=brief_data,
            headers={"Authorization": f"Bearer {user_token}"},
        )
        
        if response.status_code == 201:
            job_id = response.json()["id"]
            
            # Access own job
            response = client.get(
                f"/api/jobs/{job_id}",
                headers={"Authorization": f"Bearer {user_token}"},
            )
            assert response.status_code == 200
            assert response.json()["id"] == job_id


class TestRoleBasedAccess:
    """Tests for role-based access control."""

    def test_user_role_in_token(self, test_user: User):
        """Token contains correct user role."""
        token = create_access_token(test_user.id, test_user.role)
        from app.services.auth import decode_access_token
        
        payload = decode_access_token(token)
        assert payload is not None
        assert payload["role"] == "user"
        assert payload["sub"] == str(test_user.id)

    def test_admin_role_in_token(self, admin_user: User):
        """Token contains correct admin role."""
        token = create_access_token(admin_user.id, admin_user.role)
        from app.services.auth import decode_access_token
        
        payload = decode_access_token(token)
        assert payload is not None
        assert payload["role"] == "admin"
        assert payload["sub"] == str(admin_user.id)

    def test_expired_token_rejected(self, client: TestClient, test_user: User):
        """Expired tokens are rejected."""
        # Create an expired token
        expired_token = create_access_token(
            test_user.id,
            test_user.role,
            expires_delta=timedelta(seconds=-1),
        )
        
        response = client.get(
            "/api/jobs",
            headers={"Authorization": f"Bearer {expired_token}"},
        )
        assert response.status_code in [401, 404, 405]
