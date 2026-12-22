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
from app.models.source import Fact, SourceAsset, SourceReference, ThemeProfile
from app.models.user import User
from app.services.auth import create_access_token, create_user
from app.services.job_orchestrator import create_job
from app.services.file_processing import (
    compute_sha256,
    detect_media_type,
    validate_source_file,
    create_source_asset,
    MAX_FILE_SIZE_BYTES,
    SUPPORTED_SOURCE_TYPES,
    SUPPORTED_TEMPLATE_TYPES,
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
        email="sourcetest@example.com",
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


class TestFileValidation:
    """Tests for file validation."""

    def test_detect_media_type_pdf(self):
        """Detect PDF media type."""
        content = b"%PDF-1.4 test content"
        media_type = detect_media_type("document.pdf", content)
        assert media_type == "application/pdf"

    def test_detect_media_type_png(self):
        """Detect PNG media type."""
        content = b"\x89PNG\r\n\x1a\n" + b"x" * 100
        media_type = detect_media_type("image.png", content)
        assert media_type == "image/png"

    def test_detect_media_type_jpeg(self):
        """Detect JPEG media type."""
        content = b"\xff\xd8\xff\xe0" + b"x" * 100
        media_type = detect_media_type("image.jpg", content)
        assert media_type == "image/jpeg"

    def test_detect_media_type_docx(self):
        """Detect DOCX media type."""
        content = b"PK\x03\x04" + b"x" * 100
        media_type = detect_media_type("document.docx", content)
        assert media_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document"

    def test_detect_media_type_xlsx(self):
        """Detect XLSX media type."""
        content = b"PK\x03\x04" + b"x" * 100
        media_type = detect_media_type("spreadsheet.xlsx", content)
        assert media_type == "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

    def test_detect_media_type_pptx(self):
        """Detect PPTX media type."""
        content = b"PK\x03\x04" + b"x" * 100
        media_type = detect_media_type("presentation.pptx", content)
        assert media_type == "application/vnd.openxmlformats-officedocument.presentationml.presentation"

    def test_compute_sha256(self):
        """SHA-256 hash is computed correctly."""
        content = b"test content for hashing"
        hash_result = compute_sha256(content)
        assert len(hash_result) == 64
        assert hash_result == compute_sha256(content)  # Deterministic

    def test_validate_source_file_valid(self):
        """Valid source file passes validation."""
        content = b"%PDF-1.4 " + b"x" * 1000
        result = validate_source_file("document.pdf", content, "source")
        
        assert result["valid"] is True
        assert result["media_type"] == "application/pdf"
        assert result["file_size_bytes"] == len(content)
        assert len(result["file_sha256"]) == 64
        assert len(result["errors"]) == 0

    def test_validate_source_file_too_large(self):
        """File exceeding size limit is rejected."""
        content = b"x" * (MAX_FILE_SIZE_BYTES + 1)
        result = validate_source_file("large.pdf", content, "source")
        
        assert result["valid"] is False
        assert "exceeds maximum" in result["errors"][0]

    def test_validate_source_file_empty(self):
        """Empty file is rejected."""
        content = b""
        result = validate_source_file("empty.pdf", content, "source")
        
        assert result["valid"] is False
        assert "empty" in result["errors"][0].lower()

    def test_validate_source_file_unsupported_type(self):
        """Unsupported source file type is rejected."""
        content = b"PK\x03\x04" + b"x" * 100
        result = validate_source_file("template.pptx", content, "source")
        
        assert result["valid"] is False
        assert "Unsupported source file type" in result["errors"][0]

    def test_validate_template_file_valid(self):
        """Valid template file passes validation."""
        content = b"PK\x03\x04" + b"x" * 1000
        result = validate_source_file("template.pptx", content, "template")
        
        assert result["valid"] is True
        assert result["media_type"] == "application/vnd.openxmlformats-officedocument.presentationml.presentation"

    def test_validate_template_file_wrong_type(self):
        """Non-PPTX template is rejected."""
        content = b"%PDF-1.4 " + b"x" * 1000
        result = validate_source_file("document.pdf", content, "template")
        
        assert result["valid"] is False
        assert "Unsupported template file type" in result["errors"][0]


class TestSourceUpload:
    """Tests for source file upload."""

    def test_upload_source_file_success(self, client: TestClient, user_token: str, test_job: PresentationJob):
        """Upload source file returns 201."""
        pdf_content = b"%PDF-1.4 test content " + b"x" * 100
        
        response = client.post(
            f"/api/jobs/{test_job.id}/sources",
            headers={"Authorization": f"Bearer {user_token}"},
            files={"file": ("test.pdf", pdf_content, "application/pdf")},
            data={"asset_kind": "source"},
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["asset_kind"] == "source"
        assert data["filename"] == "test.pdf"
        assert data["validation_status"] == "accepted"
        assert data["file_sha256"] == compute_sha256(pdf_content)

    def test_upload_template_file_success(self, client: TestClient, user_token: str, test_job: PresentationJob):
        """Upload template file returns 201."""
        pptx_content = b"PK\x03\x04" + b"x" * 1000
        
        response = client.post(
            f"/api/jobs/{test_job.id}/sources",
            headers={"Authorization": f"Bearer {user_token}"},
            files={"file": ("template.pptx", pptx_content, "application/vnd.openxmlformats-officedocument.presentationml.presentation")},
            data={"asset_kind": "template"},
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["asset_kind"] == "template"
        assert data["validation_status"] == "accepted"

    def test_upload_rejected_file_type(self, client: TestClient, user_token: str, test_job: PresentationJob):
        """Upload of rejected file type returns 201 with rejected status."""
        # Upload a PDF as template (wrong type)
        pdf_content = b"%PDF-1.4 test content " + b"x" * 100
        
        response = client.post(
            f"/api/jobs/{test_job.id}/sources",
            headers={"Authorization": f"Bearer {user_token}"},
            files={"file": ("wrong.pdf", pdf_content, "application/pdf")},
            data={"asset_kind": "template"},
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["validation_status"] == "rejected"
        assert len(data["validation_report"]["errors"]) > 0

    def test_upload_to_nonexistent_job(self, client: TestClient, user_token: str):
        """Upload to nonexistent job returns 404."""
        fake_job_id = str(uuid.uuid4())
        pdf_content = b"%PDF-1.4 test content " + b"x" * 100
        
        response = client.post(
            f"/api/jobs/{fake_job_id}/sources",
            headers={"Authorization": f"Bearer {user_token}"},
            files={"file": ("test.pdf", pdf_content, "application/pdf")},
            data={"asset_kind": "source"},
        )
        
        assert response.status_code == 404

    def test_upload_unauthenticated(self, client: TestClient, test_job: PresentationJob):
        """Upload without authentication returns 401."""
        pdf_content = b"%PDF-1.4 test content " + b"x" * 100
        
        response = client.post(
            f"/api/jobs/{test_job.id}/sources",
            files={"file": ("test.pdf", pdf_content, "application/pdf")},
            data={"asset_kind": "source"},
        )
        
        assert response.status_code == 401

    def test_upload_to_other_user_job(self, client: TestClient, db_session: Session, test_user: User):
        """Upload to another user's job returns 404."""
        # Create another user and job
        other_user = create_user(
            db_session,
            email="otheruser@example.com",
            password="OtherPassword123!",
            role="user",
        )
        other_token = create_access_token(other_user.id, other_user.role)
        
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
        
        pdf_content = b"%PDF-1.4 test content " + b"x" * 100
        
        response = client.post(
            f"/api/jobs/{job.id}/sources",
            headers={"Authorization": f"Bearer {other_token}"},
            files={"file": ("test.pdf", pdf_content, "application/pdf")},
            data={"asset_kind": "source"},
        )
        
        assert response.status_code == 404


class TestSourceAssetModel:
    """Tests for SourceAsset model operations."""

    def test_create_source_asset(self, db_session: Session, test_job: PresentationJob, test_user: User):
        """Create source asset stores file data."""
        content = b"%PDF-1.4 test content " + b"x" * 100
        
        asset = create_source_asset(
            db_session,
            job_id=str(test_job.id),
            uploaded_by=str(test_user.id),
            asset_kind="source",
            filename="test.pdf",
            content=content,
        )
        
        assert asset.id is not None
        assert asset.filename == "test.pdf"
        assert asset.asset_kind == "source"
        assert asset.validation_status == "accepted"
        assert asset.file_data == content
        assert len(asset.file_sha256) == 64

    def test_source_asset_sha256_matches_content(self, db_session: Session, test_job: PresentationJob, test_user: User):
        """Source asset SHA-256 matches content."""
        content = b"test content for sha256"
        
        asset = create_source_asset(
            db_session,
            job_id=str(test_job.id),
            uploaded_by=str(test_user.id),
            asset_kind="source",
            filename="test.pdf",
            content=content,
        )
        
        expected_hash = compute_sha256(content)
        assert asset.file_sha256 == expected_hash


class TestFactReview:
    """Tests for fact review decisions."""

    def test_review_facts_endpoint(self, client: TestClient, user_token: str, test_job: PresentationJob, db_session: Session):
        """Review facts endpoint records decisions."""
        # Create source asset
        content = b"%PDF-1.4 test content " + b"x" * 100
        asset = create_source_asset(
            db_session,
            job_id=str(test_job.id),
            uploaded_by=str(test_job.user_id),
            asset_kind="source",
            filename="test.pdf",
            content=content,
        )
        
        # Create facts
        fact1 = Fact(
            job_id=test_job.id,
            claim="Test claim 1",
            value={"text": "value1"},
            fact_kind="source_fact",
            review_status="unreviewed",
        )
        fact2 = Fact(
            job_id=test_job.id,
            claim="Test claim 2",
            value={"text": "value2"},
            fact_kind="source_fact",
            review_status="unreviewed",
        )
        db_session.add_all([fact1, fact2])
        db_session.commit()
        db_session.refresh(fact1)
        db_session.refresh(fact2)
        
        response = client.post(
            f"/api/jobs/{test_job.id}/sources/{asset.id}/review",
            headers={"Authorization": f"Bearer {user_token}"},
            json={
                "fact_decisions": [
                    {"fact_id": str(fact1.id), "decision": "accepted"},
                    {"fact_id": str(fact2.id), "decision": "rejected"},
                ]
            },
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["reviewed_count"] == 2

    def test_review_nonexistent_asset(self, client: TestClient, user_token: str, test_job: PresentationJob):
        """Review of nonexistent asset returns 404."""
        fake_asset_id = str(uuid.uuid4())
        
        response = client.post(
            f"/api/jobs/{test_job.id}/sources/{fake_asset_id}/review",
            headers={"Authorization": f"Bearer {user_token}"},
            json={
                "fact_decisions": [
                    {"fact_id": str(uuid.uuid4()), "decision": "accepted"},
                ]
            },
        )
        
        assert response.status_code == 404


class TestTemplateAnalysis:
    """Tests for template analysis."""

    def test_analyze_template_endpoint(self, client: TestClient, user_token: str, test_job: PresentationJob, db_session: Session):
        """Analyze template creates theme profile."""
        # Create template asset
        content = b"PK\x03\x04" + b"x" * 1000
        asset = create_source_asset(
            db_session,
            job_id=str(test_job.id),
            uploaded_by=str(test_job.user_id),
            asset_kind="template",
            filename="template.pptx",
            content=content,
        )
        
        response = client.post(
            f"/api/jobs/{test_job.id}/template/analyze",
            headers={"Authorization": f"Bearer {user_token}"},
            json={"asset_id": str(asset.id)},
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "profile_data" in data
        assert data["confirmation_status"] == "pending"

    def test_analyze_nonexistent_asset(self, client: TestClient, user_token: str, test_job: PresentationJob):
        """Analyze nonexistent asset returns 404."""
        fake_asset_id = str(uuid.uuid4())
        
        response = client.post(
            f"/api/jobs/{test_job.id}/template/analyze",
            headers={"Authorization": f"Bearer {user_token}"},
            json={"asset_id": fake_asset_id},
        )
        
        assert response.status_code == 404


class TestProvenance:
    """Tests for source provenance tracking."""

    def test_source_reference_creation(self, db_session: Session, test_job: PresentationJob, test_user: User):
        """Source reference can be created and linked."""
        content = b"%PDF-1.4 test content " + b"x" * 100
        asset = create_source_asset(
            db_session,
            job_id=str(test_job.id),
            uploaded_by=str(test_user.id),
            asset_kind="source",
            filename="test.pdf",
            content=content,
        )
        
        reference = SourceReference(
            source_asset_id=asset.id,
            location_type="page",
            location_value="1",
            excerpt="Test excerpt",
            source_metadata={"confidence": 0.95},
        )
        db_session.add(reference)
        db_session.commit()
        db_session.refresh(reference)
        
        assert reference.id is not None
        assert reference.source_asset_id == asset.id
        assert reference.location_type == "page"

    def test_fact_with_source_references(self, db_session: Session, test_job: PresentationJob, test_user: User):
        """Fact can reference source material."""
        content = b"%PDF-1.4 test content " + b"x" * 100
        asset = create_source_asset(
            db_session,
            job_id=str(test_job.id),
            uploaded_by=str(test_user.id),
            asset_kind="source",
            filename="test.pdf",
            content=content,
        )
        
        reference = SourceReference(
            source_asset_id=asset.id,
            location_type="page",
            location_value="5",
            excerpt="Revenue grew 15%",
        )
        db_session.add(reference)
        db_session.commit()
        db_session.refresh(reference)
        
        fact = Fact(
            job_id=test_job.id,
            claim="Revenue growth was 15%",
            value={"percentage": 15},
            unit="percent",
            fact_kind="source_fact",
            confidence=0.95,
            source_reference_ids=[str(reference.id)],
        )
        db_session.add(fact)
        db_session.commit()
        db_session.refresh(fact)
        
        assert fact.id is not None
        assert len(fact.source_reference_ids) == 1
        assert fact.source_reference_ids[0] == str(reference.id)


class TestConflictDetection:
    """Tests for conflicting source claims."""

    def test_conflicting_facts_grouped(self, db_session: Session, test_job: PresentationJob):
        """Conflicting facts can be grouped together."""
        conflict_group_id = uuid.uuid4()
        
        fact1 = Fact(
            job_id=test_job.id,
            claim="Revenue was $10M",
            value={"amount": 10000000},
            unit="USD",
            fact_kind="source_fact",
            conflict_group=conflict_group_id,
        )
        fact2 = Fact(
            job_id=test_job.id,
            claim="Revenue was $12M",
            value={"amount": 12000000},
            unit="USD",
            fact_kind="source_fact",
            conflict_group=conflict_group_id,
        )
        db_session.add_all([fact1, fact2])
        db_session.commit()
        
        # Query facts in the same conflict group
        conflicting = (
            db_session.query(Fact)
            .filter(Fact.conflict_group == conflict_group_id)
            .all()
        )
        
        assert len(conflicting) == 2
        assert all(f.conflict_group == conflict_group_id for f in conflicting)

    def test_fact_with_warning(self, db_session: Session, test_job: PresentationJob):
        """Fact can have extraction warning."""
        fact = Fact(
            job_id=test_job.id,
            claim="Ambiguous value",
            value={"text": "unclear"},
            fact_kind="source_fact",
            confidence=0.5,
            warning="Low confidence extraction - manual review recommended",
        )
        db_session.add(fact)
        db_session.commit()
        db_session.refresh(fact)
        
        assert fact.warning is not None
        assert "Low confidence" in fact.warning
