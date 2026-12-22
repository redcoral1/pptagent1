import logging
import uuid
from datetime import datetime, timezone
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

from sqlalchemy import JSON
from sqlalchemy.orm import Session

from app.models.artifact import PresentationArtifact, QAResult
from app.models.audit import AuditEvent
from app.models.presentation import PresentationJob
from app.models.source import Fact, SourceAsset, ThemeProfile
from app.models.storyline import ElementSpec, SlideSpec, Storyline

logger = logging.getLogger(__name__)

# Valid job statuses
JOB_STATUSES = {
    "queued",
    "clarification_required",
    "processing",
    "review_required",
    "failed",
    "approved",
    "completed",
}

# Valid stages
VALID_STAGES = {
    "brief_validation",
    "source_upload",
    "source_extraction",
    "fact_review",
    "template_analysis",
    "clarification",
    "storyline_generation",
    "storyline_review",
    "slide_generation",
    "qa_review",
    "approval",
    "export",
}


def create_job(
    db: Session,
    user_id: uuid.UUID,
    brief: dict[str, Any],
) -> PresentationJob:
    """Create a new presentation job."""
    job = PresentationJob(
        user_id=user_id,
        brief=brief,
        status="queued",
        current_stage="brief_validation",
        checkpoint={},
        clarification_questions=[],
    )
    db.add(job)
    db.commit()
    db.refresh(job)

    _log_audit(db, user_id, job.id, "job_created", {"brief": brief})
    return job


def get_job(db: Session, job_id: uuid.UUID) -> PresentationJob | None:
    """Get a job by ID."""
    return db.query(PresentationJob).filter(PresentationJob.id == job_id).first()


def get_user_jobs(db: Session, user_id: uuid.UUID) -> list[PresentationJob]:
    """Get all jobs for a user."""
    return (
        db.query(PresentationJob)
        .filter(PresentationJob.user_id == user_id)
        .order_by(PresentationJob.created_at.desc())
        .all()
    )


def update_job_status(
    db: Session,
    job: PresentationJob,
    status: str,
    stage: str | None = None,
    checkpoint: dict[str, Any] | None = None,
) -> PresentationJob:
    """Update job status and optionally stage/checkpoint."""
    if status not in JOB_STATUSES:
        raise ValueError(f"Invalid status: {status}")

    job.status = status
    job.updated_at = datetime.now(timezone.utc)

    if stage:
        if stage not in VALID_STAGES:
            raise ValueError(f"Invalid stage: {stage}")
        job.current_stage = stage

    if checkpoint is not None:
        job.checkpoint = checkpoint

    db.add(job)
    db.commit()
    db.refresh(job)
    return job


def set_clarification_questions(
    db: Session,
    job: PresentationJob,
    questions: list[dict[str, Any]],
) -> PresentationJob:
    """Set clarification questions for a job."""
    job.clarification_questions = questions
    job.status = "clarification_required"
    job.updated_at = datetime.now(timezone.utc)
    db.add(job)
    db.commit()
    db.refresh(job)
    return job


def submit_clarification_answers(
    db: Session,
    job: PresentationJob,
    answers: dict[str, str],
    proceed: bool,
) -> PresentationJob:
    """Submit clarification answers."""
    checkpoint = job.checkpoint or {}
    checkpoint["clarification_answers"] = answers
    checkpoint["clarification_proceed"] = proceed

    if proceed:
        job.status = "queued"
        job.current_stage = "storyline_generation"
    else:
        job.status = "clarification_required"

    job.checkpoint = checkpoint
    job.updated_at = datetime.now(timezone.utc)
    db.add(job)
    db.commit()
    db.refresh(job)
    return job


def create_storyline(
    db: Session,
    job: PresentationJob,
    content: dict[str, Any],
) -> Storyline:
    """Create a new storyline for a job."""
    # Get max version
    max_version = (
        db.query(Storyline.version)
        .filter(Storyline.job_id == job.id)
        .order_by(Storyline.version.desc())
        .first()
    )
    version = (max_version[0] if max_version else 0) + 1

    storyline = Storyline(
        job_id=job.id,
        version=version,
        content=content,
        status="draft",
    )
    db.add(storyline)
    db.commit()
    db.refresh(storyline)

    _log_audit(db, job.user_id, job.id, "storyline_created", {"version": version})
    return storyline


