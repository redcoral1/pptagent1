---
type: Source File
title: backend/app/models/storyline.py
description: This file defines database models for presentation storylines, editable slide plans, and editable slide elements.
resource: backend/app/models/storyline.py
tags:
- python
- database-models
role: Database models
language: python
lines: 100
symbols: 3
source_sha256: 9d816c9a4f7f0eea70ac8878ad1c8fb75cd2a5d888e810ab8270ede467cd0814
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

This file defines database models for presentation storylines, editable slide plans, and editable slide elements.

# Functions and classes

### `Storyline` — class · line 27

```
class Storyline(Base)
```

Models a job's versioned narrative content and its draft or other status.

### `SlideSpec` — class · line 49

```
class SlideSpec(Base)
```

Models a slide's position, narrative purpose, headline, takeaway, supporting content, and lock state within a storyline.

### `ElementSpec` — class · line 74

```
class ElementSpec(Base)
```

Models a slide element's kind and content, optional component manifest, source-reference IDs, and lock state.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `uuid`, `datetime`, `sqlalchemy.dialects.postgresql`

# Related

- [Architecture overview](/architecture.md)
