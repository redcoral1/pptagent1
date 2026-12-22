import hashlib
import logging
import mimetypes
from typing import Any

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

from app.models.source import SourceAsset

logger = logging.getLogger(__name__)

# Supported media types for source files
SUPPORTED_SOURCE_TYPES = {
    "application/pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",  # docx
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",  # xlsx
    "application/vnd.ms-excel",  # xls
    "text/csv",
    "text/plain",
    "application/json",
    "image/png",
    "image/jpeg",
    "image/gif",
    "image/webp",
}

# Supported media types for templates
SUPPORTED_TEMPLATE_TYPES = {
    "application/vnd.openxmlformats-officedocument.presentationml.presentation",  # pptx
}

# Maximum file size (50 MB)
MAX_FILE_SIZE_BYTES = 50 * 1024 * 1024


def detect_media_type(filename: str, content: bytes) -> str:
    """Detect the media type of a file based on filename and content."""
    # Try to detect from filename first
    mime_type, _ = mimetypes.guess_type(filename)
    if mime_type:
        return mime_type
    
    # Check magic bytes for common formats
    if content[:4] == b"%PDF":
        return "application/pdf"
    if content[:8] == b"PK\x03\x04":  # ZIP-based (docx, xlsx, pptx)
        if filename.lower().endswith(".docx"):
            return "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        if filename.lower().endswith(".xlsx"):
            return "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        if filename.lower().endswith(".pptx"):
            return "application/vnd.openxmlformats-officedocument.presentationml.presentation"
        return "application/zip"
    if content[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":  # OLE (xls, ppt, doc)
        if filename.lower().endswith(".xls"):
            return "application/vnd.ms-excel"
        return "application/octet-stream"
    if content[:4] == b"\x89PNG":
        return "image/png"
    if content[:3] == b"GIF":
        return "image/gif"
    if content[:4] == b"RIFF" and content[8:12] == b"WEBP":
        return "image/webp"
    if content[:2] == b"\xff\xd8":
        return "image/jpeg"
    
    # Default to octet-stream
    return "application/octet-stream"


def compute_sha256(content: bytes) -> str:
    """Compute SHA-256 hash of file content."""
    return hashlib.sha256(content).hexdigest()


def validate_source_file(
    filename: str,
    content: bytes,
    asset_kind: str,
) -> dict[str, Any]:
    """Validate an uploaded file.
    
    Returns a dict with:
    - valid: bool
    - media_type: str
    - file_sha256: str
    - file_size_bytes: int
    - errors: list[str]
    """
    errors = []
    
    file_size = len(content)
    file_sha256 = compute_sha256(content)
    media_type = detect_media_type(filename, content)
    
    # Check file size
    if file_size == 0:
        errors.append("File is empty")
    elif file_size > MAX_FILE_SIZE_BYTES:
        errors.append(f"File size {file_size} exceeds maximum {MAX_FILE_SIZE_BYTES} bytes")
    
    # Check media type based on asset kind
    if asset_kind == "source":
        if media_type not in SUPPORTED_SOURCE_TYPES:
            errors.append(f"Unsupported source file type: {media_type}")
    elif asset_kind == "template":
        if media_type not in SUPPORTED_TEMPLATE_TYPES:
            errors.append(f"Unsupported template file type: {media_type}")
    
    return {
        "valid": len(errors) == 0,
        "media_type": media_type,
        "file_sha256": file_sha256,
        "file_size_bytes": file_size,
        "errors": errors,
    }


def create_source_asset(
    db: Session,
    job_id: str,
    uploaded_by: str,
    asset_kind: str,
    filename: str,
    content: bytes,
) -> SourceAsset:
    """Create a SourceAsset record from uploaded file content."""
    validation_result = validate_source_file(filename, content, asset_kind)
    
    validation_status = "accepted" if validation_result["valid"] else "rejected"
    validation_report = {
        "errors": validation_result.get("errors", []),
        "warnings": [],
    }
    
    asset = SourceAsset(
        job_id=job_id,
        uploaded_by=uploaded_by,
        asset_kind=asset_kind,
        filename=filename,
        media_type=validation_result["media_type"],
        file_size_bytes=validation_result["file_size_bytes"],
        file_sha256=validation_result["file_sha256"],
        file_data=content,
        validation_status=validation_status,
        validation_report=validation_report,
        extracted_content={},
    )
    
    db.add(asset)
    db.commit()
    db.refresh(asset)
    
    return asset


def get_source_asset(db: Session, asset_id: str) -> SourceAsset | None:
    """Get a source asset by ID."""
    return db.query(SourceAsset).filter(SourceAsset.id == asset_id).first()


def get_job_source_assets(db: Session, job_id: str) -> list[SourceAsset]:
    """Get all source assets for a job."""
    return db.query(SourceAsset).filter(SourceAsset.job_id == job_id).all()


def update_extraction_content(
    db: Session,
    asset_id: str,
    extracted_content: dict[str, Any],
) -> SourceAsset | None:
    """Update the extracted content for a source asset."""
    asset = get_source_asset(db, asset_id)
    if asset:
        asset.extracted_content = extracted_content
        db.add(asset)
        db.commit()
        db.refresh(asset)
    return asset


def check_file_password_protection(content: bytes, media_type: str) -> bool:
    """Check if a file appears to be password protected.
    
    This is a basic check - actual password validation would require
    attempting to decrypt/parse the file.
    """
    # PDF password check (simplified)
    if media_type == "application/pdf":
        if b"/Encrypt" in content[:1024]:
            return True
    
    # Office documents would need actual library checks
    # For now, return False (not password protected)
    return False


def get_file_summary(asset: SourceAsset) -> dict[str, Any]:
    """Get a summary of a source asset for display."""
    return {
        "id": str(asset.id),
        "filename": asset.filename,
        "media_type": asset.media_type,
        "file_size_bytes": asset.file_size_bytes,
        "validation_status": asset.validation_status,
        "created_at": asset.created_at.isoformat() if asset.created_at else None,
    }
