from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Query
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

from sqlalchemy import and_, or_, func, Text as SqlText
from sqlalchemy.orm import Session

from app.database import get_db

router = APIRouter(tags=["content"])


@router.get("/projects/{project_id}/content")
def search_content(
    project_id: str,
    db: Session = Depends(get_db),
    query: str | None = Query(None),
    source_file_id: str | None = Query(None),
    topic: str | None = Query(None),
    content_type: str | None = Query(None),
    location: str | None = Query(None),
    date_from: str | None = Query(None),
    date_to: str | None = Query(None),
    extraction_status: str | None = Query(None),
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
) -> dict[str, Any]:
    """
    Search and filter extracted content for a project.
    
    Returns content units matching the provided filters with pagination.
    """
    from app.models import ContentUnit, FileAsset

    from app.models import Project
    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    content_query = db.query(ContentUnit).filter(ContentUnit.project_id == project_id)

    if source_file_id:
        content_query = content_query.filter(ContentUnit.source_file_id == source_file_id)

    if extraction_status:
        content_query = content_query.filter(ContentUnit.evidence_status == extraction_status)

    if content_type:
        content_query = content_query.filter(ContentUnit.source_type == content_type)

    if date_from:
        content_query = content_query.filter(ContentUnit.source_date >= date_from)

    if date_to:
        content_query = content_query.filter(ContentUnit.source_date <= date_to)

    if query:
        search_pattern = f"%{query}%"
        content_query = content_query.filter(
            or_(
                ContentUnit.extracted_text.ilike(search_pattern),
                ContentUnit.structured_value.cast(SqlText).ilike(search_pattern),
            )
        )

    total = content_query.count()

    items = (
        content_query.order_by(ContentUnit.created_at.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )

    return {
        "items": [
            {
                "id": str(item.id),
                "source_file_id": str(item.source_file_id),
                "source_type": item.source_type,
                "location": item.location if item.location else {},
                "extracted_text": item.extracted_text,
                "structured_value": item.structured_value if item.structured_value else {},
                "extraction_confidence": float(item.extraction_confidence) if item.extraction_confidence is not None else None,
                "source_date": str(item.source_date) if item.source_date else None,
                "topic_names": [],
                "evidence_status": item.evidence_status,
                "duplicate_of_id": str(item.duplicate_of_id) if item.duplicate_of_id else None,
                "omission_reason": item.omission_reason,
            }
            for item in items
        ],
        "total": total,
        "limit": limit,
        "offset": offset,
    }
