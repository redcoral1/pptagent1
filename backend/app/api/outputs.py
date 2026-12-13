import logging
import os
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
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

from app.config import settings
from app.database import get_db

logger = logging.getLogger(__name__)

router = APIRouter(tags=["outputs"])


@router.get("/projects/{project_id}/outputs/{output_id}/download")
def download_output(
    project_id: str,
    output_id: str,
    db: Session = Depends(get_db),
) -> Any:
    """
    Download a validated presentation or traceability report.
    """
    from app.models import OutputArtifact, Project

    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    artifact = (
        db.query(OutputArtifact)
        .filter(OutputArtifact.id == output_id, OutputArtifact.project_id == project_id)
        .first()
    )
    if artifact is None:
        raise HTTPException(status_code=404, detail="Output artifact not found")

    if artifact.readiness != "ready":
        raise HTTPException(
            status_code=409,
            detail=f"Artifact is not ready for download. Current status: {artifact.readiness}",
        )

    file_path = os.path.join(settings.storage_base_path, artifact.storage_path)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Artifact file not found on storage")

    media_type = (
        "application/vnd.openxmlformats-officedocument.presentationml.presentation"
        if artifact.artifact_type == "pptx"
        else "application/json"
    )

    filename = (
        f"presentation_v{artifact.version_number}.pptx"
        if artifact.artifact_type == "pptx"
        else f"traceability_report_v{artifact.version_number}.json"
    )

    return FileResponse(
        path=file_path,
        media_type=media_type,
        filename=filename,
    )
