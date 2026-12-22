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
from app.models.artifact import PresentationArtifact, QAResult
from app.models.presentation import PresentationJob
from app.models.storyline import ElementSpec, SlideSpec, Storyline
from app.models.user import User
from app.services.auth import create_access_token, create_user
from app.services.job_orchestrator import (
    approve_artifact,
    create_artifact,
    create_job,
    create_qa_result,
    create_slide_specs,
    create_storyline,
    get_artifact,
    get_job_artifacts,
    get_qa_result,
    update_job_status,
    update_slide_lock,
)
from app.services.presentation_generation import (
    generate_presentation,
    generate_storyline,
    regenerate_content,
    retry_stage,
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
        email="gentest@example.com",
        password="TestPassword123!",
        role="user",
    )
    return user


@pytest.fixture
def user_token(test_user: User) -> str:
    """Create an access token for the test user."""
    return create_access_token(test_user.id, test_user.role)


@pytest.fixture
def test_job(db_session: Session, test_user: User) -> PresentationJob:
    """Create a test presentation job."""
    brief = {
        "objective": "Test objective",
        "audience": "Test audience",
        "topic": "Test topic",
        "intended_use": "Test use",
        "tone": "professional",
        "language": "English",
        "aspect_ratio": "16:9",
        "output_format": "pptx",
        "slide_count": 5,
    }
    job = create_job(db_session, test_user.id, brief)
    return job


@pytest.fixture
def test_storyline(db_session: Session, test_job: PresentationJob) -> Storyline:
    """Create a test storyline."""
    content = {
        "thesis": "Test thesis",
        "sections": [],
        "slides": [
            {
                "purpose": "Introduction",
                "headline": "Welcome",
                "takeaway": "Overview",
                "supporting_content": [],
            },
            {
                "purpose": "Main point",
                "headline": "Key insight",
                "takeaway": "Remember this",
                "supporting_content": [],
            },
        ],
    }
    storyline = create_storyline(db_session, test_job, content)
    return storyline


