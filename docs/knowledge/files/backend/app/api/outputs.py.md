---
type: Source File
title: backend/app/api/outputs.py
description: Provides an endpoint for downloading ready presentation and traceability-report artifacts.
resource: backend/app/api/outputs.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 83
symbols: 1
source_sha256: c0531eebe9cb3742cb40a40c2ac9500180b93eb78dab07b39e8cf9f632d4218a
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Provides an endpoint for downloading ready presentation and traceability-report artifacts.

# Functions and classes

### `download_output` — API endpoint · line 34

```
def download_output(project_id: str, output_id: str, db: Session=Depends(get_db)) -> Any
```

Accepts a project ID, output ID, and database session, checks the project and artifact readiness and storage file, then returns the artifact as a file download with a type- and version-based filename or raises an HTTP error.

# Dependencies

Project files this file uses:

- [backend/app/config.py](/files/backend/app/config.py.md)
- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `logging`, `os`, `typing`, `fastapi`, `fastapi.responses`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
