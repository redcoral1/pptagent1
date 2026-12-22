from pydantic import ConfigDict
from datetime import datetime
from typing import Any, Literal, Optional
from uuid import UUID

from pydantic import BaseModel, Field
from pydantic import field_validator as field_validator
# AGENTIC_SDLC_LENIENT_RESPONSE: output models take the database's values in
# the type they declare. Pydantic v2 refuses a date / number / UUID for a `str`
# field, 2.5 for an `int`, a timestamp for a `date`, JSON text for a list or a
# dict; PostgreSQL hands back Decimal and timezone-aware datetimes where SQLite
# did not. Each of those was a 500 on a GET. Request models are not touched.
def _agentic_lenient_value(cls, name, value):
    import datetime as _dt
    import decimal as _decimal
    import enum as _enum
    import json as _json
    import types as _types
    import typing as _typing
    import uuid as _uuid

    if value is None:
        return value
    field = getattr(cls, "model_fields", {}).get(name)
    if field is None:
        return value
    target = field.annotation
    if _typing.get_origin(target) in (_typing.Union, getattr(_types, "UnionType", None)):
        options = [a for a in _typing.get_args(target) if a is not type(None)]
        if len(options) != 1:
            return value
        target = options[0]
    origin = _typing.get_origin(target) or target
    try:
        if target is str and not isinstance(value, str):
            if isinstance(value, _enum.Enum):
                value = value.value
            if isinstance(value, (_dt.date, _dt.time)):
                return value.isoformat()
            if isinstance(value, (int, float, _decimal.Decimal, _uuid.UUID)) and not isinstance(value, bool):
                return str(value)
            return value
        if target is int and isinstance(value, (float, _decimal.Decimal)) and not isinstance(value, bool):
            return int(round(value))
        if target is _dt.date and isinstance(value, _dt.datetime):
            return value.date()
        if target is _dt.datetime and isinstance(value, _dt.date) and not isinstance(value, _dt.datetime):
            return _dt.datetime.combine(value, _dt.time())
        if origin in (list, tuple, set) and isinstance(value, str):
            parsed = _json.loads(value)
            return parsed if isinstance(parsed, list) else value
        if origin is dict and isinstance(value, str):
            parsed = _json.loads(value)
            return parsed if isinstance(parsed, dict) else value
    except Exception:
        return value
    return value


class BriefInput(BaseModel):
    """Request body for creating a presentation job."""
    model_config = ConfigDict(from_attributes=True)

    objective: str = Field(..., min_length=1, max_length=4000)
    audience: str = Field(..., min_length=1, max_length=2000)
    topic: str = Field(..., min_length=1, max_length=4000)
    intended_use: str = Field(..., min_length=1, max_length=2000)
    slide_count: int | None = Field(None, ge=1, le=200)
    duration_minutes: float | None = Field(None, ge=1, le=240)
    tone: str = Field(..., min_length=1, max_length=200)
    language: str = Field(..., min_length=2, max_length=50)
    aspect_ratio: Literal["16:9", "4:3", "custom"]
    output_format: Literal["pptx", "pdf"]
    custom_width_inches: float | None = Field(None, ge=1, le=60)
    custom_height_inches: float | None = Field(None, ge=1, le=60)


class JobResponse(BaseModel):
    """Response for a presentation job."""

    id: Optional[UUID] = None
    user_id: Optional[UUID] = None
    brief: dict[str, Any] = None
    status: Optional[str] = None
    current_stage: Optional[str] = None
    checkpoint: dict[str, Any] = None
    clarification_questions: list[Any] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class SourceUpload(BaseModel):
    """Request body for source upload (form data schema)."""
    model_config = ConfigDict(from_attributes=True)

    asset_kind: Literal["source", "template"]


class SourceResponse(BaseModel):
    """Response for an uploaded source asset."""

    id: Optional[UUID] = None
    job_id: Optional[UUID] = None
    uploaded_by: Optional[UUID] = None
    asset_kind: Optional[str] = None
    filename: Optional[str] = None
    media_type: Optional[str] = None
    file_size_bytes: Optional[int] = None
    file_sha256: Optional[str] = None
    validation_status: Optional[str] = None
    validation_report: dict[str, Any] = None
    extracted_content: dict[str, Any] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class FactDecision(BaseModel):
    """A single fact review decision."""
    model_config = ConfigDict(from_attributes=True)

    fact_id: UUID
    decision: Literal["accepted", "rejected", "needs_clarification"]


class ReviewRequest(BaseModel):
    """Request body for recording review decisions."""
    model_config = ConfigDict(from_attributes=True)

    fact_decisions: list[FactDecision] = Field(..., min_length=1)


class ReviewResponse(BaseModel):
    """Response for review decisions."""
    model_config = ConfigDict(from_attributes=True)

    reviewed_count: Optional[int] = None
    message: Optional[str] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ThemeAnalyzeRequest(BaseModel):
    """Request body for template analysis."""
    model_config = ConfigDict(from_attributes=True)

    asset_id: UUID


