---
type: Source File
title: backend/app/models/component.py
description: Defines the SQLAlchemy model for versioned, reusable component manifests.
resource: backend/app/models/component.py
tags:
- python
- database-models
role: Database models
language: python
lines: 43
symbols: 1
source_sha256: 29af7eed78f6dffa33312f7742451d31c67a29d1560b088c82dc7a16e223da72
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Defines the SQLAlchemy model for versioned, reusable component manifests.

# Functions and classes

### `ComponentManifest` — class · line 27

```
class ComponentManifest(Base)
```

Maps a component manifest row with its name, version, manifest data, active status, creator ID, and creation time to the `presentai_component_manifests` table.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `uuid`, `datetime`, `sqlalchemy.dialects.postgresql`

# Related

- [Architecture overview](/architecture.md)
