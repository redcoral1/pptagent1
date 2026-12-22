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

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import relationship

from app.database import Base


class PresentationArtifact(Base):
    """Stores rendered presentation versions, export bytes, manifests, and approval state."""

    __tablename__ = "presentai_presentation_artifacts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    job_id = Column(
        UUID(as_uuid=True),
        ForeignKey("presentai_presentation_jobs.id", ondelete="CASCADE"),
        nullable=False,
    )
    version = Column(Integer, nullable=False)
    format = Column(String(10), nullable=False)
    file_data = Column("file_data", None, nullable=False)
    change_summary = Column(Text, nullable=False, default="")
    generation_manifest = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=dict)
    approval_status = Column(String(20), nullable=False, default="pending")
    approved_by = Column(UUID(as_uuid=True), ForeignKey("presentai_users.id"), nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    # Relationships
    # job = relationship("PresentationJob", back_populates="artifacts")
    # approver = relationship("User", foreign_keys=[approved_by])


class QAResult(Base):
    """Stores quality review results and defects associated with a job and artifact."""

    __tablename__ = "presentai_qa_results"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    job_id = Column(
        UUID(as_uuid=True),
        ForeignKey("presentai_presentation_jobs.id", ondelete="CASCADE"),
        nullable=False,
    )
    artifact_id = Column(
        UUID(as_uuid=True),
        ForeignKey("presentai_presentation_artifacts.id"),
        nullable=True,
    )
    status = Column(String(20), nullable=False)
    findings = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=list)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    # Relationships
    # job = relationship("PresentationJob", back_populates="qa_results")
    # artifact = relationship("PresentationArtifact", back_populates="qa_results")