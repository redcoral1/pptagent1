---
type: Source File
title: backend/app/api/projects.py
description: This file provides endpoints to list, create, retrieve, and delete presentation projects and their associated settings or assets.
resource: backend/app/api/projects.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 270
symbols: 4
source_sha256: 6208bed406fee6c37be2b197b4dbed800fd4ce2224cf114b6c8fc6d1b159ff8f
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

This file provides endpoints to list, create, retrieve, and delete presentation projects and their associated settings or assets.

# Functions and classes

### `list_projects` — API endpoint · line 33

```
def list_projects(db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes a database session and returns projects ordered by most recently updated with their workflow status.

### `create_project` — API endpoint · line 65

```
def create_project(name: str, settings: dict[str, Any], description: str | None=None, db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes a project name, settings dictionary, optional description, and database session, validates slide-count settings, creates the project and its settings, and returns the new project data.

### `get_project` — API endpoint · line 161

```
def get_project(project_id: str, db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes a project ID and database session and returns the project’s details, settings, files, and outputs, or a 404 error if the project is missing.

### `delete_project` — API endpoint · line 247

```
def delete_project(project_id: str, db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes a project ID and database session, deletes the matching project, and returns the deletion result or a 404 error if it is missing.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `logging`, `uuid`, `datetime`, `typing`, `fastapi`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
