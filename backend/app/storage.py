import hashlib
import logging
import os
import shutil
from pathlib import Path
from typing import BinaryIO

from app.config import settings

logger = logging.getLogger(__name__)


def get_storage_path() -> Path:
    """Get the base storage path, creating it if necessary."""
    storage_path = Path(settings.storage_base_path)
    storage_path.mkdir(parents=True, exist_ok=True)
    return storage_path


def compute_sha256(file_content: bytes) -> str:
    """Compute SHA256 hash of file content."""
    return hashlib.sha256(file_content).hexdigest()


def compute_sha256_stream(file_stream: BinaryIO) -> str:
    """Compute SHA256 hash from a file stream."""
    sha256_hash = hashlib.sha256()
    for chunk in iter(lambda: file_stream.read(8192), b""):
        sha256_hash.update(chunk)
    file_stream.seek(0)
    return sha256_hash.hexdigest()


def save_file(project_id: str, file_id: str, file_content: bytes, extension: str) -> str:
    """
    Save a file to the storage location.
    
    Args:
        project_id: UUID of the project
        file_id: UUID for the file
        file_content: Raw file bytes
        extension: File extension including dot (e.g., '.pptx', '.docx')
    
    Returns:
        Relative storage path for the file
    """
    storage_path = get_storage_path()
    project_dir = storage_path / project_id
    project_dir.mkdir(parents=True, exist_ok=True)
    
    filename = f"{file_id}{extension}"
    file_path = project_dir / filename
    
    with open(file_path, "wb") as f:
        f.write(file_content)
    
    relative_path = f"{project_id}/{filename}"
    logger.info(f"Saved file to {relative_path}")
    return relative_path


def get_file_path(storage_path: str) -> Path:
    """
    Get the full filesystem path for a stored file.
    
    Args:
        storage_path: Relative path from the database
    
    Returns:
        Full Path object to the file
    """
    base_path = get_storage_path()
    return base_path / storage_path


def file_exists(storage_path: str) -> bool:
    """Check if a file exists at the given storage path."""
    full_path = get_file_path(storage_path)
    return full_path.exists() and full_path.is_file()


def read_file(storage_path: str) -> bytes:
    """
    Read file content from storage.
    
    Args:
        storage_path: Relative path from the database
    
    Returns:
        Raw file bytes
    
    Raises:
        FileNotFoundError: If file does not exist
    """
    full_path = get_file_path(storage_path)
    if not full_path.exists():
        raise FileNotFoundError(f"File not found: {storage_path}")
    
    with open(full_path, "rb") as f:
        return f.read()


def delete_file(storage_path: str) -> bool:
    """
    Delete a file from storage.
    
    Args:
        storage_path: Relative path from the database
    
    Returns:
        True if file was deleted, False if it didn't exist
    """
    full_path = get_file_path(storage_path)
    if full_path.exists():
        full_path.unlink()
        logger.info(f"Deleted file: {storage_path}")
        return True
    return False


def delete_project_files(project_id: str) -> int:
    """
    Delete all files for a project.
    
    Args:
        project_id: UUID of the project
    
    Returns:
        Number of files deleted
    """
    storage_path = get_storage_path()
    project_dir = storage_path / project_id
    
    if not project_dir.exists():
        return 0
    
    file_count = len(list(project_dir.glob("*")))
    shutil.rmtree(project_dir)
    logger.info(f"Deleted {file_count} files for project {project_id}")
    return file_count


def get_file_size(storage_path: str) -> int:
    """
    Get the size of a file in bytes.
    
    Args:
        storage_path: Relative path from the database
    
    Returns:
        File size in bytes, or 0 if file doesn't exist
    """
    full_path = get_file_path(storage_path)
    if full_path.exists():
        return full_path.stat().st_size
    return 0
