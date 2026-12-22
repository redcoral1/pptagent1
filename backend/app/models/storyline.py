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

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID

from app.database import Base


class Storyline(Base):
    """Stores the presentation thesis, narrative arc, sections, slide sequence, transitions, and evidence gaps."""

    __tablename__ = "presentai_storylines"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    job_id = Column(
        UUID(as_uuid=True),
        ForeignKey("presentai_presentation_jobs.id", ondelete="CASCADE"),
        nullable=False,
    )
    version = Column(Integer, nullable=False, default=1)
    content = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False)
    status = Column(Text, nullable=False, default="draft")
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    # job = relationship("PresentationJob", back_populates="storylines")
    # slides = relationship("SlideSpec", back_populates="storyline", cascade="all, delete-orphan")


class SlideSpec(Base):
    """Stores editable slide plans, order, narrative purpose, content, evidence, and lock state."""

    __tablename__ = "presentai_slide_specs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    storyline_id = Column(
        UUID(as_uuid=True),
        ForeignKey("presentai_storylines.id", ondelete="CASCADE"),
        nullable=False,
    )
    position = Column(Integer, nullable=False)
    purpose = Column(Text, nullable=False)
    headline = Column(Text, nullable=False)
    takeaway = Column(Text, nullable=False)
    supporting_content = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=list)
    is_locked = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    # storyline = relationship("Storyline", back_populates="slides")
    # elements = relationship("ElementSpec", back_populates="slide_spec", cascade="all, delete-orphan")


class ElementSpec(Base):
    """Stores slide elements, their editable content, component selection, provenance, and lock state."""

    __tablename__ = "presentai_element_specs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    slide_spec_id = Column(
        UUID(as_uuid=True),
        ForeignKey("presentai_slide_specs.id", ondelete="CASCADE"),
        nullable=False,
    )
    component_manifest_id = Column(
        UUID(as_uuid=True),
        ForeignKey("presentai_component_manifests.id"),
        nullable=True,
    )
    element_kind = Column(Text, nullable=False)
    content = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False)
    source_reference_ids = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=list)
    is_locked = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    # slide_spec = relationship("SlideSpec", back_populates="elements")
    # component_manifest = relationship("ComponentManifest", back_populates="elements")
