---
type: Source File
title: backend/app/api/workflow.py
description: This file provides project workflow endpoints for starting extraction and classification, reviewing conflicts, and managing mappings.
resource: backend/app/api/workflow.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 339
symbols: 6
source_sha256: 2a87bd8523dcf1049b20552286b6506d8f37f1235f40be0fbab3829b3f381801
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

This file provides project workflow endpoints for starting extraction and classification, reviewing conflicts, and managing mappings.

# Functions and classes

### `start_extraction` — API endpoint · line 37

```
def start_extraction(project_id: str, db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes a project ID and database session, marks the project’s source files as extracting, and returns a queued extraction response or an HTTP error if the project or sources are missing.

### `start_classification` — API endpoint · line 81

```
def start_classification(project_id: str, db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes a project ID and database session, checks that content units exist, and returns a queued classification response or an HTTP error if the project or content is missing.

### `list_conflicts` — API endpoint · line 117

```
def list_conflicts(project_id: str, db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes a project ID and database session and returns that project’s conflicts ordered by severity, or a 404 error if the project is missing.

### `resolve_conflicts` — API endpoint · line 157

```
def resolve_conflicts(project_id: str, resolutions: list[dict[str, Any]]=Body(...), db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes a project ID, a list of resolution dictionaries, and a database session, applies valid resolutions to matching project conflicts, and returns the update result.

### `list_mappings` — API endpoint · line 221

```
def list_mappings(project_id: str, db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes a project ID and database session and returns the project’s saved mappings.

### `save_mappings` — API endpoint · line 264

```
def save_mappings(project_id: str, items: list[dict[str, Any]]=Body(...), db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes a project ID, mapping data, and a database session, saves mappings for the project, and returns the save result.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models.py](/files/backend/app/models.py.md)

Libraries: `logging`, `uuid`, `typing`, `fastapi`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
