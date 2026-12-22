---
type: Source File
title: backend/app/models/audit.py
description: Defines the SQLAlchemy model for recording user actions and presentation-job audit events.
resource: backend/app/models/audit.py
tags:
- python
- database-models
role: Database models
language: python
lines: 45
symbols: 1
source_sha256: 2831e4ae320cadac4711c2eed2d5ab1bbf5c2220e23c0445a157b8a911ff6e56
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Defines the SQLAlchemy model for recording user actions and presentation-job audit events.

# Functions and classes

### `AuditEvent` — class · line 27

```
class AuditEvent(Base)
```

Maps an audit event row with optional user and job IDs, an event type, event data, and creation time to the `presentai_audit_events` table.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `uuid`, `datetime`, `sqlalchemy.dialects.postgresql`

# Related

- [Architecture overview](/architecture.md)
