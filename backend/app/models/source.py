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

from sqlalchemy import LargeBinary
from sqlalchemy import JSON
import uuid
from datetime import datetime

from sqlalchemy import BigInteger, Boolean, Column, DateTime, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import BYTEA, JSONB, UUID

from app.database import Base
from sqlalchemy import Integer, Numeric


class SourceAsset(Base):
    """Stores uploaded source files and templates, their validation state, and extracted content."""

    __tablename__ = "presentai_source_assets"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    job_id = Column(
        UUID(as_uuid=True),
        ForeignKey("presentai_presentation_jobs.id", ondelete="CASCADE"),
        nullable=False,
    )
    uploaded_by = Column(UUID(as_uuid=True), ForeignKey("presentai_users.id"), nullable=False)
    asset_kind = Column(String(20), nullable=False)
    filename = Column(String(255), nullable=False)
    media_type = Column(String(127), nullable=False)
    file_size_bytes = Column(BigInteger, nullable=False)
    file_sha256 = Column(String(64), nullable=False)
    file_data = Column(BYTEA().with_variant(LargeBinary(), "sqlite"), nullable=False)
    validation_status = Column(String(20), nullable=False, default="pending")
    validation_report = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=dict)
    extracted_content = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=dict)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    # Relationships
    # job = relationship("PresentationJob", back_populates="source_assets")
    # uploader = relationship("User", foreign_keys=[uploaded_by])
    # source_references = relationship("SourceReference", back_populates="source_asset", cascade="all, delete-orphan")
    # theme_profile = relationship("ThemeProfile", back_populates="source_asset", uselist=False)


class ThemeProfile(Base):
    """Stores analyzed template and design-system properties for a presentation job."""

    __tablename__ = "presentai_theme_profiles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    job_id = Column(
        UUID(as_uuid=True),
        ForeignKey("presentai_presentation_jobs.id", ondelete="CASCADE"),
        nullable=False,
    )
    source_asset_id = Column(UUID(as_uuid=True), ForeignKey("presentai_source_assets.id"), nullable=True)
    profile_version = Column(Integer, nullable=False, default=1)
    profile_data = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False)
    confirmation_status = Column(String(20), nullable=False, default="pending")
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    # Relationships
    # job = relationship("PresentationJob", back_populates="theme_profiles")
    # source_asset = relationship("SourceAsset", back_populates="theme_profile")


class SourceReference(Base):
    """Stores provenance links from extracted or used material to its source location."""

    __tablename__ = "presentai_source_references"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    source_asset_id = Column(
        UUID(as_uuid=True),
        ForeignKey("presentai_source_assets.id", ondelete="CASCADE"),
        nullable=False,
    )
    location_type = Column(String(20), nullable=False)
    location_value = Column(String(255), nullable=False)
    excerpt = Column(Text, nullable=True)
    source_metadata = Column("metadata", JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=dict)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    # Relationships
    # source_asset = relationship("SourceAsset", back_populates="source_references")


class Fact(Base):
    """Stores extracted, derived, assumed, or recommended claims with confidence, units, conflicts, and provenance."""

    __tablename__ = "presentai_facts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    job_id = Column(
        UUID(as_uuid=True),
        ForeignKey("presentai_presentation_jobs.id", ondelete="CASCADE"),
        nullable=False,
    )
    claim = Column(Text, nullable=False)
    value = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False)
    unit = Column(String(100), nullable=True)
    fact_kind = Column(String(20), nullable=False)
    confidence = Column(Numeric(5, 4), nullable=True)
    warning = Column(Text, nullable=True)
    conflict_group = Column(UUID(as_uuid=True), nullable=True)
    source_reference_ids = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=list)
    review_status = Column(String(20), nullable=False, default="unreviewed")
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    # Relationships
    # job = relationship("PresentationJob", back_populates="facts")
