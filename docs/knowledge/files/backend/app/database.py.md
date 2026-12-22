---
type: Source File
title: backend/app/database.py
description: This file configures SQLAlchemy engines and sessions for the application database and provides a session dependency.
resource: backend/app/database.py
tags:
- python
- database-connection
role: Database connection
language: python
lines: 106
symbols: 5
source_sha256: 58722ca60a98954e78b95e587a151c5e8782b5dbc6415d3f0063177735512863
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

This file configures SQLAlchemy engines and sessions for the application database and provides a session dependency.

# Functions and classes

### `_agentic_coerce_fk_ids` — function · line 36

```
def _agentic_coerce_fk_ids(session, _flush_context, _instances)
```

This SQLAlchemy before-flush listener examines new and modified ORM objects and replaces ORM instances assigned to scalar foreign-key columns with their IDs when an ID is available.

### `_get_engine` — function · line 70

```
def _get_engine()
```

This function lazily creates and returns the SQLAlchemy engine using the database URL from `get_database_url()`.

### `get_engine` — function · line 83

```
def get_engine()
```

This function returns the lazily initialized SQLAlchemy engine.

### `get_session_local` — function · line 87

```
def get_session_local()
```

This function lazily creates and returns a SQLAlchemy session factory bound to the engine.

### `get_db` — function · line 95

```
def get_db() -> Generator[Session, None, None]
```

This generator yields a database session and closes it after the caller finishes using it.

# Dependencies

Project files this file uses:

- [backend/secretsmanager.py](/files/backend/secretsmanager.py.md)

Libraries: `logging`, `typing`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
