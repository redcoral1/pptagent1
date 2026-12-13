import uuid
from datetime import datetime
from typing import Any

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

from sqlalchemy import (
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    JSON,
    Numeric,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database import Base
from sqlalchemy import Column


class Project(Base):
    """Project entity for presentation generation workflow."""
    __tablename__ = "presenter_projects"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    workflow_stage = Column(String(50), nullable=False, default="setup")
    status = Column(String(50), nullable=False, default="active")
    last_error = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    settings = relationship("ProjectSettings", back_populates="project", uselist=False)
    files = relationship("FileAsset", back_populates="project", cascade="all, delete-orphan")
    content_units = relationship("ContentUnit", back_populates="project", cascade="all, delete-orphan")
    conflicts = relationship("Conflict", back_populates="project", cascade="all, delete-orphan")
    plans = relationship("SlidePlan", back_populates="project", cascade="all, delete-orphan")
    generation_runs = relationship("GenerationRun", back_populates="project", cascade="all, delete-orphan")
    outputs = relationship("OutputArtifact", back_populates="project", cascade="all, delete-orphan")


class ProjectSettings(Base):
    """Project generation settings."""
    __tablename__ = "presenter_project_settings"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("presenter_projects.id"), nullable=False, unique=True)
    purpose = Column(Text, nullable=True)
    audience = Column(String(255), nullable=True)
    slide_count_min = Column(Integer, nullable=False, default=10)
    slide_count_max = Column(Integer, nullable=False, default=15)
    tone = Column(String(50), nullable=False, default="professional")
    language = Column(String(50), nullable=False, default="English")
    presentation_type = Column(String(100), nullable=True)
    must_include_topics = Column(JSON, nullable=False, default=list)
    exclusions = Column(JSON, nullable=False, default=list)
    appendix_preference = Column(String(20), nullable=False, default="optional")
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    project = relationship("Project", back_populates="settings")


class FileAsset(Base):
    """Uploaded file asset (template or source)."""
    __tablename__ = "presenter_file_assets"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("presenter_projects.id"), nullable=False)
    role = Column(String(20), nullable=False)  # template, source
    original_name = Column(String(255), nullable=False)
    media_type = Column(String(100), nullable=False)
    sha256 = Column(String(64), nullable=False)
    size_bytes = Column(Integer, nullable=False)
    storage_path = Column(String(500), nullable=False)
    processing_status = Column(String(50), nullable=False, default="uploaded")
    warning = Column(Text, nullable=True)
    page_count = Column(Integer, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    project = relationship("Project", back_populates="files")
    template_profile = relationship("TemplateProfile", back_populates="file_asset", uselist=False)
    content_units = relationship("ContentUnit", back_populates="source_file")


class TemplateProfile(Base):
    """Analyzed template profile with layouts and patterns."""
    __tablename__ = "presenter_template_profiles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("presenter_projects.id"), nullable=False, unique=True)
    file_asset_id = Column(UUID(as_uuid=True), ForeignKey("presenter_file_assets.id"), nullable=False)
    slide_width = Column(Integer, nullable=True)
    slide_height = Column(Integer, nullable=True)
    theme_data = Column(JSON, nullable=True)
    masters_data = Column(JSON, nullable=True)
    brand_elements = Column(JSON, nullable=True)
    constraints = Column(JSON, nullable=True)
    analysis_status = Column(String(50), nullable=False, default="pending")
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    file_asset = relationship("FileAsset", back_populates="template_profile")
    layouts = relationship("SlideMappingLayout", back_populates="profile", cascade="all, delete-orphan")
    patterns = relationship("Pattern", back_populates="profile", cascade="all, delete-orphan")


class SlideMappingLayout(Base):
    """Template slide layout mapping."""
    __tablename__ = "presenter_template_layouts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    profile_id = Column(UUID(as_uuid=True), ForeignKey("presenter_template_profiles.id"), nullable=False)
    layout_name = Column(String(255), nullable=True)
    layout_index = Column(Integer, nullable=True)
    placeholders = Column(JSON, nullable=True)
    reference_slide_id = Column(String(100), nullable=True)
    confidence = Column(Float, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    profile = relationship("TemplateProfile", back_populates="layouts")


class Pattern(Base):
    """Slide pattern for content mapping."""
    __tablename__ = "presenter_slide_patterns"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    profile_id = Column(UUID(as_uuid=True), ForeignKey("presenter_template_profiles.id"), nullable=False)
    pattern_name = Column(String(255), nullable=True)
    communication_purpose = Column(String(255), nullable=True)
    reference_slide_id = Column(String(100), nullable=True)
    layout_id = Column(UUID(as_uuid=True), ForeignKey("presenter_template_layouts.id"), nullable=True)
    confidence = Column(Float, nullable=True)
    rationale = Column(Text, nullable=True)
    user_corrected = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    profile = relationship("TemplateProfile", back_populates="patterns")


class ContentUnit(Base):
    """Extracted content unit from source files."""
    __tablename__ = "presenter_content_units"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("presenter_projects.id"), nullable=False)
    source_file_id = Column(UUID(as_uuid=True), ForeignKey("presenter_file_assets.id"), nullable=False)
    source_type = Column(String(50), nullable=True)
    location = Column(JSON, nullable=True)
    extracted_text = Column(Text, nullable=True)
    structured_value = Column(JSON, nullable=True)
    extraction_confidence = Column(Float, nullable=True)
    source_date = Column(String(50), nullable=True)
    evidence_status = Column(String(50), nullable=False, default="unreviewed")
    duplicate_of_id = Column(UUID(as_uuid=True), nullable=True)
    omission_reason = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    project = relationship("Project", back_populates="content_units")
    source_file = relationship("FileAsset", back_populates="content_units")
    topics = relationship("ContentUnitTopic", back_populates="content_unit", cascade="all, delete-orphan")


class ExtractedAsset(Base):
    """Extracted asset (image, chart, table) from source files."""
    __tablename__ = "presenter_extracted_assets"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("presenter_projects.id"), nullable=False)
    source_file_id = Column(UUID(as_uuid=True), ForeignKey("presenter_file_assets.id"), nullable=False)
    asset_type = Column(String(50), nullable=False)
    storage_path = Column(String(500), nullable=True)
    original_format = Column(String(50), nullable=True)
    width = Column(Integer, nullable=True)
    height = Column(Integer, nullable=True)
    extraction_confidence = Column(Float, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)