def get_storyline(db: Session, storyline_id: uuid.UUID) -> Storyline | None:
    """Get a storyline by ID."""
    return db.query(Storyline).filter(Storyline.id == storyline_id).first()


def get_job_storyline(db: Session, job_id: uuid.UUID) -> Storyline | None:
    """Get the latest storyline for a job."""
    return (
        db.query(Storyline)
        .filter(Storyline.job_id == job_id)
        .order_by(Storyline.version.desc())
        .first()
    )


def update_storyline(
    db: Session,
    storyline: Storyline,
    content: dict[str, Any],
) -> Storyline:
    """Update storyline content."""
    storyline.content = content
    storyline.updated_at = datetime.now(timezone.utc)
    db.add(storyline)
    db.commit()
    db.refresh(storyline)
    return storyline


def create_slide_specs(
    db: Session,
    storyline: Storyline,
    slides_data: list[dict[str, Any]],
) -> list[SlideSpec]:
    """Create slide specifications for a storyline."""
    slides = []
    for position, slide_data in enumerate(slides_data, start=1):
        slide = SlideSpec(
            storyline_id=storyline.id,
            position=position,
            purpose=slide_data.get("purpose", ""),
            headline=slide_data.get("headline", ""),
            takeaway=slide_data.get("takeaway", ""),
            supporting_content=slide_data.get("supporting_content", []),
            is_locked=slide_data.get("is_locked", False),
        )
        db.add(slide)
        slides.append(slide)

    db.commit()
    for slide in slides:
        db.refresh(slide)
    return slides


def get_slide_spec(db: Session, slide_id: uuid.UUID) -> SlideSpec | None:
    """Get a slide specification by ID."""
    return db.query(SlideSpec).filter(SlideSpec.id == slide_id).first()


def update_slide_lock(
    db: Session,
    slide: SlideSpec,
    is_locked: bool,
) -> SlideSpec:
    """Update slide lock state."""
    slide.is_locked = is_locked
    slide.updated_at = datetime.now(timezone.utc)
    db.add(slide)
    db.commit()
    db.refresh(slide)
    return slide


def create_element_spec(
    db: Session,
    slide: SlideSpec,
    element_kind: str,
    content: dict[str, Any],
    component_manifest_id: uuid.UUID | None = None,
    source_reference_ids: list[str] | None = None,
) -> ElementSpec:
    """Create an element specification."""
    element = ElementSpec(
        slide_spec_id=slide.id,
        component_manifest_id=component_manifest_id,
        element_kind=element_kind,
        content=content,
        source_reference_ids=source_reference_ids or [],
        is_locked=False,
    )
    db.add(element)
    db.commit()
    db.refresh(element)
    return element


def get_element_spec(db: Session, element_id: uuid.UUID) -> ElementSpec | None:
    """Get an element specification by ID."""
    return db.query(ElementSpec).filter(ElementSpec.id == element_id).first()


def update_element_spec(
    db: Session,
    element: ElementSpec,
    content: dict[str, Any] | None = None,
    is_locked: bool | None = None,
) -> ElementSpec:
    """Update an element specification."""
    if content is not None:
        element.content = content
    if is_locked is not None:
        element.is_locked = is_locked
    element.updated_at = datetime.now(timezone.utc)
    db.add(element)
    db.commit()
    db.refresh(element)
    return element


def create_artifact(
    db: Session,
    job: PresentationJob,
    version: int,
    format: str,
    file_data: bytes,
    change_summary: str = "",
    generation_manifest: dict[str, Any] | None = None,
) -> PresentationArtifact:
    """Create a presentation artifact."""
    artifact = PresentationArtifact(
        job_id=job.id,
        version=version,
        format=format,
        file_data=file_data,
        change_summary=change_summary,
        generation_manifest=generation_manifest or {},
        approval_status="pending",
    )
    db.add(artifact)
    db.commit()
    db.refresh(artifact)

    _log_audit(db, job.user_id, job.id, "artifact_created", {"version": version, "format": format})
    return artifact


def get_artifact(db: Session, artifact_id: uuid.UUID) -> PresentationArtifact | None:
    """Get an artifact by ID."""
    return db.query(PresentationArtifact).filter(PresentationArtifact.id == artifact_id).first()


