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

from sqlalchemy import JSON
import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID

from app.database import Base


class PresentationJob(Base):
    """Stores an authenticated user's brief, job status, current stage, and persisted workflow checkpoint."""

    __tablename__ = "presentai_presentation_jobs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("presentai_users.id"), nullable=False)
    brief = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False)
    status = Column(String(30), nullable=False, default="queued")
    current_stage = Column(String(60), nullable=False, default="brief_validation")
    checkpoint = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=dict)
    clarification_questions = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=list)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    # user = relationship("User", back_populates="jobs")
    # source_assets = relationship("SourceAsset", back_populates="job", cascade="all, delete-orphan")
    # theme_profiles = relationship("ThemeProfile", back_populates="job", cascade="all, delete-orphan")
    # facts = relationship("Fact", back_populates="job", cascade="all, delete-orphan")
    # storylines = relationship("Storyline", back_populates="job", cascade="all, delete-orphan")
    # artifacts = relationship("PresentationArtifact", back_populates="job", cascade="all, delete-orphan")
    # qa_results = relationship("QAResult", back_populates="job", cascade="all, delete-orphan")
    # audit_events = relationship("AuditEvent", back_populates="job")
