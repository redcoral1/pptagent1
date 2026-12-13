from fastapi import APIRouter, Depends, HTTPException, status, Query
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
from app.models import (
    GenerationRun,
    Project,
    SlidePlan,
    SlidePlanItem,
    SlideLayoutMapping,
    Conflict,
    OutputArtifact,
    GeneratedSlide,
)
from app.schemas import (
    WorkflowRunCreate,
    WorkflowRunResponse,
    ErrorResponse,
)
import uuid
from datetime import datetime
from typing import Any

router = APIRouter()


@router.get("/projects/{project_id}/runs")
def list_runs(
    project_id: uuid.UUID,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """List generation runs for a project."""
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    runs = (
        db.query(GenerationRun)
        .filter(GenerationRun.project_id == project_id)
        .order_by(GenerationRun.created_at.desc())
        .all()
    )
    
    return {
        "items": [
            {
                "id": str(run.id),
                "project_id": str(run.project_id),
                "plan_id": str(run.plan_id),
                "status": run.status,
                "stage": run.stage,
                "attempt_count": run.attempt_count,
                "started_at": run.started_at.isoformat() if run.started_at else None,
                "completed_at": run.completed_at.isoformat() if run.completed_at else None,
                "last_error": run.last_error,
                "created_at": run.created_at.isoformat() if run.created_at else None,
            }
            for run in runs
        ],
        "total": len(runs),
    }


@router.get("/projects/{project_id}/runs/{run_id}")
def get_run(
    project_id: uuid.UUID,
    run_id: uuid.UUID,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """Get a specific generation run."""
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    run = (
        db.query(GenerationRun)
        .filter(GenerationRun.id == run_id, GenerationRun.project_id == project_id)
        .first()
    )
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")
    
    return {
        "id": str(run.id),
        "project_id": str(run.project_id),
        "plan_id": str(run.plan_id),
        "status": run.status,
        "stage": run.stage,
        "attempt_count": run.attempt_count,
        "started_at": run.started_at.isoformat() if run.started_at else None,
        "completed_at": run.completed_at.isoformat() if run.completed_at else None,
        "last_error": run.last_error,
        "selected_slide_ids": run.selected_slide_ids or [],
        "configuration": run.configuration or {},
        "created_at": run.created_at.isoformat() if run.created_at else None,
        "updated_at": run.updated_at.isoformat() if run.updated_at else None,
    }


@router.get("/projects/{project_id}/runs/{run_id}/slides")
def list_run_slides(
    project_id: uuid.UUID,
    run_id: uuid.UUID,
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """List generated slides for a run."""
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    run = (
        db.query(GenerationRun)
        .filter(GenerationRun.id == run_id, GenerationRun.project_id == project_id)
        .first()
    )
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")
    
    slides = (
        db.query(GeneratedSlide)
        .filter(GeneratedSlide.generation_run_id == run_id)
        .order_by(GeneratedSlide.sequence)
        .all()
    )
    
    return {
        "items": [
            {
                "id": str(slide.id),
                "generation_run_id": str(slide.generation_run_id),
                "plan_item_id": str(slide.plan_item_id),
                "sequence": slide.sequence,
                "title": slide.title,
                "storage_path": slide.storage_path,
                "status": slide.status,
                "created_at": slide.created_at.isoformat() if slide.created_at else None,
                "updated_at": slide.updated_at.isoformat() if slide.updated_at else None,
            }
            for slide in slides
        ],
        "total": len(slides),
    }


@router.post("/projects/{project_id}/generate", response_model=WorkflowRunResponse, responses={
    409: {"model": ErrorResponse},
})
def start_generation(project_id: uuid.UUID, db: Session = Depends(get_db)):
    """Start generation from an approved outline."""
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    # Check for approved plan
    approved_plan = (
        db.query(SlidePlan)
        .filter(SlidePlan.project_id == project_id, SlidePlan.status == "approved")
        .order_by(SlidePlan.version.desc())
        .first()
    )
    if not approved_plan:
        raise HTTPException(
            status_code=409,
            detail="Outline approval is missing. An approved outline is required before generation."
        )
    
    # Check for unresolved conflicts
    unresolved_conflicts = (
        db.query(Conflict)
        .filter(Conflict.project_id == project_id, Conflict.status == "unresolved")
        .count()
    )
    if unresolved_conflicts > 0:
        raise HTTPException(
            status_code=409,
            detail=f"{unresolved_conflicts} unresolved conflicts must be resolved before generation."
        )
    
    # Check for required mappings
    plan_items = (
        db.query(SlidePlanItem)
        .filter(SlidePlanItem.plan_id == approved_plan.id)
        .all()
    )
    plan_item_ids = [item.id for item in plan_items]
    
    if plan_item_ids:
        mapped_count = (
            db.query(SlideLayoutMapping)
            .filter(SlideLayoutMapping.plan_item_id.in_(plan_item_ids))
            .count()
        )
        if mapped_count < len(plan_item_ids):
            raise HTTPException(
                status_code=409,
                detail="Required layout mapping is missing for one or more planned slides."
            )
    
    # Create generation run
    run = GenerationRun(
        project_id=project_id,
        plan_id=approved_plan.id,
        status="queued",
        stage="initialization",
        attempt_count=0,
        selected_slide_ids=[],
        configuration={},
    )
    db.add(run)
    db.commit()
    db.refresh(run)
    
    return WorkflowRunResponse(
        id=run.id,
        project_id=run.project_id,
        status=run.status,
        stage=run.stage,
        attempt_count=run.attempt_count,
        started_at=run.started_at,
        completed_at=run.completed_at,
        last_error=run.last_error,
    )


@router.post("/projects/{project_id}/slides/{slide_id}/regenerate", response_model=WorkflowRunResponse, responses={
    404: {"model": ErrorResponse},
})
def regenerate_slide(
    project_id: uuid.UUID,
    slide_id: uuid.UUID,
    update_dependent_slides: bool = Query(...),
    change_instruction: str | None = Query(None),
    db: Session = Depends(get_db),
):
    """Regenerate a selected slide while preserving unaffected slides."""
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    # Find the generated slide
    slide = (
        db.query(GeneratedSlide)
        .join(GenerationRun)
        .filter(GeneratedSlide.id == slide_id, GenerationRun.project_id == project_id)
        .first()
    )
    if not slide:
        raise HTTPException(status_code=404, detail="Slide not found")
    
    # Get the latest approved plan
    approved_plan = (
        db.query(SlidePlan)
        .filter(SlidePlan.project_id == project_id, SlidePlan.status == "approved")
        .order_by(SlidePlan.version.desc())
        .first()
    )
    if not approved_plan:
        raise HTTPException(status_code=409, detail="No approved plan found")
    
    # Create regeneration run
    run = GenerationRun(
        project_id=project_id,
        plan_id=approved_plan.id,
        status="queued",
        stage="regeneration",
        attempt_count=0,
        selected_slide_ids=[slide_id],
        configuration={
            "update_dependent_slides": update_dependent_slides,
            "change_instruction": change_instruction,
        },
    )
    db.add(run)
    db.commit()
    db.refresh(run)
    
    return WorkflowRunResponse(
        id=run.id,
        project_id=run.project_id,
        status=run.status,
        stage=run.stage,
        attempt_count=run.attempt_count,
        started_at=run.started_at,
        completed_at=run.completed_at,
        last_error=run.last_error,
    )