def get_job_artifacts(db: Session, job_id: uuid.UUID) -> list[PresentationArtifact]:
    """Get all artifacts for a job."""
    return (
        db.query(PresentationArtifact)
        .filter(PresentationArtifact.job_id == job_id)
        .order_by(PresentationArtifact.version.desc())
        .all()
    )


def approve_artifact(
    db: Session,
    artifact: PresentationArtifact,
    approved_by: uuid.UUID,
) -> PresentationArtifact:
    """Approve an artifact."""
    artifact.approval_status = "approved"
    artifact.approved_by = approved_by
    db.add(artifact)
    db.commit()
    db.refresh(artifact)

    _log_audit(db, approved_by, artifact.job_id, "artifact_approved", {"artifact_id": str(artifact.id)})
    return artifact


def create_qa_result(
    db: Session,
    job: PresentationJob,
    status: str,
    findings: list[dict[str, Any]],
    artifact_id: uuid.UUID | None = None,
) -> QAResult:
    """Create a QA result."""
    qa_result = QAResult(
        job_id=job.id,
        artifact_id=artifact_id,
        status=status,
        findings=findings,
    )
    db.add(qa_result)
    db.commit()
    db.refresh(qa_result)
    return qa_result


def get_qa_result(db: Session, job_id: uuid.UUID) -> QAResult | None:
    """Get the latest QA result for a job."""
    return (
        db.query(QAResult)
        .filter(QAResult.job_id == job_id)
        .order_by(QAResult.created_at.desc())
        .first()
    )


def create_fact(
    db: Session,
    job: PresentationJob,
    claim: str,
    value: dict[str, Any],
    fact_kind: str,
    unit: str | None = None,
    confidence: float | None = None,
    source_reference_ids: list[str] | None = None,
) -> Fact:
    """Create a fact record."""
    fact = Fact(
        job_id=job.id,
        claim=claim,
        value=value,
        unit=unit,
        fact_kind=fact_kind,
        confidence=confidence,
        source_reference_ids=source_reference_ids or [],
        review_status="unreviewed",
    )
    db.add(fact)
    db.commit()
    db.refresh(fact)
    return fact


def get_fact(db: Session, fact_id: uuid.UUID) -> Fact | None:
    """Get a fact by ID."""
    return db.query(Fact).filter(Fact.id == fact_id).first()


def update_fact_review(
    db: Session,
    fact: Fact,
    decision: str,
) -> Fact:
    """Update fact review status."""
    fact.review_status = decision
    db.add(fact)
    db.commit()
    db.refresh(fact)
    return fact


def create_theme_profile(
    db: Session,
    job: PresentationJob,
    profile_data: dict[str, Any],
    source_asset_id: uuid.UUID | None = None,
) -> ThemeProfile:
    """Create a theme profile."""
    profile = ThemeProfile(
        job_id=job.id,
        source_asset_id=source_asset_id,
        profile_version=1,
        profile_data=profile_data,
        confirmation_status="pending",
    )
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile


def get_theme_profile(db: Session, profile_id: uuid.UUID) -> ThemeProfile | None:
    """Get a theme profile by ID."""
    return db.query(ThemeProfile).filter(ThemeProfile.id == profile_id).first()


def get_job_theme_profile(db: Session, job_id: uuid.UUID) -> ThemeProfile | None:
    """Get the theme profile for a job."""
    return db.query(ThemeProfile).filter(ThemeProfile.job_id == job_id).first()


def confirm_theme_profile(
    db: Session,
    profile: ThemeProfile,
    confirmed: bool,
) -> ThemeProfile:
    """Confirm or reject a theme profile."""
    profile.confirmation_status = "confirmed" if confirmed else "rejected"
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile


def _log_audit(
    db: Session,
    user_id: uuid.UUID | None,
    job_id: uuid.UUID | None,
    event_type: str,
    event_data: dict[str, Any],
) -> None:
    """Log an audit event."""
    try:
        event = AuditEvent(
            user_id=user_id,
            job_id=job_id,
            event_type=event_type,
            event_data=event_data,
        )
        db.add(event)
        db.commit()
    except Exception as exc:
        logger.warning("Failed to log audit event: %s", exc)
        db.rollback()