class ThemeResponse(BaseModel):
    """Response for template analysis."""

    id: Optional[UUID] = None
    job_id: Optional[UUID] = None
    source_asset_id: UUID | None = None
    profile_version: Optional[int] = None
    profile_data: dict[str, Any] = None
    confirmation_status: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ClarificationRequest(BaseModel):
    """Request body for answering clarification questions."""
    model_config = ConfigDict(from_attributes=True)

    answers: dict[str, str] = Field(..., description="Map of question IDs to answers")
    proceed: bool


class SlideSpecInput(BaseModel):
    """A slide specification in the storyline."""
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    purpose: str = Field(..., min_length=1, max_length=2000)
    headline: str = Field(..., min_length=1, max_length=500)
    takeaway: str = Field(..., min_length=1, max_length=2000)
    supporting_content: list[dict[str, Any]] = Field(default_factory=list)
    is_locked: bool = False


class StorylineUpdate(BaseModel):
    """Request body for updating a storyline."""
    model_config = ConfigDict(from_attributes=True)

    thesis: str = Field(..., min_length=1, max_length=4000)
    sections: list[dict[str, Any]] = Field(default_factory=list)
    slides: list[SlideSpecInput] = Field(..., min_length=1)


class StorylineResponse(BaseModel):
    """Response for a storyline."""

    id: Optional[UUID] = None
    job_id: Optional[UUID] = None
    version: Optional[int] = None
    content: dict[str, Any] = None
    status: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class SlideResponse(BaseModel):
    """Response for a slide."""

    id: Optional[UUID] = None
    storyline_id: Optional[UUID] = None
    position: Optional[int] = None
    purpose: Optional[str] = None
    headline: Optional[str] = None
    takeaway: Optional[str] = None
    supporting_content: list[Any] = None
    is_locked: Optional[bool] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class SlideLockUpdate(BaseModel):
    """Request body for updating slide lock state."""
    model_config = ConfigDict(from_attributes=True)

    is_locked: bool


class ElementUpdate(BaseModel):
    """Request body for updating an element."""
    model_config = ConfigDict(from_attributes=True)

    content: dict[str, Any]
    is_locked: bool | None = None


class ElementResponse(BaseModel):
    """Response for an element."""

    id: Optional[UUID] = None
    slide_spec_id: Optional[UUID] = None
    component_manifest_id: UUID | None = None
    element_kind: Optional[str] = None
    content: dict[str, Any] = None
    source_reference_ids: list[Any] = None
    is_locked: Optional[bool] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class GenerateRequest(BaseModel):
    """Request body for starting generation."""
    model_config = ConfigDict(from_attributes=True)

    scope: Literal["deck"]


class RegenerateRequest(BaseModel):
    """Request body for requesting regeneration."""
    model_config = ConfigDict(from_attributes=True)

    scope: Literal["element", "slide", "section", "deck"]
    target_ids: list[UUID] = Field(..., min_length=1)
    instruction: str = Field(..., min_length=1, max_length=4000)


class RetryRequest(BaseModel):
    """Request body for retrying a failed stage."""
    model_config = ConfigDict(from_attributes=True)

    stage: str = Field(..., min_length=1, max_length=60)


class QAResponse(BaseModel):
    """Response for QA status."""

    id: Optional[UUID] = None
    job_id: Optional[UUID] = None
    artifact_id: UUID | None = None
    status: Optional[str] = None
    findings: list[Any] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ApproveRequest(BaseModel):
    """Request body for approving an artifact."""
    model_config = ConfigDict(from_attributes=True)

    artifact_id: UUID


class ArtifactResponse(BaseModel):
    """Response for an artifact."""

    id: Optional[UUID] = None
    job_id: Optional[UUID] = None
    version: Optional[int] = None
    format: Optional[str] = None
    change_summary: Optional[str] = None
    generation_manifest: dict[str, Any] = None
    approval_status: Optional[str] = None
    approved_by: UUID | None = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ArtifactListResponse(BaseModel):
    """Response for listing artifact versions."""
    model_config = ConfigDict(from_attributes=True)

    items: Optional[list[ArtifactResponse]] = None
    total: Optional[int] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ComponentManifestInput(BaseModel):
    """Request body for registering a component manifest."""
    model_config = ConfigDict(from_attributes=True)

    name: str = Field(..., min_length=1, max_length=120)
    version: int = Field(..., ge=1)
    manifest: dict[str, Any]


class ComponentResponse(BaseModel):
    """Response for a component manifest."""

    id: Optional[UUID] = None
    name: Optional[str] = None
    version: Optional[int] = None
    manifest: dict[str, Any] = None
    is_active: Optional[bool] = None
    created_by: Optional[UUID] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)
