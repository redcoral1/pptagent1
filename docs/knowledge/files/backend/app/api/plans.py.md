---
type: Source File
title: backend/app/api/plans.py
description: This file provides endpoints to retrieve a project’s latest outline, create a draft plan, and save or approve plan items.
resource: backend/app/api/plans.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 228
symbols: 3
source_sha256: bd955ecb6e22dbc2cda5d04682920170b5f322ec33b2309cd558efa0001437f9
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

This file provides endpoints to retrieve a project’s latest outline, create a draft plan, and save or approve plan items.

# Functions and classes

### `get_plan` — API endpoint · line 33

```
def get_plan(project_id: str, db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes a project ID and database session and returns its latest plan with ordered slide items, or an empty plan payload when no plan exists.

### `create_plan` — API endpoint · line 103

```
def create_plan(project_id: str, db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes a project ID and database session, creates the next-version draft plan, and returns its plan data or a 404 error if the project is missing.

### `update_plan` — API endpoint · line 154

```
def update_plan(project_id: str, items: list[dict[str, Any]]=Body(...), approved: bool=Body(...), db: Session=Depends(get_db)) -> dict[str, Any]
```

Takes a project ID, slide-item dictionaries, an approval flag, and a database session, replaces the draft plan’s items and updates its approval state, returning the saved plan or an HTTP error when the project or draft is missing.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `logging`, `uuid`, `typing`, `fastapi`, `os`, `sys`, `sqlalchemy.orm`, `datetime`

# Related

- [Architecture overview](/architecture.md)