class Topic(Base):
    """Topic for content classification."""
    __tablename__ = "presenter_topics"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("presenter_projects.id"), nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    parent_topic_id = Column(UUID(as_uuid=True), ForeignKey("presenter_topics.id"), nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)


class ContentUnitTopic(Base):
    """Association between content units and topics."""
    __tablename__ = "presenter_content_unit_topics"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    content_unit_id = Column(UUID(as_uuid=True), ForeignKey("presenter_content_units.id"), nullable=False)
    topic_id = Column(UUID(as_uuid=True), ForeignKey("presenter_topics.id"), nullable=False)
    confidence = Column(Float, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    content_unit = relationship("ContentUnit", back_populates="topics")


class Conflict(Base):
    """Detected content conflict."""
    __tablename__ = "presenter_conflicts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("presenter_projects.id"), nullable=False)
    metric = Column(String(255), nullable=True)
    comparison_context = Column(JSON, nullable=True)
    content_unit_ids = Column(JSON, nullable=True)
    severity = Column(String(50), nullable=False, default="medium")
    status = Column(String(50), nullable=False, default="unresolved")
    resolution = Column(JSON, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    project = relationship("Project", back_populates="conflicts")


class SlidePlan(Base):
    """Slide plan/outline for a project."""
    __tablename__ = "presenter_slide_plans"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("presenter_projects.id"), nullable=False)
    version = Column(Integer, nullable=False, default=1)
    status = Column(String(50), nullable=False, default="draft")
    approved_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    project = relationship("Project", back_populates="plans")
    items = relationship("SlidePlanItem", back_populates="plan", cascade="all, delete-orphan")


class SlidePlanItem(Base):
    """Individual slide plan item."""
    __tablename__ = "presenter_slide_plan_items"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    plan_id = Column(UUID(as_uuid=True), ForeignKey("presenter_slide_plans.id"), nullable=False)
    sequence = Column(Integer, nullable=False)
    title = Column(String(500), nullable=False)
    audience_takeaway = Column(Text, nullable=True)
    supporting_points = Column(JSON, nullable=True)
    evidence_unit_ids = Column(JSON, nullable=True)
    visual_type = Column(String(100), nullable=True)
    proposed_pattern_id = Column(UUID(as_uuid=True), nullable=True)
    speaker_notes = Column(Text, nullable=True)
    requires_user_input = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    plan = relationship("SlidePlan", back_populates="items")
    layout_mappings = relationship("SlideLayoutMapping", back_populates="plan_item", cascade="all, delete-orphan")


class SlideLayoutMapping(Base):
    """Mapping between slide plan items and template layouts."""
    __tablename__ = "presenter_slide_layout_mappings"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    plan_item_id = Column(UUID(as_uuid=True), ForeignKey("presenter_slide_plan_items.id"), nullable=False)
    layout_id = Column(UUID(as_uuid=True), ForeignKey("presenter_template_layouts.id"), nullable=False)
    pattern_id = Column(UUID(as_uuid=True), ForeignKey("presenter_slide_patterns.id"), nullable=True)
    reference_slide_id = Column(String(100), nullable=True)
    confidence = Column(Float, nullable=True)
    rationale = Column(Text, nullable=True)
    warning = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    plan_item = relationship("SlidePlanItem", back_populates="layout_mappings")


class GenerationRun(Base):
    """Generation run for a project."""
    __tablename__ = "presenter_generation_runs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("presenter_projects.id"), nullable=False)
    plan_id = Column(UUID(as_uuid=True), ForeignKey("presenter_slide_plans.id"), nullable=False)
    status = Column(String(50), nullable=False, default="queued")
    stage = Column(String(50), nullable=True)
    attempt_count = Column(Integer, nullable=False, default=0)
    started_at = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)
    last_error = Column(Text, nullable=True)
    selected_slide_ids = Column(JSON, nullable=True)
    configuration = Column(JSON, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    project = relationship("Project", back_populates="generation_runs")
    slides = relationship("GeneratedSlide", back_populates="generation_run", cascade="all, delete-orphan")
    outputs = relationship("OutputArtifact", back_populates="generation_run", cascade="all, delete-orphan")


class GeneratedSlide(Base):
    """Generated slide from a generation run."""
    __tablename__ = "presenter_generated_slides"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    generation_run_id = Column(UUID(as_uuid=True), ForeignKey("presenter_generation_runs.id"), nullable=False)
    plan_item_id = Column(UUID(as_uuid=True), ForeignKey("presenter_slide_plan_items.id"), nullable=False)
    sequence = Column(Integer, nullable=False)
    title = Column(String(500), nullable=True)
    storage_path = Column(String(500), nullable=True)
    status = Column(String(50), nullable=False, default="draft")
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    generation_run = relationship("GenerationRun", back_populates="slides")
    citations = relationship("SourceCitation", back_populates="generated_slide", cascade="all, delete-orphan")


class SourceCitation(Base):
    """Citation linking generated slide to source content."""
    __tablename__ = "presenter_source_citations"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    generated_slide_id = Column(UUID(as_uuid=True), ForeignKey("presenter_generated_slides.id"), nullable=False)
    content_unit_id = Column(UUID(as_uuid=True), ForeignKey("presenter_content_units.id"), nullable=False)
    citation_type = Column(String(50), nullable=True)
    confidence = Column(Float, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    generated_slide = relationship("GeneratedSlide", back_populates="citations")


class QAFinding(Base):
    """QA finding for generated content."""
    __tablename__ = "presenter_qa_findings"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("presenter_projects.id"), nullable=False)
    generation_run_id = Column(UUID(as_uuid=True), ForeignKey("presenter_generation_runs.id"), nullable=False)
    finding_type = Column(String(100), nullable=False)
    severity = Column(String(50), nullable=False)
    description = Column(Text, nullable=True)
    slide_id = Column(UUID(as_uuid=True), ForeignKey("presenter_generated_slides.id"), nullable=True)
    status = Column(String(50), nullable=False, default="open")
    resolution = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)


