import logging
from typing import Any
from uuid import UUID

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
from app.models.component import ComponentManifest
from app.schemas.job import ComponentManifestInput, ComponentResponse
from app.security import require_admin

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/admin", tags=["admin"])


@router.post(
    "/components",
    response_model=ComponentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a validated versioned component manifest",
)
def register_component(
    data: ComponentManifestInput,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_admin),
) -> ComponentManifest:
    """Register a new component manifest version."""
    # Validate manifest has required fields
    manifest = data.manifest
    required_keys = [
        "purpose",
        "suitability",
        "input_schema",
        "validation",
        "rendering_strategy",
        "editability",
        "accessibility",
        "fallback_behavior",
    ]
    missing_keys = [k for k in required_keys if k not in manifest]
    if missing_keys:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Manifest missing required keys: {missing_keys}",
        )

    # Check for existing name+version combination
    existing = (
        db.query(ComponentManifest)
        .filter(
            ComponentManifest.name == data.name,
            ComponentManifest.version == data.version,
        )
        .first()
    )
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Component {data.name} v{data.version} already exists",
        )

    component = ComponentManifest(
        name=data.name,
        version=data.version,
        manifest=manifest,
        is_active=True,
        created_by=current_user["user_id"],
    )
    db.add(component)
    db.commit()
    db.refresh(component)

    logger.info(
        "Component manifest registered: %s v%d by %s",
        data.name,
        data.version,
        current_user["user_id"],
    )

    return component
