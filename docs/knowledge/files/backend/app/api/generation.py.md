---
type: Source File
title: backend/app/api/generation.py
description: This file exposes API endpoints for listing generation runs and slides, starting generation, and regenerating slides for a project.
resource: backend/app/api/generation.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 302
symbols: 5
source_sha256: 1e58475a26b0eaf318702bfaa2df37f30a7494a844b36d294a50de8d48db989c
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

This file exposes API endpoints for listing generation runs and slides, starting generation, and regenerating slides for a project.

# Functions and classes

### `list_runs` — API endpoint · line 43

```
def list_runs(project_id: uuid.UUID, db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes a project UUID and database session and returns its generation runs ordered newest first, or a 404 error if the project does not exist.

### `get_run` — API endpoint · line 80

```
def get_run(project_id: uuid.UUID, run_id: uuid.UUID, db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes project and run UUIDs plus a database session and returns the matching run’s status, configuration, selected slides, and timestamps, or a 404 error if the project or run is missing.

### `list_run_slides` — API endpoint · line 116

```
def list_run_slides(project_id: uuid.UUID, run_id: uuid.UUID, db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes project and run UUIDs plus a database session and returns the run’s generated slides ordered by sequence, or a 404 error if the project or run is missing.

### `start_generation` — API endpoint · line 163

```
def start_generation(project_id: uuid.UUID, db: Session=Depends(get_db))
```

Takes a project UUID and database session and starts a generation run from an approved outline, returning the workflow-run response or an HTTP error when prerequisites are not met.

### `regenerate_slide` — API endpoint · line 243

```
def regenerate_slide(project_id: uuid.UUID, slide_id: uuid.UUID, update_dependent_slides: bool=Query(...), change_instruction: str | None=Query(None), db: Session=Depends(get_db))
```

Takes project, run, and slide identifiers with regeneration inputs and a database session, requests regeneration of the selected slide, and returns the resulting response or an HTTP error.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models.py](/files/backend/app/models.py.md)
- [backend/app/schemas.py](/files/backend/app/schemas.py.md)

Libraries: `fastapi`, `os`, `sys`, `sqlalchemy.orm`, `uuid`, `datetime`, `typing`

# Related

- [Architecture overview](/architecture.md)
