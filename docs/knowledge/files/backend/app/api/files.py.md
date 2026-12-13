---
type: Source File
title: backend/app/api/files.py
description: This file provides endpoints for uploading a project’s PowerPoint template and source PowerPoint or Word files.
resource: backend/app/api/files.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 260
symbols: 2
source_sha256: 687576bf9d67ce97f520b4ee85a52c197663c1fab972640a6e5ccf55cccc1a43
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

This file provides endpoints for uploading a project’s PowerPoint template and source PowerPoint or Word files.

# Functions and classes

### `upload_template` — API endpoint · line 37

```
def upload_template(project_id: str, file: UploadFile=File(...), db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes a project ID, uploaded file, and database session, validates and stores one `.pptx` template with file metadata, and returns the saved asset or an HTTP error for invalid uploads or a missing project.

### `upload_sources` — API endpoint · line 145

```
def upload_sources(project_id: str, files: list[UploadFile]=File(...), db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes a project ID, multiple uploaded files, and a database session, validates and stores project source files in `.pptx` or `.docx` format, and returns uploaded-file details or an HTTP error for invalid uploads or a missing project.

# Dependencies

Project files this file uses:

- [backend/app/config.py](/files/backend/app/config.py.md)
- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `logging`, `uuid`, `typing`, `fastapi`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
