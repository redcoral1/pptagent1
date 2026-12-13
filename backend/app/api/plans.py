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
from datetime import datetime

logger = logging.getLogger(__name__)

router = APIRouter(tags=["plans"])


@router.get("/projects/{project_id}/plan")
def get_plan(
    project_id: str,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    Get the current plan for a project.
    
    Returns the latest plan (draft or approved) with its items.
    """
    from app.models import Plan, Project, SlidePlanItem

    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    latest_plan = (
        db.query(Plan)
        .filter(Plan.project_id == project_id)
        .order_by(Plan.version.desc())
        .first()
    )
    
    if latest_plan is None:
        return {
            "id": None,
            "project_id": project_id,
            "version": 0,
            "status": None,
            "approved_at": None,
            "created_at": None,
            "items": [],
        }
    
    items = (
        db.query(SlidePlanItem)
        .filter(SlidePlanItem.plan_id == latest_plan.id)
        .order_by(SlidePlanItem.sequence)
        .all()
    )
    
    return {
        "id": str(latest_plan.id),
        "project_id": str(latest_plan.project_id),
        "version": latest_plan.version,
        "status": latest_plan.status,
        "approved_at": latest_plan.approved_at.isoformat() if latest_plan.approved_at else None,
        "created_at": latest_plan.created_at.isoformat() if latest_plan.created_at else None,
        "items": [
            {
                "id": str(item.id),
                "sequence": item.sequence,
                "title": item.title,
                "audience_takeaway": item.audience_takeaway,
                "supporting_points": item.supporting_points or [],
                "evidence_unit_ids": item.evidence_unit_ids or [],
                "visual_type": item.visual_type,
                "proposed_pattern_id": str(item.proposed_pattern_id) if item.proposed_pattern_id else None,
                "speaker_notes": item.speaker_notes,
                "requires_user_input": item.requires_user_input,
            }
            for item in items
        ],
    }


@router.post(
    "/projects/{project_id}/plan",
    response_model=dict[str, Any],
    status_code=status.HTTP_201_CREATED,
)
def create_plan(
    project_id: str,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    Create or refresh a proposed outline.
    
    Creates a new draft plan for the project.
    """
    from app.models import Plan, Project

    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    latest_plan = (
        db.query(Plan)
        .filter(Plan.project_id == project_id)
        .order_by(Plan.version.desc())
        .first()
    )
    next_version = (latest_plan.version + 1) if latest_plan else 1

    plan_id = uuid.uuid4()
    new_plan = Plan(
        id=plan_id,
        project_id=project_id,
        version=next_version,
        status="draft",
        approved_at=None,
    )
    db.add(new_plan)
    db.commit()
    db.refresh(new_plan)

    return {
        "id": str(new_plan.id),
        "project_id": str(new_plan.project_id),
        "version": new_plan.version,
        "status": new_plan.status,
        "approved_at": new_plan.approved_at.isoformat() if new_plan.approved_at else None,
        "created_at": new_plan.created_at.isoformat() if new_plan.created_at else None,
        "items": [],
    }


@router.put(
    "/projects/{project_id}/plan",
    response_model=dict[str, Any],
    status_code=status.HTTP_200_OK,
)
def update_plan(
    project_id: str,
    items: list[dict[str, Any]] = Body(...),
    approved: bool = Body(...),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    Save edited outline and approval state.
    
    Updates the draft plan with new items and optionally approves it.
    """
    from app.models import Plan, Project, SlidePlanItem

    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    draft_plan = (
        db.query(Plan)
        .filter(Plan.project_id == project_id, Plan.status == "draft")
        .order_by(Plan.version.desc())
        .first()
    )
    if draft_plan is None:
        raise HTTPException(status_code=404, detail="No draft plan found")

    db.query(SlidePlanItem).filter(SlidePlanItem.plan_id == draft_plan.id).delete()

    plan_items = []
    for idx, item_data in enumerate(items):
        item_id = uuid.uuid4()
        plan_item = SlidePlanItem(
            id=item_id,
            plan_id=draft_plan.id,
            sequence=idx + 1,
            title=item_data.get("title", ""),
            audience_takeaway=item_data.get("audience_takeaway", ""),
            supporting_points=item_data.get("supporting_points", []),
            evidence_unit_ids=item_data.get("evidence_unit_ids", []),
            visual_type=item_data.get("visual_type", ""),
            proposed_pattern_id=item_data.get("proposed_pattern_id"),
            speaker_notes=item_data.get("speaker_notes"),
            requires_user_input=item_data.get("requires_user_input", False),
        )
        db.add(plan_item)
        plan_items.append({
            "id": str(item_id),
            "sequence": idx + 1,
            "title": plan_item.title,
            "audience_takeaway": plan_item.audience_takeaway,
            "supporting_points": plan_item.supporting_points,
            "evidence_unit_ids": plan_item.evidence_unit_ids,
            "visual_type": plan_item.visual_type,
            "proposed_pattern_id": str(plan_item.proposed_pattern_id) if plan_item.proposed_pattern_id else None,
            "speaker_notes": plan_item.speaker_notes,
            "requires_user_input": plan_item.requires_user_input,
        })

    if approved:
        draft_plan.status = "approved"
        draft_plan.approved_at = datetime.utcnow()

    db.commit()
    db.refresh(draft_plan)

    return {
        "id": str(draft_plan.id),
        "project_id": str(draft_plan.project_id),
        "version": draft_plan.version,
        "status": draft_plan.status,
        "approved_at": draft_plan.approved_at.isoformat() if draft_plan.approved_at else None,
        "created_at": draft_plan.created_at.isoformat() if draft_plan.created_at else None,
        "items": plan_items,
    }
