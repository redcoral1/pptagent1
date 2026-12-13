import logging
import uuid
from typing import Any

from fastapi import APIRouter, Body, Depends, HTTPException, status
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
from app.models import Plan, SlidePlanItem

logger = logging.getLogger(__name__)

router = APIRouter(tags=["workflow"])


@router.post(
    "/projects/{project_id}/extraction",
    response_model=dict[str, Any],
    status_code=status.HTTP_202_ACCEPTED,
)
def start_extraction(
    project_id: str,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    Start source extraction.
    
    Initiates extraction of content from uploaded source files.
    """
    from app.models import FileAsset, Project

    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    source_files = (
        db.query(FileAsset)
        .filter(FileAsset.project_id == project_id, FileAsset.role == "source")
        .all()
    )
    if not source_files:
        raise HTTPException(
            status_code=409,
            detail="No source files found. Please upload source files first.",
        )

    for source_file in source_files:
        source_file.processing_status = "extracting"
    db.commit()

    return {
        "id": str(uuid.uuid4()),
        "project_id": project_id,
        "status": "queued",
        "stage": "extraction",
        "message": "Source extraction started",
    }


@router.post(
    "/projects/{project_id}/classification",
    response_model=dict[str, Any],
    status_code=status.HTTP_202_ACCEPTED,
)
def start_classification(
    project_id: str,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    Classify content, identify duplicates, and detect conflicts.
    
    Initiates classification of extracted content.
    """
    from app.models import ContentUnit, Project

    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    content_units = (
        db.query(ContentUnit)
        .filter(ContentUnit.project_id == project_id)
        .count()
    )
    if content_units == 0:
        raise HTTPException(
            status_code=409,
            detail="No content units found. Please run extraction first.",
        )

    return {
        "id": str(uuid.uuid4()),
        "project_id": project_id,
        "status": "queued",
        "stage": "classification",
        "message": "Content classification started",
    }


@router.get("/projects/{project_id}/conflicts")
def list_conflicts(
    project_id: str,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    List project content conflicts.
    
    Returns all detected conflicts for user review.
    """
    from app.models import Conflict, Project

    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    conflicts = (
        db.query(Conflict)
        .filter(Conflict.project_id == project_id)
        .order_by(Conflict.severity.desc())
        .all()
    )

    return {
        "items": [
            {
                "id": str(c.id),
                "metric": c.metric,
                "comparison_context": c.comparison_context if c.comparison_context else {},
                "content_unit_ids": c.content_unit_ids if c.content_unit_ids else [],
                "severity": c.severity,
                "status": c.status,
                "resolution": c.resolution,
            }
            for c in conflicts
        ],
        "total": len(conflicts),
    }


@router.put("/projects/{project_id}/conflicts")
def resolve_conflicts(
    project_id: str,
    resolutions: list[dict[str, Any]] = Body(...),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    Save conflict resolutions.
    
    Updates conflicts with user-provided resolutions.
    """
    from app.models import Conflict, Project

    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    updated_conflicts = []
    for resolution_data in resolutions:
        conflict_id = resolution_data.get("conflict_id")
        if not conflict_id:
            continue

        conflict = (
            db.query(Conflict)
            .filter(Conflict.id == conflict_id, Conflict.project_id == project_id)
            .first()
        )
        if conflict is None:
            continue

        resolution_type = resolution_data.get("resolution_type")
        if resolution_type not in ["select_evidence", "corrected_value", "precedence_rule"]:
            continue

        resolution_payload = {
            "resolution_type": resolution_type,
            "selected_content_unit_ids": resolution_data.get("selected_content_unit_ids", []),
            "corrected_value": resolution_data.get("corrected_value"),
            "precedence_rule": resolution_data.get("precedence_rule"),
        }

        conflict.status = "resolved"
        conflict.resolution = resolution_payload
        updated_conflicts.append(conflict)

    db.commit()

    return {
        "items": [
            {
                "id": str(c.id),
                "metric": c.metric,
                "comparison_context": c.comparison_context if c.comparison_context else {},
                "content_unit_ids": c.content_unit_ids if c.content_unit_ids else [],
                "severity": c.severity,
                "status": c.status,
                "resolution": c.resolution,
            }
            for c in updated_conflicts
        ],
    }


@router.get("/projects/{project_id}/mappings")
def list_mappings(
    project_id: str,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    List slide-to-template mappings.
    
    Returns all layout mappings for the project's planned slides.
    """
    from app.models import Project, SlideLayoutMapping

    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    mappings = (
        db.query(SlideLayoutMapping)
        .filter(SlideLayoutMapping.plan_item_id.in_(
            db.query(SlidePlanItem.id).filter(SlidePlanItem.plan_id.in_(
                db.query(Plan.id).filter(Plan.project_id == project_id)
            ))
        ))
        .all()
    )

    return {
        "items": [
            {
                "id": str(m.id),
                "plan_item_id": str(m.plan_item_id),
                "layout_id": str(m.layout_id),
                "pattern_id": str(m.pattern_id) if m.pattern_id else None,
                "reference_slide_id": m.reference_slide_id,
                "confidence": float(m.confidence) if m.confidence is not None else None,
                "rationale": m.rationale,
                "warning": m.warning,
            }
            for m in mappings
        ],
    }


@router.put("/projects/{project_id}/mappings")
def save_mappings(
    project_id: str,
    items: list[dict[str, Any]] = Body(...),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    Save layout choices for planned slides.
    
    Updates or creates layout mappings for plan items.
    """
    from app.models import Plan, Project, SlideLayoutMapping, SlidePlanItem

    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    updated_mappings = []
    for item_data in items:
        plan_item_id = item_data.get("plan_item_id")
        layout_id = item_data.get("layout_id")
        pattern_id = item_data.get("pattern_id")

        if not plan_item_id or not layout_id:
            continue

        plan_item = (
            db.query(SlidePlanItem)
            .filter(SlidePlanItem.id == plan_item_id)
            .first()
        )
        if plan_item is None:
            continue

        existing_mapping = (
            db.query(SlideLayoutMapping)
            .filter(SlideLayoutMapping.plan_item_id == plan_item_id)
            .first()
        )

        if existing_mapping:
            existing_mapping.layout_id = layout_id
            existing_mapping.pattern_id = pattern_id
            updated_mappings.append(existing_mapping)
        else:
            mapping_id = uuid.uuid4()
            new_mapping = SlideLayoutMapping(
                id=mapping_id,
                plan_item_id=plan_item_id,
                layout_id=layout_id,
                pattern_id=pattern_id,
                reference_slide_id=None,
                confidence=None,
                rationale=None,
                warning=None,
            )
            db.add(new_mapping)
            updated_mappings.append(new_mapping)

    db.commit()

    return {
        "items": [
            {
                "id": str(m.id),
                "plan_item_id": str(m.plan_item_id),
                "layout_id": str(m.layout_id),
                "pattern_id": str(m.pattern_id) if m.pattern_id else None,
                "reference_slide_id": m.reference_slide_id,
                "confidence": float(m.confidence) if m.confidence is not None else None,
                "rationale": m.rationale,
                "warning": m.warning,
            }
            for m in updated_mappings
        ],
    }
