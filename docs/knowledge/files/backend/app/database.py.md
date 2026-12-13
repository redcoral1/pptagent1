---
type: Source File
title: backend/app/database.py
description: Configures the SQLAlchemy database engine, session factory, ORM base, and database-session dependency.
resource: backend/app/database.py
tags:
- python
- database-connection
role: Database connection
language: python
lines: 106
symbols: 2
source_sha256: 3e7b7471da22e4b1a4704077cf5586b82774830befac2eabab73a1a3939f9a7d
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Configures the SQLAlchemy database engine, session factory, ORM base, and database-session dependency.

# Functions and classes

### `_agentic_coerce_fk_ids` — function · line 41

```
def _agentic_coerce_fk_ids(session, _flush_context, _instances)
```

Receives a SQLAlchemy session before flush and replaces ORM objects assigned to scalar foreign-key columns with their IDs when an ID can be found.

### `get_db` — function · line 71

```
def get_db()
```

Creates a database session, yields it to a caller, and closes it when the caller is finished.

# Dependencies

Project files this file uses:

- [backend/secretsmanager.py](/files/backend/secretsmanager.py.md)
- [backend/app/agentic_db_schema.py](/files/backend/app/agentic_db_schema.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
