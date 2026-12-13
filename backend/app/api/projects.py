import logging
import uuid
from datetime import datetime
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, status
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

logger = logging.getLogger(__name__)

router = APIRouter(tags=["projects"])


@router.get("/projects")
def list_projects(
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    List all projects.
    
    Returns a list of all projects with their workflow status.
    """
    from app.models import Project

    projects = db.query(Project).order_by(Project.updated_at.desc()).all()

    return {
        "items": [
            {
                "id": str(p.id),
                "name": p.name,
                "workflow_stage": p.workflow_stage,
                "status": p.status,
                "updated_at": p.updated_at.isoformat() if p.updated_at else None,
            }
            for p in projects
        ],
        "total": len(projects),
    }


@router.post(
    "/projects",
    response_model=dict[str, Any],
    status_code=status.HTTP_201_CREATED,
)
def create_project(
    name: str,
    settings: dict[str, Any],
    description: str | None = None,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    Create a new project with settings.
    
    Creates a project with the provided name, description, and generation settings.
    """
    from app.models import Project, ProjectSettings

    if not name or len(name.strip()) == 0:
        raise HTTPException(
            status_code=422,
            detail="Project name is required",
        )

    slide_count_min = settings.get("slide_count_min", 10)
    slide_count_max = settings.get("slide_count_max", 15)

    if slide_count_min < 1 or slide_count_min > 100:
        raise HTTPException(
            status_code=422,
            detail="slide_count_min must be between 1 and 100",
        )

    if slide_count_max < 1 or slide_count_max > 100:
        raise HTTPException(
            status_code=422,
            detail="slide_count_max must be between 1 and 100",
        )

    if slide_count_max < slide_count_min:
        raise HTTPException(
            status_code=422,
            detail="slide_count_max must be greater than or equal to slide_count_min",
        )

    project_id = uuid.uuid4()
    project = Project(
        id=project_id,
        name=name.strip(),
        description=description,
        workflow_stage="setup",
        status="active",
        last_error=None,
    )
    db.add(project)
    db.flush()

    settings_record = ProjectSettings(
        id=uuid.uuid4(),
        project_id=project_id,
        purpose=settings.get("purpose", ""),
        audience=settings.get("audience", ""),
        slide_count_min=slide_count_min,
        slide_count_max=slide_count_max,
        tone=settings.get("tone", "professional"),
        language=settings.get("language", "English"),
        presentation_type=settings.get("presentation_type", ""),
        must_include_topics=settings.get("must_include_topics", []),
        exclusions=settings.get("exclusions", []),
        appendix_preference=settings.get("appendix_preference", "optional"),
    )
    db.add(settings_record)
    db.commit()
    db.refresh(project)

    return {
        "id": str(project.id),
        "name": project.name,
        "description": project.description,
        "workflow_stage": project.workflow_stage,
        "status": project.status,
        "updated_at": project.updated_at.isoformat() if project.updated_at else None,
        "last_error": project.last_error,
        "settings": {
            "purpose": settings_record.purpose,
            "audience": settings_record.audience,
            "slide_count_min": settings_record.slide_count_min,
            "slide_count_max": settings_record.slide_count_max,
            "tone": settings_record.tone,
            "language": settings_record.language,
            "presentation_type": settings_record.presentation_type,
            "must_include_topics": settings_record.must_include_topics,
            "exclusions": settings_record.exclusions,
            "appendix_preference": settings_record.appendix_preference,
        },
        "files": [],
        "outputs": [],
    }


@router.get("/projects/{project_id}")
def get_project(
    project_id: str,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    Get project workflow status and outputs.
    
    Returns detailed information about a specific project.
    """
    from app.models import FileAsset, OutputArtifact, Project, ProjectSettings

    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    settings_record = (
        db.query(ProjectSettings)
        .filter(ProjectSettings.project_id == project_id)
        .first()
    )

    files = (
        db.query(FileAsset)
        .filter(FileAsset.project_id == project_id)
        .order_by(FileAsset.created_at.desc())
        .all()
    )

    outputs = (
        db.query(OutputArtifact)
        .filter(OutputArtifact.project_id == project_id)
        .order_by(OutputArtifact.created_at.desc())
        .all()
    )

    return {
        "id": str(project.id),
        "name": project.name,
        "description": project.description,
        "workflow_stage": project.workflow_stage,
        "status": project.status,
        "updated_at": project.updated_at.isoformat() if project.updated_at else None,
        "last_error": project.last_error,
        "settings": {
            "purpose": settings_record.purpose if settings_record else "",
            "audience": settings_record.audience if settings_record else "",
            "slide_count_min": settings_record.slide_count_min if settings_record else 10,
            "slide_count_max": settings_record.slide_count_max if settings_record else 15,
            "tone": settings_record.tone if settings_record else "professional",
            "language": settings_record.language if settings_record else "English",
            "presentation_type": settings_record.presentation_type if settings_record else "",
            "must_include_topics": settings_record.must_include_topics if settings_record else [],
            "exclusions": settings_record.exclusions if settings_record else [],
            "appendix_preference": settings_record.appendix_preference if settings_record else "optional",
        },
        "files": [
            {
                "id": str(f.id),
                "role": f.role,
                "original_name": f.original_name,
                "media_type": f.media_type,
                "size_bytes": f.size_bytes,
                "processing_status": f.processing_status,
                "created_at": f.created_at.isoformat() if f.created_at else None,
                "warning": f.warning,
                "page_count": f.page_count,
            }
            for f in files
        ],
        "outputs": [
            {
                "id": str(o.id),
                "artifact_type": o.artifact_type,
                "version_number": o.version_number,
                "readiness": o.readiness,
                "created_at": o.created_at.isoformat() if o.created_at else None,
            }
            for o in outputs
        ],
    }


@router.delete(
    "/projects/{project_id}",
    status_code=status.HTTP_202_ACCEPTED,
)
def delete_project(
    project_id: str,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    Delete project data.
    
    Marks the project for deletion (soft delete).
    """
    from app.models import Project

    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    project.status = "deletion_pending"
    project.workflow_stage = "deletion"
    db.commit()

    return {
        "project_id": project_id,
        "status": "deletion_pending",
    }
