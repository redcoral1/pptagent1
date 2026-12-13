import logging
import uuid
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

router = APIRouter(tags=["template"])


@router.post(
    "/projects/{project_id}/template-analysis",
    response_model=dict[str, Any],
    status_code=status.HTTP_202_ACCEPTED,
)
def start_template_analysis(
    project_id: str,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    Start or refresh template analysis.
    
    Initiates analysis of the uploaded template file.
    """
    from app.models import FileAsset, Project, TemplateProfile

    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    template_file = (
        db.query(FileAsset)
        .filter(FileAsset.project_id == project_id, FileAsset.role == "template")
        .first()
    )
    if template_file is None:
        raise HTTPException(
            status_code=409,
            detail="No template file found. Please upload a template first.",
        )

    if template_file.processing_status not in ["uploaded", "validated"]:
        raise HTTPException(
            status_code=409,
            detail=f"Template is currently in '{template_file.processing_status}' state and cannot be analyzed.",
        )

    existing_profile = (
        db.query(TemplateProfile)
        .filter(TemplateProfile.project_id == project_id)
        .first()
    )

    if existing_profile:
        existing_profile.analysis_status = "pending"
        db.commit()
        db.refresh(existing_profile)
        profile = existing_profile
    else:
        profile_id = uuid.uuid4()
        profile = TemplateProfile(
            id=profile_id,
            project_id=project_id,
            file_asset_id=template_file.id,
            slide_width=9144000,
            slide_height=6858000,
            theme_data={},
            masters_data=[],
            brand_elements=[],
            constraints=[],
            analysis_status="pending",
        )
        db.add(profile)
        db.commit()
        db.refresh(profile)

    return {
        "id": str(profile.id),
        "project_id": str(profile.project_id),
        "analysis_status": profile.analysis_status,
        "message": "Template analysis started",
    }


@router.get("/projects/{project_id}/template-analysis")
def get_template_profile(
    project_id: str,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    Retrieve template profile and patterns.
    
    Returns the analyzed template profile with layouts and patterns.
    """
    from app.models import (
        Pattern,
        Project,
        SlideMappingLayout,
        TemplateProfile,
    )

    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    profile = (
        db.query(TemplateProfile)
        .filter(TemplateProfile.project_id == project_id)
        .first()
    )
    if profile is None:
        raise HTTPException(
            status_code=404,
            detail="No template profile found. Please start template analysis first.",
        )

    layouts = (
        db.query(SlideMappingLayout)
        .filter(SlideMappingLayout.profile_id == profile.id)
        .order_by(SlideMappingLayout.layout_index)
        .all()
    )

    patterns = (
        db.query(Pattern)
        .filter(Pattern.profile_id == profile.id)
        .all()
    )

    return {
        "id": str(profile.id),
        "slide_width": float(profile.slide_width) if profile.slide_width else 0.0,
        "slide_height": float(profile.slide_height) if profile.slide_height else 0.0,
        "theme_data": profile.theme_data if profile.theme_data else {},
        "masters_data": profile.masters_data if profile.masters_data else [],
        "brand_elements": profile.brand_elements if profile.brand_elements else [],
        "constraints": profile.constraints if profile.constraints else [],
        "layouts": [
            {
                "id": str(layout.id),
                "layout_name": layout.layout_name,
                "layout_index": layout.layout_index,
                "placeholders": layout.placeholders if layout.placeholders else [],
                "reference_slide_id": layout.reference_slide_id,
                "confidence": float(layout.confidence) if layout.confidence is not None else None,
            }
            for layout in layouts
        ],
        "patterns": [
            {
                "id": str(pattern.id),
                "pattern_name": pattern.pattern_name,
                "communication_purpose": pattern.communication_purpose,
                "reference_slide_id": pattern.reference_slide_id,
                "layout_id": str(pattern.layout_id) if pattern.layout_id else None,
                "confidence": float(pattern.confidence) if pattern.confidence is not None else None,
                "rationale": pattern.rationale,
                "user_corrected": pattern.user_corrected,
            }
            for pattern in patterns
        ],
        "analysis_status": profile.analysis_status,
    }
