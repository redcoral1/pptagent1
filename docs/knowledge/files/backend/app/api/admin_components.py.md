---
type: Source File
title: backend/app/api/admin_components.py
description: This file defines the administrator-only API route for registering versioned presentation component manifests.
resource: backend/app/api/admin_components.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 99
symbols: 1
source_sha256: 32e52f264ffb0ee8458ad90d5c6bacba0be1de71db712c2bf3988b0a64bdcb90
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

This file defines the administrator-only API route for registering versioned presentation component manifests.

# Functions and classes

### `register_component` — API endpoint · line 40

```
def register_component(data: ComponentManifestInput, db: Session=Depends(get_db), current_user: dict=Depends(require_admin)) -> ComponentManifest
```

Accepts a component manifest and an administrator identity, validates required manifest keys and uniqueness of its name and version, stores it as active, and returns the created component.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/component.py](/files/backend/app/models/component.py.md)
- [backend/app/schemas/job.py](/files/backend/app/schemas/job.py.md)
- [backend/app/security.py](/files/backend/app/security.py.md)

Libraries: `logging`, `typing`, `uuid`, `fastapi`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
