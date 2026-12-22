import uuid
from datetime import datetime, timezone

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
from app.models.presentation import PresentationJob
from app.models.user import User
from app.services.auth import create_access_token, create_user
from app.services.job_orchestrator import (
    create_job,
    get_job,
    get_user_jobs,
    set_clarification_questions,
    submit_clarification_answers,
    update_job_status,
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
        email="jobtest@example.com",
        password="TestPassword123!",
        role="user",
    )
    return user


@pytest.fixture
def admin_user(db_session: Session) -> User:
    """Create an admin user."""
    user = create_user(
        db_session,
        email="jobadmin@example.com",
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


class TestJobCreation:
    """Tests for job creation."""

    def test_create_job_success(self, client: TestClient, user_token: str):
        """Create job with valid brief returns 201."""
        brief_data = {
            "objective": "Create a sales pitch",
            "audience": "Enterprise executives",
            "topic": "Product launch",
            "intended_use": "Quarterly sales meeting",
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
        
        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        assert data["brief"]["objective"] == "Create a sales pitch"
        assert data["status"] == "queued"

    def test_create_job_with_duration(self, client: TestClient, user_token: str):
        """Create job with duration instead of slide count."""
        brief_data = {
            "objective": "Training presentation",
            "audience": "New hires",
            "topic": "Company overview",
            "intended_use": "Onboarding",
            "tone": "friendly",
            "language": "English",
            "aspect_ratio": "16:9",
            "output_format": "pptx",
            "duration_minutes": 30,
        }
        
        response = client.post(
            "/api/jobs",
            json=brief_data,
            headers={"Authorization": f"Bearer {user_token}"},
        )
        
        assert response.status_code == 201

    def test_create_job_requires_slide_count_or_duration(self, client: TestClient, user_token: str):
        """Job creation requires slide_count or duration_minutes."""
        brief_data = {
            "objective": "Test objective",
            "audience": "Test audience",
            "topic": "Test topic",
            "intended_use": "Test use",
            "tone": "professional",
            "language": "English",
            "aspect_ratio": "16:9",
            "output_format": "pptx",
        }
        
        response = client.post(
            "/api/jobs",
            json=brief_data,
            headers={"Authorization": f"Bearer {user_token}"},
        )
        
        assert response.status_code == 400

    def test_create_job_validates_required_fields(self, client: TestClient, user_token: str):
        """Job creation validates all required fields."""
        brief_data = {
            "objective": "Test",
        }
        
        response = client.post(
            "/api/jobs",
            json=brief_data,
            headers={"Authorization": f"Bearer {user_token}"},
        )
        
        assert response.status_code == 400

    def test_create_job_validates_aspect_ratio(self, client: TestClient, user_token: str):
        """Job creation validates aspect_ratio enum."""
        brief_data = {
            "objective": "Test",
            "audience": "Test",
            "topic": "Test",
            "intended_use": "Test",
            "tone": "professional",
            "language": "English",
            "aspect_ratio": "invalid",
            "output_format": "pptx",
            "slide_count": 10,
        }
        
        response = client.post(
            "/api/jobs",
            json=brief_data,
            headers={"Authorization": f"Bearer {user_token}"},
        )
        
        assert response.status_code in [400, 422]


class TestJobRetrieval:
    """Tests for job retrieval."""

    def test_get_job_by_id(self, client: TestClient, user_token: str, test_user: User, db_session: Session):
        """Get job by ID returns job details."""
        # Create job directly
        brief = {
            "objective": "Test",
            "audience": "Test",
            "topic": "Test",
            "intended_use": "Test",
            "tone": "professional",
            "language": "English",
            "aspect_ratio": "16:9",
            "output_format": "pptx",
            "slide_count": 5,
        }
        job = create_job(db_session, test_user.id, brief)
        
        response = client.get(
            f"/api/jobs/{job.id}",
            headers={"Authorization": f"Bearer {user_token}"},
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == str(job.id)
        assert data["brief"]["objective"] == "Test"

    def test_get_nonexistent_job_returns_404(self, client: TestClient, user_token: str):
        """Get nonexistent job returns 404."""
        fake_id = str(uuid.uuid4())
        
        response = client.get(
            f"/api/jobs/{fake_id}",
            headers={"Authorization": f"Bearer {user_token}"},
        )
        
        assert response.status_code == 404

    def test_cannot_access_other_user_job(self, client: TestClient, test_user: User, admin_user: User, db_session: Session):
        """Users cannot access jobs they don't own."""
        # Create job as test_user
        brief = {
            "objective": "Test",
            "audience": "Test",
            "topic": "Test",
            "intended_use": "Test",
            "tone": "professional",
            "language": "English",
            "aspect_ratio": "16:9",
            "output_format": "pptx",
            "slide_count": 5,
        }
        job = create_job(db_session, test_user.id, brief)
        
        # Try to access as admin_user
        admin_token = create_access_token(admin_user.id, admin_user.role)
        response = client.get(
            f"/api/jobs/{job.id}",
            headers={"Authorization": f"Bearer {admin_token}"},
        )
        
        assert response.status_code == 404


class TestJobStatus:
    """Tests for job status transitions."""

    def test_job_initial_status_is_queued(self, test_user: User, db_session: Session):
        """New jobs start with status 'queued'."""
        brief = {"objective": "Test", "audience": "Test", "topic": "Test", "intended_use": "Test", "tone": "professional", "language": "English", "aspect_ratio": "16:9", "output_format": "pptx", "slide_count": 5}
        job = create_job(db_session, test_user.id, brief)
        
        assert job.status == "queued"
        assert job.current_stage == "brief_validation"

    def test_update_job_status(self, test_user: User, db_session: Session):
        """Job status can be updated."""
        brief = {"objective": "Test", "audience": "Test", "topic": "Test", "intended_use": "Test", "tone": "professional", "language": "English", "aspect_ratio": "16:9", "output_format": "pptx", "slide_count": 5}
        job = create_job(db_session, test_user.id, brief)
        
        updated = update_job_status(db_session, job, "processing", "source_upload")
        
        assert updated.status == "processing"
        assert updated.current_stage == "source_upload"

    def test_invalid_status_rejected(self, test_user: User, db_session: Session):
        """Invalid status raises error."""
        brief = {"objective": "Test", "audience": "Test", "topic": "Test", "intended_use": "Test", "tone": "professional", "language": "English", "aspect_ratio": "16:9", "output_format": "pptx", "slide_count": 5}
        job = create_job(db_session, test_user.id, brief)
        
        with pytest.raises(ValueError):
            update_job_status(db_session, job, "invalid_status")


class TestClarificationQuestions:
    """Tests for clarification question handling."""

    def test_set_clarification_questions(self, test_user: User, db_session: Session):
        """Clarification questions can be set."""
        brief = {"objective": "Test", "audience": "Test", "topic": "Test", "intended_use": "Test", "tone": "professional", "language": "English", "aspect_ratio": "16:9", "output_format": "pptx", "slide_count": 5}
        job = create_job(db_session, test_user.id, brief)
        
        questions = [
            {"id": "q1", "question": "What is the main message?"},
            {"id": "q2", "question": "Who is the target audience?"},
        ]
        
        updated = set_clarification_questions(db_session, job, questions)
        
        assert updated.status == "clarification_required"
        assert len(updated.clarification_questions) == 2

    def test_submit_clarification_answers(self, test_user: User, db_session: Session):
        """Clarification answers can be submitted."""
        brief = {"objective": "Test", "audience": "Test", "topic": "Test", "intended_use": "Test", "tone": "professional", "language": "English", "aspect_ratio": "16:9", "output_format": "pptx", "slide_count": 5}
        job = create_job(db_session, test_user.id, brief)
        set_clarification_questions(db_session, job, [{"id": "q1", "question": "Test?"}])
        
        answers = {"q1": "This is the answer"}
        updated = submit_clarification_answers(db_session, job, answers, proceed=True)
        
        assert updated.status == "queued"
        assert updated.checkpoint.get("clarification_answers") == answers

    def test_clarification_endpoint(self, client: TestClient, user_token: str, test_user: User, db_session: Session):
        """Clarification endpoint accepts answers."""
        brief = {"objective": "Test", "audience": "Test", "topic": "Test", "intended_use": "Test", "tone": "professional", "language": "English", "aspect_ratio": "16:9", "output_format": "pptx", "slide_count": 5}
        job = create_job(db_session, test_user.id, brief)
        set_clarification_questions(db_session, job, [{"id": "q1", "question": "Test?"}])
        
        response = client.post(
            f"/api/jobs/{job.id}/clarifications",
            headers={"Authorization": f"Bearer {user_token}"},
            json={
                "answers": {"q1": "Answer"},
                "proceed": True,
            },
        )
        
        assert response.status_code == 200


class TestJobOwnership:
    """Tests for job ownership isolation."""

    def test_user_can_only_see_own_jobs(self, test_user: User, admin_user: User, db_session: Session):
        """Users can only retrieve their own jobs."""
        # Create jobs for both users
        brief = {"objective": "Test", "audience": "Test", "topic": "Test", "intended_use": "Test", "tone": "professional", "language": "English", "aspect_ratio": "16:9", "output_format": "pptx", "slide_count": 5}
        job1 = create_job(db_session, test_user.id, brief)
        job2 = create_job(db_session, admin_user.id, brief)
        
        # Get jobs for test_user
        user_jobs = get_user_jobs(db_session, test_user.id)
        
        assert len(user_jobs) >= 1
        job_ids = [str(j.id) for j in user_jobs]
        assert str(job1.id) in job_ids
        assert str(job2.id) not in job_ids

    def test_job_belongs_to_creator(self, test_user: User, db_session: Session):
        """Job user_id matches creator."""
        brief = {"objective": "Test", "audience": "Test", "topic": "Test", "intended_use": "Test", "tone": "professional", "language": "English", "aspect_ratio": "16:9", "output_format": "pptx", "slide_count": 5}
        job = create_job(db_session, test_user.id, brief)
        
        assert job.user_id == test_user.id
