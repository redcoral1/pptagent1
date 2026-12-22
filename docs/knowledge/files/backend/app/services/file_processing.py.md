---
type: Source File
title: backend/app/services/file_processing.py
description: Detects and validates uploaded source and template files and manages their stored asset records and extracted content.
resource: backend/app/services/file_processing.py
tags:
- python
- business-logic-service
role: Business logic (service)
language: python
lines: 224
symbols: 9
source_sha256: 08468ba9788de0f09dc57b0192cfa2915d7425c00c9a1a50adac7ef9d4653f0b
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Detects and validates uploaded source and template files and manages their stored asset records and extracted content.

# Functions and classes

### `detect_media_type` — function · line 52

```
def detect_media_type(filename: str, content: bytes) -> str
```

Uses a filename and file bytes to detect and return the file’s media type.

### `compute_sha256` — function · line 87

```
def compute_sha256(content: bytes) -> str
```

Uses file bytes to compute and return their SHA-256 hexadecimal digest.

### `validate_source_file` — function · line 92

```
def validate_source_file(filename: str, content: bytes, asset_kind: str) -> dict[str, Any]
```

Uses a filename, file bytes, and asset kind to return validation status, detected media type, SHA-256 digest, byte size, and validation errors.

### `create_source_asset` — function · line 135

```
def create_source_asset(db: Session, job_id: str, uploaded_by: str, asset_kind: str, filename: str, content: bytes) -> SourceAsset
```

Uses a database session, job and uploader IDs, asset kind, filename, and file bytes to validate and store a source asset, then returns its record.

### `get_source_asset` — function · line 173

```
def get_source_asset(db: Session, asset_id: str) -> SourceAsset | None
```

Uses a database session and asset ID to return the matching source asset or None.

### `get_job_source_assets` — function · line 178

```
def get_job_source_assets(db: Session, job_id: str) -> list[SourceAsset]
```

Uses a database session and job ID to return the source assets associated with that job.

### `update_extraction_content` — function · line 183

```
def update_extraction_content(db: Session, asset_id: str, extracted_content: dict[str, Any]) -> SourceAsset | None
```

Updates a source asset’s extracted content using the supplied database session, asset, and content data.

### `check_file_password_protection` — function · line 198

```
def check_file_password_protection(content: bytes, media_type: str) -> bool
```

Checks the supplied file data for password protection and returns the result.

### `get_file_summary` — function · line 214

```
def get_file_summary(asset: SourceAsset) -> dict[str, Any]
```

Uses a source asset to return a summary of its file and extraction information.

# Dependencies

Project files this file uses:

- [backend/app/models/source.py](/files/backend/app/models/source.py.md)

Libraries: `hashlib`, `logging`, `mimetypes`, `typing`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
