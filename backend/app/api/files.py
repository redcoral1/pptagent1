import logging
import uuid
from typing import Any

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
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

router = APIRouter(tags=["files"])


@router.post(
    "/projects/{project_id}/template",
    response_model=dict[str, Any],
    status_code=status.HTTP_201_CREATED,
)
def upload_template(
    project_id: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    Upload and validate the single project template.
    
    Accepts one .pptx file as the project template.
    """
    from app.models import FileAsset, Project

    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    existing_template = (
        db.query(FileAsset)
        .filter(FileAsset.project_id == project_id, FileAsset.role == "template")
        .first()
    )
    if existing_template:
        raise HTTPException(
            status_code=400,
            detail="Template already exists for this project",
        )

    if not file.filename:
        raise HTTPException(status_code=400, detail="No filename provided")

    if not file.filename.lower().endswith(".pptx"):
        raise HTTPException(
            status_code=400,
            detail="Invalid file type. Only .pptx files are accepted as templates",
        )

    file.file.seek(0)
    content = file.file.read()
    file_size = len(content)

    if file_size == 0:
        raise HTTPException(status_code=400, detail="Empty file uploaded")

    if file_size > settings.max_file_size_bytes:
        raise HTTPException(
            status_code=413,
            detail=f"File size {file_size} exceeds maximum allowed {settings.max_file_size_bytes}",
        )

    import hashlib

    sha256_hash = hashlib.sha256(content).hexdigest()

    duplicate = (
        db.query(FileAsset)
        .filter(FileAsset.project_id == project_id, FileAsset.sha256 == sha256_hash)
        .first()
    )
    if duplicate:
        raise HTTPException(
            status_code=400,
            detail="Duplicate file detected",
        )

    file_id = uuid.uuid4()
    storage_path = f"{project_id}/{file_id}.pptx"

    import os
    full_storage_path = os.path.join(settings.storage_base_path, storage_path)
    os.makedirs(os.path.dirname(full_storage_path), exist_ok=True)
    with open(full_storage_path, "wb") as f:
        f.write(content)

    file_asset = FileAsset(
        id=file_id,
        project_id=project_id,
        role="template",
        original_name=file.filename,
        media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation",
        sha256=sha256_hash,
        size_bytes=file_size,
        storage_path=storage_path,
        processing_status="uploaded",
        warning=None,
        page_count=None,
    )
    db.add(file_asset)
    db.commit()
    db.refresh(file_asset)

    return {
        "id": str(file_asset.id),
        "role": file_asset.role,
        "original_name": file_asset.original_name,
        "media_type": file_asset.media_type,
        "size_bytes": file_asset.size_bytes,
        "processing_status": file_asset.processing_status,
        "created_at": file_asset.created_at.isoformat() if file_asset.created_at else None,
        "warning": file_asset.warning,
        "page_count": file_asset.page_count,
    }


@router.post(
    "/projects/{project_id}/sources",
    response_model=dict[str, Any],
    status_code=status.HTTP_201_CREATED,
)
def upload_sources(
    project_id: str,
    files: list[UploadFile] = File(...),
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    Upload and validate source files.
    
    Accepts multiple .pptx or .docx files as project sources.
    """
    from app.models import FileAsset, Project

    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    existing_sources = (
        db.query(FileAsset)
        .filter(FileAsset.project_id == project_id, FileAsset.role == "source")
        .count()
    )
    if existing_sources + len(files) > settings.max_source_files:
        raise HTTPException(
            status_code=400,
            detail=f"Source file limit exceeded. Maximum {settings.max_source_files} source files allowed per project",
        )

    uploaded_files: list[dict[str, Any]] = []
    import hashlib
    import os

    for upload_file in files:
        if not upload_file.filename:
            continue

        lower_filename = upload_file.filename.lower()
        if not (lower_filename.endswith(".pptx") or lower_filename.endswith(".docx")):
            raise HTTPException(
                status_code=400,
                detail=f"Invalid file type for {upload_file.filename}. Only .pptx and .docx files are accepted as sources",
            )

        upload_file.file.seek(0)
        content = upload_file.file.read()
        file_size = len(content)

        if file_size == 0:
            raise HTTPException(status_code=400, detail=f"Empty file uploaded: {upload_file.filename}")

        if file_size > settings.max_file_size_bytes:
            raise HTTPException(
                status_code=413,
                detail=f"File {upload_file.filename} size {file_size} exceeds maximum allowed {settings.max_file_size_bytes}",
            )

        sha256_hash = hashlib.sha256(content).hexdigest()

        duplicate = (
            db.query(FileAsset)
            .filter(FileAsset.project_id == project_id, FileAsset.sha256 == sha256_hash)
            .first()
        )
        if duplicate:
            raise HTTPException(
                status_code=400,
                detail=f"Duplicate file detected: {upload_file.filename}",
            )

        file_id = uuid.uuid4()
        extension = ".pptx" if lower_filename.endswith(".pptx") else ".docx"
        storage_path = f"{project_id}/{file_id}{extension}"

        full_storage_path = os.path.join(settings.storage_base_path, storage_path)
        os.makedirs(os.path.dirname(full_storage_path), exist_ok=True)
        with open(full_storage_path, "wb") as f:
            f.write(content)

        media_type = (
            "application/vnd.openxmlformats-officedocument.presentationml.presentation"
            if extension == ".pptx"
            else "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )

        file_asset = FileAsset(
            id=file_id,
            project_id=project_id,
            role="source",
            original_name=upload_file.filename,
            media_type=media_type,
            sha256=sha256_hash,
            size_bytes=file_size,
            storage_path=storage_path,
            processing_status="uploaded",
            warning=None,
            page_count=None,
        )
        db.add(file_asset)
        uploaded_files.append({
            "id": str(file_id),
            "role": "source",
            "original_name": upload_file.filename,
            "media_type": media_type,
            "size_bytes": file_size,
            "processing_status": "uploaded",
            "created_at": None,
            "warning": None,
            "page_count": None,
        })

    db.commit()

    return {
        "items": uploaded_files,
        "total": len(uploaded_files),
    }
