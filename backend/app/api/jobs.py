import logging
import uuid
from typing import Any, Literal

from fastapi import APIRouter, Depends, File, Form, HTTPException, Query, Response, UploadFile, status
from fastapi.responses import StreamingResponse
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

from app.database import get_db
from app.models.artifact import PresentationArtifact, QAResult
from app.models.presentation import PresentationJob
from app.models.source import Fact, SourceAsset, ThemeProfile
from app.models.storyline import ElementSpec, SlideSpec, Storyline
from app.schemas.job import (
    ApproveRequest,
    ArtifactListResponse,
    ArtifactResponse,
    ClarificationRequest,
    ElementResponse,
    ElementUpdate,
    GenerateRequest,
    JobResponse,
    QAResponse,
    RegenerateRequest,
    ReviewRequest,
    ReviewResponse,
    RetryRequest,
    SlideLockUpdate,
    SlideResponse,
    SourceResponse,
    StorylineResponse,
    StorylineUpdate,
    ThemeAnalyzeRequest,
    ThemeResponse,
)
from app.security import get_current_user
from app.services import file_processing
from app.services.job_orchestrator import (
    approve_artifact,
    create_fact,
    create_job,
    create_theme_profile,
    get_artifact,
    get_element_spec,
    get_fact,
    get_job,
    get_job_artifacts,
    get_job_theme_profile,
    get_qa_result,
    get_slide_spec,
    get_storyline,
    get_user_jobs,
    update_element_spec,
    update_fact_review,
    update_job_status,
    update_slide_lock,
    update_storyline,
)
from app.services.presentation_generation import (
    generate_presentation,
    generate_storyline,
    regenerate_content,
    retry_stage,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/jobs", tags=["jobs"])


@router.post(
    "",
    response_model=JobResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a presentation job from a brief",
)
def create_presentation_job(
    brief_data: dict[str, Any],
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> PresentationJob:
    """Create a new presentation job."""
    # Validate brief has required fields
    required_fields = [
        "objective",
        "audience",
        "topic",
        "intended_use",
        "tone",
        "language",
        "aspect_ratio",
        "output_format",
    ]
    missing = [f for f in required_fields if f not in brief_data]
    if missing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Missing required fields: {missing}",
        )

    # Validate slide_count or duration_minutes
    if not brief_data.get("slide_count") and not brief_data.get("duration_minutes"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Either slide_count or duration_minutes must be provided",
        )

    user_id = uuid.UUID(current_user["user_id"])
    job = create_job(db, user_id, brief_data)
    logger.info("Job created: %s by user %s", job.id, user_id)
    return job


@router.get(
    "/{job_id}",
    response_model=JobResponse,
    summary="Get an owned job, brief, status, and current stage",
)
def get_job_details(
    job_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> PresentationJob:
    """Get job details."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    # Check ownership
    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    return job


@router.post(
    "/{job_id}/sources",
    response_model=SourceResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Upload and validate a source file or presentation template",
)
async def upload_source(
    job_id: uuid.UUID,
    asset_kind: Literal["source", "template"] = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> SourceAsset:
    """Upload a source file or template."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    # Read file content
    content = await file.read()

    # Validate and create asset
    asset = file_processing.create_source_asset(
        db=db,
        job_id=str(job_id),
        uploaded_by=str(user_id),
        asset_kind=asset_kind,
        filename=file.filename or "uploaded_file",
        content=content,
    )

    if asset.validation_status == "rejected":
        logger.warning(
            "Source file rejected: %s - %s",
            file.filename,
            asset.validation_report.get("errors", []),
        )

    return asset


@router.post(
    "/{job_id}/sources/{asset_id}/review",
    response_model=ReviewResponse,
    summary="Record user review decisions for extracted facts",
)
def review_source(
    job_id: uuid.UUID,
    asset_id: uuid.UUID,
    data: ReviewRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Record review decisions for facts."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    # Update fact review statuses
    reviewed_count = 0
    for decision in data.fact_decisions:
        fact = get_fact(db, decision.fact_id)
        if fact and fact.job_id == job_id:
            update_fact_review(db, fact, decision.decision)
            reviewed_count += 1

    return {"reviewed_count": reviewed_count, "message": "Review decisions recorded"}


@router.post(
    "/{job_id}/template/analyze",
    response_model=ThemeResponse,
    summary="Analyze an uploaded template and create a profile for confirmation",
)
def analyze_template(
    job_id: uuid.UUID,
    data: ThemeAnalyzeRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> ThemeProfile:
    """Analyze a template and create theme profile."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    # Create placeholder theme profile
    # In production, this would analyze the actual template
    profile_data = {
        "dimensions": {"width": 13.33, "height": 7.5},
        "fonts": {"title": "Arial", "body": "Arial"},
        "colors": {"primary": "#000000", "secondary": "#666666"},
    }

    profile = create_theme_profile(db, job, profile_data, data.asset_id)
    return profile


@router.post(
    "/{job_id}/clarifications",
    response_model=JobResponse,
    summary="Answer clarification questions or explicitly proceed where supported",
)
def submit_clarifications(
    job_id: uuid.UUID,
    data: ClarificationRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> PresentationJob:
    """Submit clarification answers."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    from app.services.job_orchestrator import submit_clarification_answers

    job = submit_clarification_answers(db, job, data.answers, data.proceed)
    return job


@router.post(
    "/{job_id}/storyline/generate",
    response_model=JobResponse,
    status_code=status.HTTP_202_ACCEPTED,
    summary="Generate a grounded storyline and slide plan",
)
def generate_storyline_endpoint(
    job_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> PresentationJob:
    """Generate storyline for job."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    try:
        generate_storyline(db, job)
        db.refresh(job)
    except Exception as exc:
        logger.exception("Storyline generation failed")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Storyline generation failed: {exc}",
        )

    return job


@router.get(
    "/{job_id}/storyline",
    response_model=StorylineResponse,
    summary="Get the current storyline and ordered slide specifications",
)
def get_storyline_details(
    job_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> Storyline:
    """Get storyline for job."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    from app.services.job_orchestrator import get_job_storyline

    storyline = get_job_storyline(db, job_id)
    if not storyline:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Storyline not found",
        )

    return storyline


@router.put(
    "/{job_id}/storyline",
    response_model=StorylineResponse,
    summary="Save user-edited storyline and ordered slide plan",
)
def update_storyline_endpoint(
    job_id: uuid.UUID,
    data: StorylineUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> Storyline:
    """Update storyline content."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    storyline = get_storyline(db, job_id)
    if not storyline:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Storyline not found",
        )

    content = {
        "thesis": data.thesis,
        "sections": data.sections,
        "slides": [s.model_dump() for s in data.slides],
    }

    storyline = update_storyline(db, storyline, content)
    return storyline


@router.patch(
    "/{job_id}/slides/{slide_id}/lock",
    response_model=SlideResponse,
    summary="Set slide lock state",
)
def update_slide_lock_endpoint(
    job_id: uuid.UUID,
    slide_id: uuid.UUID,
    data: SlideLockUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> SlideSpec:
    """Update slide lock state."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    slide = get_slide_spec(db, slide_id)
    if not slide:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Slide not found",
        )

    slide = update_slide_lock(db, slide, data.is_locked)
    return slide


@router.patch(
    "/{job_id}/slides/{slide_id}/elements/{element_id}",
    response_model=ElementResponse,
    summary="Edit supported content for an owned slide element",
)
def update_element_endpoint(
    job_id: uuid.UUID,
    slide_id: uuid.UUID,
    element_id: uuid.UUID,
    data: ElementUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> ElementSpec:
    """Update element content."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    element = get_element_spec(db, element_id)
    if not element:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Element not found",
        )

    if element.is_locked:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Element is locked and cannot be edited",
        )

    element = update_element_spec(db, element, data.content, data.is_locked)
    return element


@router.post(
    "/{job_id}/generate",
    response_model=JobResponse,
    status_code=status.HTTP_202_ACCEPTED,
    summary="Start rendering the reviewed slide plan",
)
def generate_presentation_endpoint(
    job_id: uuid.UUID,
    data: GenerateRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> PresentationJob:
    """Generate presentation artifact."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    try:
        generate_presentation(db, job, data.scope)
        db.refresh(job)
    except Exception as exc:
        logger.exception("Presentation generation failed")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Generation failed: {exc}",
        )

    return job


@router.post(
    "/{job_id}/regenerate",
    response_model=JobResponse,
    status_code=status.HTTP_202_ACCEPTED,
    summary="Request element, slide, section, or deck regeneration",
)
def regenerate_presentation(
    job_id: uuid.UUID,
    data: RegenerateRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> PresentationJob:
    """Regenerate content."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    try:
        job = regenerate_content(db, job, data.scope, data.target_ids, data.instruction)
    except Exception as exc:
        logger.exception("Regeneration failed")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Regeneration failed: {exc}",
        )

    return job


@router.post(
    "/{job_id}/retry",
    response_model=JobResponse,
    status_code=status.HTTP_202_ACCEPTED,
    summary="Retry a recoverable failed stage from its saved checkpoint",
)
def retry_failed_stage(
    job_id: uuid.UUID,
    data: RetryRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> PresentationJob:
    """Retry a failed stage."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    try:
        job = retry_stage(db, job, data.stage)
    except Exception as exc:
        logger.exception("Retry failed")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Retry failed: {exc}",
        )

    return job


@router.get(
    "/{job_id}/qa",
    response_model=QAResponse,
    summary="Get quality status and findings",
)
def get_qa_status(
    job_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> QAResult:
    """Get QA results for job."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    qa_result = get_qa_result(db, job_id)
    if not qa_result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="QA results not found",
        )

    return qa_result


@router.post(
    "/{job_id}/approve",
    response_model=ArtifactResponse,
    summary="Approve an artifact when no unresolved critical QA defect blocks approval",
)
def approve_artifact_endpoint(
    job_id: uuid.UUID,
    data: ApproveRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> PresentationArtifact:
    """Approve an artifact."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    artifact = get_artifact(db, data.artifact_id)
    if not artifact or artifact.job_id != job_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Artifact not found",
        )

    # Check for blocking QA issues
    qa_result = get_qa_result(db, job_id)
    if qa_result and qa_result.status == "fail":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot approve artifact with critical QA defects",
        )

    artifact = approve_artifact(db, artifact, user_id)
    return artifact


@router.get(
    "/{job_id}/versions",
    response_model=ArtifactListResponse,
    summary="List owned job artifact versions and change summaries",
)
def list_artifact_versions(
    job_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> dict:
    """List artifact versions for job."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    artifacts = get_job_artifacts(db, job_id)
    return {"items": artifacts, "total": len(artifacts)}


@router.get(
    "/{job_id}/export",
    summary="Download an approved artifact and its generation manifest",
)
def export_artifact(
    job_id: uuid.UUID,
    format: Literal["pptx", "pdf"] = Query(...),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
) -> Response:
    """Export approved artifact."""
    job = get_job(db, job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    user_id = uuid.UUID(current_user["user_id"])
    if job.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    # Find approved artifact with matching format
    artifacts = get_job_artifacts(db, job_id)
    artifact = None
    for a in artifacts:
        if a.format == format and a.approval_status == "approved":
            artifact = a
            break

    if not artifact:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No approved artifact found for export",
        )

    # Get QA status
    qa_result = get_qa_result(db, job_id)
    qa_status = "pass" if not qa_result or qa_result.status != "fail" else "warning"

    media_type = (
        "application/vnd.openxmlformats-officedocument.presentationml.presentation"
        if format == "pptx"
        else "application/pdf"
    )

    return Response(
        content=artifact.file_data,
        media_type=media_type,
        headers={
            "Content-Disposition": f'attachment; filename="presentation.{format}"',
            "X-Generation-Manifest": str(artifact.generation_manifest),
            "X-QA-Status": qa_status,
        },
    )
