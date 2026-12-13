---
type: Source File
title: backend/app/api/template.py
description: Provides API routes to start template analysis and retrieve a project's template profile, layouts, and patterns.
resource: backend/app/api/template.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 184
symbols: 2
source_sha256: f3e3edecb3e6aac6e96667e11435f959d9b02ecfd25ef3061aeaa204587d3254
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Provides API routes to start template analysis and retrieve a project's template profile, layouts, and patterns.

# Functions and classes

### `start_template_analysis` — API endpoint · line 36

```
def start_template_analysis(project_id: str, db: Session=Depends(get_db)) -> dict[str, Any]
```

Accepts a project ID and database session, checks that the project and an analyzable template file exist, then creates or marks its template profile as pending and returns the profile ID, project ID, status, and a message.

### `get_template_profile` — API endpoint · line 106

```
def get_template_profile(project_id: str, db: Session=Depends(get_db)) -> dict[str, Any]
```

Accepts a project ID and database session, then returns the project's template profile data with layouts ordered by layout index and its associated patterns, or raises an HTTP error if the project or profile is missing.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `logging`, `uuid`, `typing`, `fastapi`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