class OutputArtifact(Base):
    """Output artifact (presentation, report) from generation."""
    __tablename__ = "presenter_output_artifacts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("presenter_projects.id"), nullable=False)
    generation_run_id = Column(UUID(as_uuid=True), ForeignKey("presenter_generation_runs.id"), nullable=False)
    artifact_type = Column(String(50), nullable=False)
    version_number = Column(Integer, nullable=False, default=1)
    storage_path = Column(String(500), nullable=True)
    sha256 = Column(String(64), nullable=True)
    readiness = Column(String(50), nullable=False, default="draft")
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    project = relationship("Project", back_populates="outputs")
    generation_run = relationship("GenerationRun", back_populates="outputs")


class AuditEvent(Base):
    """Audit event for tracking actions."""
    __tablename__ = "presenter_audit_events"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("presenter_projects.id"), nullable=True)
    event_type = Column(String(100), nullable=False)
    event_data = Column(JSON, nullable=True)
    user_id = Column(String(255), nullable=True)
    ip_address = Column(String(50), nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)


# Legacy aliases for backward compatibility with existing routes
Plan = SlidePlan
SlidePlanItem = SlidePlanItem
SlideMappingLayout = SlideMappingLayout
TemplateProfile = TemplateProfile
Pattern = Pattern
Conflict = Conflict
OutputArtifact = OutputArtifact
GeneratedSlide = GeneratedSlide
GenerationRun = GenerationRun
SlideLayoutMapping = SlideLayoutMapping
