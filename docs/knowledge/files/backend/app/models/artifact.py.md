---
type: Source File
title: backend/app/models/artifact.py
description: Defines SQLAlchemy models for generated presentation artifacts and their quality-review results.
resource: backend/app/models/artifact.py
tags:
- python
- database-models
role: Database models
language: python
lines: 75
symbols: 2
source_sha256: b260ef2fa91920f6ccec9b50800fd35241c3a7fcd657b1300dc4a166502e2fcc
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Defines SQLAlchemy models for generated presentation artifacts and their quality-review results.

# Functions and classes

### `PresentationArtifact` — class · line 28

```
class PresentationArtifact(Base)
```

Maps a presentation artifact row containing its job ID, version, format, file data, change summary, generation manifest, approval status, approver, and creation time to the `presentai_presentation_artifacts` table.

### `QAResult` — class · line 53

```
class QAResult(Base)
```

Maps a quality-review result row containing its job ID, optional artifact ID, status, findings, and creation time to the `presentai_qa_results` table.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `uuid`, `datetime`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