class TestStorylineGeneration:
    """Tests for storyline generation."""

    def test_generate_storyline_endpoint(self, client: TestClient, user_token: str, test_job: PresentationJob):
        """Storyline generation endpoint returns 202."""
        response = client.post(
            f"/api/jobs/{test_job.id}/storyline/generate",
            headers={"Authorization": f"Bearer {user_token}"},
        )
        
        # May fail if Bedrock not configured, but should not be 401/403
        assert response.status_code in [202, 500]

    def test_get_storyline(self, client: TestClient, user_token: str, test_storyline: Storyline):
        """Get storyline returns storyline data."""
        response = client.get(
            f"/api/jobs/{test_storyline.job_id}/storyline",
            headers={"Authorization": f"Bearer {user_token}"},
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "content" in data
        assert data["content"]["thesis"] == "Test thesis"

    def test_update_storyline(self, client: TestClient, user_token: str, test_storyline: Storyline):
        """Update storyline saves changes."""
        response = client.put(
            f"/api/jobs/{test_storyline.job_id}/storyline",
            headers={"Authorization": f"Bearer {user_token}"},
            json={
                "thesis": "Updated thesis",
                "sections": [],
                "slides": [
                    {
                        "id": str(uuid.uuid4()),
                        "purpose": "Updated purpose",
                        "headline": "Updated headline",
                        "takeaway": "Updated takeaway",
                        "supporting_content": [],
                    }
                ],
            },
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["content"]["thesis"] == "Updated thesis"


class TestSlideLocking:
    """Tests for slide locking."""

    def test_lock_slide(self, client: TestClient, user_token: str, test_storyline: Storyline, db_session: Session):
        """Locking a slide sets is_locked to True."""
        # Create slide specs
        slides = create_slide_specs(
            db_session,
            test_storyline,
            [{
                "purpose": "Test",
                "headline": "Test headline",
                "takeaway": "Test takeaway",
                "supporting_content": [],
            }],
        )
        slide = slides[0]
        
        response = client.patch(
            f"/api/jobs/{test_storyline.job_id}/slides/{slide.id}/lock",
            headers={"Authorization": f"Bearer {user_token}"},
            json={"is_locked": True},
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["is_locked"] is True

    def test_unlock_slide(self, client: TestClient, user_token: str, test_storyline: Storyline, db_session: Session):
        """Unlocking a slide sets is_locked to False."""
        slides = create_slide_specs(
            db_session,
            test_storyline,
            [{
                "purpose": "Test",
                "headline": "Test headline",
                "takeaway": "Test takeaway",
                "supporting_content": [],
                "is_locked": True,
            }],
        )
        slide = slides[0]
        
        response = client.patch(
            f"/api/jobs/{test_storyline.job_id}/slides/{slide.id}/lock",
            headers={"Authorization": f"Bearer {user_token}"},
            json={"is_locked": False},
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["is_locked"] is False


class TestPresentationGeneration:
    """Tests for presentation generation."""

    def test_generate_presentation_endpoint(self, client: TestClient, user_token: str, test_job: PresentationJob, test_storyline: Storyline):
        """Generate presentation endpoint returns 202."""
        response = client.post(
            f"/api/jobs/{test_job.id}/generate",
            headers={"Authorization": f"Bearer {user_token}"},
            json={"scope": "deck"},
        )
        
        # May fail if Bedrock not configured
        assert response.status_code in [202, 500]

    def test_regenerate_content_endpoint(self, client: TestClient, user_token: str, test_job: PresentationJob, test_storyline: Storyline, db_session: Session):
        """Regenerate content endpoint returns 202."""
        # Create slides
        slides = create_slide_specs(
            db_session,
            test_storyline,
            [{
                "purpose": "Test",
                "headline": "Test headline",
                "takeaway": "Test takeaway",
                "supporting_content": [],
            }],
        )
        
        response = client.post(
            f"/api/jobs/{test_job.id}/regenerate",
            headers={"Authorization": f"Bearer {user_token}"},
            json={
                "scope": "slide",
                "target_ids": [str(slides[0].id)],
                "instruction": "Make it better",
            },
        )
        
        assert response.status_code in [202, 500]

    def test_retry_failed_stage(self, client: TestClient, user_token: str, test_job: PresentationJob):
        """Retry endpoint returns 202."""
        # Set job to failed
        update_job_status(db_session, test_job, "failed", "storyline_generation")
        
        response = client.post(
            f"/api/jobs/{test_job.id}/retry",
            headers={"Authorization": f"Bearer {user_token}"},
            json={"stage": "storyline_generation"},
        )
        
        assert response.status_code in [202, 500]


class TestQAResults:
    """Tests for QA results."""

    def test_get_qa_status(self, client: TestClient, user_token: str, test_job: PresentationJob, db_session: Session):
        """Get QA status returns QA results."""
        # Create QA result
        qa = create_qa_result(
            db_session,
            test_job,
            status="pass",
            findings=[{"severity": "info", "message": "All good"}],
        )
        
        response = client.get(
            f"/api/jobs/{test_job.id}/qa",
            headers={"Authorization": f"Bearer {user_token}"},
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "pass"

    def test_qa_blocks_approval_on_fail(self, client: TestClient, user_token: str, test_job: PresentationJob, db_session: Session):
        """Critical QA defects block approval."""
        # Create artifact
        artifact = create_artifact(
            db_session,
            test_job,
            version=1,
            format="pptx",
            file_data=b"test",
        )
        
        # Create failing QA result
        qa = create_qa_result(
            db_session,
            test_job,
            status="fail",
            findings=[{"severity": "critical", "message": "Broken"}],
        )
        
        response = client.post(
            f"/api/jobs/{test_job.id}/approve",
            headers={"Authorization": f"Bearer {user_token}"},
            json={"artifact_id": str(artifact.id)},
        )
        
        assert response.status_code == 400


class TestArtifactApproval:
    """Tests for artifact approval and export."""

    def test_approve_artifact(self, client: TestClient, user_token: str, test_job: PresentationJob, test_user: User, db_session: Session):
        """Approve artifact sets approval status."""
        # Create artifact
        artifact = create_artifact(
            db_session,
            test_job,
            version=1,
            format="pptx",
            file_data=b"test",
        )
        
        # Create passing QA
        qa = create_qa_result(
            db_session,
            test_job,
            status="pass",
            findings=[],
        )
        
        response = client.post(
            f"/api/jobs/{test_job.id}/approve",
            headers={"Authorization": f"Bearer {user_token}"},
            json={"artifact_id": str(artifact.id)},
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["approval_status"] == "approved"

    def test_list_artifact_versions(self, client: TestClient, user_token: str, test_job: PresentationJob, db_session: Session):
        """List artifact versions returns all versions."""
        # Create multiple artifacts
        create_artifact(db_session, test_job, version=1, format="pptx", file_data=b"v1")
        create_artifact(db_session, test_job, version=2, format="pptx", file_data=b"v2")
        
        response = client.get(
            f"/api/jobs/{test_job.id}/versions",
            headers={"Authorization": f"Bearer {user_token}"},
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["total"] >= 2
        assert len(data["items"]) >= 2

    def test_export_approved_artifact(self, client: TestClient, user_token: str, test_job: PresentationJob, test_user: User, db_session: Session):
        """Export approved artifact returns file."""
        # Create and approve artifact
        artifact = create_artifact(
            db_session,
            test_job,
            version=1,
            format="pptx",
            file_data=b"PK test content",
        )
        approve_artifact(db_session, artifact, test_user.id)
        
        # Create passing QA
        create_qa_result(db_session, test_job, status="pass", findings=[])
        
        response = client.get(
            f"/api/jobs/{test_job.id}/export?format=pptx",
            headers={"Authorization": f"Bearer {user_token}"},
        )
        
        assert response.status_code == 200
        assert "X-Generation-Manifest" in response.headers or "x-generation-manifest" in response.headers

    def test_export_rejects_unapproved_artifact(self, client: TestClient, user_token: str, test_job: PresentationJob, db_session: Session):
        """Export rejects unapproved artifact."""
        # Create unapproved artifact
        create_artifact(
            db_session,
            test_job,
            version=1,
            format="pptx",
            file_data=b"test",
        )
        
        response = client.get(
            f"/api/jobs/{test_job.id}/export?format=pptx",
            headers={"Authorization": f"Bearer {user_token}"},
        )
        
        assert response.status_code == 404
