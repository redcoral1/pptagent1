---
type: Source File
title: backend/app/models/presentation.py
description: Defines the SQLAlchemy model for an authenticated user's presentation-generation job and its workflow state.
resource: backend/app/models/presentation.py
tags:
- python
- database-models
role: Database models
language: python
lines: 51
symbols: 1
source_sha256: 32fff3e9365fb767387a597cab2d3da062cc653e36fdf9f1a2f1bdee3e346298
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Defines the SQLAlchemy model for an authenticated user's presentation-generation job and its workflow state.

# Functions and classes

### `PresentationJob` — class · line 27

```
class PresentationJob(Base)
```

Maps a presentation job row with its owner ID, brief, status, current stage, workflow checkpoint, clarification questions, and creation and update timestamps to the `presentai_presentation_jobs` table.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `uuid`, `datetime`, `sqlalchemy.dialects.postgresql`

# Related

- [Architecture overview](/architecture.md)
