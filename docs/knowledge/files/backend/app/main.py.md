---
type: Source File
title: backend/app/main.py
description: This file configures and starts the FastAPI application, registers its API routers, manages database schema setup, and serves health checks and the frontend.
resource: backend/app/main.py
tags:
- python
- application-entry-point
role: Application entry point
language: python
lines: 968
symbols: 35
source_sha256: babf3b363f7aded6a6be048167f70a6902ac77319f1cc63037fa418acb0d2edb
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

This file configures and starts the FastAPI application, registers its API routers, manages database schema setup, and serves health checks and the frontend.

# Functions and classes

### `_agentic_unify_metadata` — function · line 35

```
def _agentic_unify_metadata()
```

Scans loaded `app` modules and copies tables from other SQLAlchemy metadata collections into `Base.metadata`, returning nothing.

### `_agentic_type_family` — function · line 62

```
def _agentic_type_family(_type)
```

Accepts a SQLAlchemy column type and returns a normalized family label such as `uuid`, `integer`, or `text`.

### `_agentic_key_type_mismatches` — function · line 77

```
def _agentic_key_type_mismatches(_tables)
```

Accepts SQLAlchemy tables and returns descriptions of foreign-key pairs whose source and target types belong to different families.

### `_agentic_drop_drifted_tables` — function · line 93

```
def _agentic_drop_drifted_tables(_log, _tables)
```

Accepts a logger and SQLAlchemy tables, and in QA mode on PostgreSQL drops existing tables whose primary-key or foreign-key column types differ from the models.

### `_agentic_create_each` — function · line 128

```
def _agentic_create_each(_log, _tables)
```

Accepts a logger and SQLAlchemy tables, then attempts to create them individually if batch creation fails, logging failures and allowing other tables to be created.

### `_agentic_create_tables_safely` — function · line 162

```
def _agentic_create_tables_safely()
```

Accepts a logger and creates the application's registered SQLAlchemy tables using the safe table-creation fallback.

### `_ensure_additive_schema_updates` — function · line 202

```
def _ensure_additive_schema_updates()
```

Checks and applies additive database schema updates without removing existing schema objects.

### `_agentic_additive_schema_updates_unsafe` — function · line 212

```
def _agentic_additive_schema_updates_unsafe()
```

Applies the additive schema changes through the unsafe update path and returns no response.

### `lifespan` — function · line 259

```
async def lifespan(app: FastAPI)
```

Manages application startup and shutdown, including database table setup and related initialization.

### `global_exception_handler` — function · line 292

```
async def global_exception_handler(request: Request, exc: Exception)
```

Accepts a FastAPI request and an uncaught exception, logs the error, and returns a JSON error response.

### `health_check` — API endpoint · line 302

```
def health_check()
```

Handles the general health-check route and returns an application health response.

### `api_health_check` — API endpoint · line 308

```
def api_health_check()
```

Handles the API health-check route and returns an API health response.

### `_agentic_health` — API endpoint · line 327

```
async def _agentic_health()
```

Provides the agentic health-check response used by the application's health routes.

### `_spa_media_type` — function · line 356

```
def _spa_media_type(path)
```

Accepts a file path and returns the media type used to serve that file.

### `_spa_file_response` — function · line 360

```
def _spa_file_response(path)
```

Accepts a frontend file path and returns a response containing that file with its appropriate media type.

### `_spa_find_static_dir` — function · line 365

```
def _spa_find_static_dir() -> _SpaPath
```

Searches for the frontend static directory and returns its path when found.

### `_agentic_spa_root` — API endpoint · line 387

```
async def _agentic_spa_root()
```

Serves the frontend application's root page.

### `_agentic_spa_fallback` — API endpoint · line 395

```
async def _agentic_spa_fallback(full_path: str)
```

Serves the frontend application for fallback paths, returning the matching static file or its root page.

### `_agentic_bootstrap_tables` — function · line 432

```
def _agentic_bootstrap_tables() -> None
```

Creates the database tables needed by the application during bootstrap.

### `_agentic_fill_label` — function · line 496

```
def _agentic_fill_label(_text)
```

Accepts table and column information and returns a human-readable label for a generated fill value.

### `_agentic_fill_entity` — function · line 500

```
def _agentic_fill_entity(_table_name)
```

Accepts table and column information and returns the entity description used to generate a fill value.

### `_agentic_fill_hint` — function · line 512

```
def _agentic_fill_hint(_table_name, _column_name)
```

Accepts table and column information and returns a hint for generating a suitable fill value.

### `_agentic_fill_check_sql` — function · line 523

```
def _agentic_fill_check_sql(_table, _column)
```

Accepts SQL check information and a candidate value and returns whether the value satisfies the SQL check.

### `_agentic_fill_check_values` — function · line 540

```
def _agentic_fill_check_values(_table, _column)
```

Accepts allowed values and a candidate value and returns whether the candidate is among the allowed values.

### `_agentic_fill_check_bounds` — function · line 554

```
def _agentic_fill_check_bounds(_table, _column)
```

Accepts bounds and a candidate value and returns whether the candidate falls within those bounds.

### `_agentic_fill_number` — function · line 579

```
def _agentic_fill_number(_type, _name, _index, _hint)
```

Accepts numeric column information and returns a generated numeric fill value.

### `_agentic_fill_text` — function · line 605

```
def _agentic_fill_text(_table, _column, _index, _hint)
```

Accepts text column information and returns a generated text fill value.

### `_agentic_fill_value` — function · line 651

```
def _agentic_fill_value(_table, _column, _index, _lookup)
```

Accepts table and column information and returns a generated value suitable for that column.

### `_agentic_fill_auto_pk` — function · line 725

```
def _agentic_fill_auto_pk(_table)
```

Accepts primary-key column information and returns a generated primary-key value when one is needed.

### `_agentic_fill_rejected_columns` — function · line 734

```
def _agentic_fill_rejected_columns(_table, _message)
```

Accepts column names and rejection details and returns the columns that could not be filled.

### `_agentic_fill_next_id` — function · line 754

```
def _agentic_fill_next_id(_column)
```

Accepts table and column information and returns the next identifier value for a generated row.

### `_agentic_fill_vary` — function · line 761

```
def _agentic_fill_vary(_table, _column, _value, _index, _attempt, _lookup)
```

Accepts a value and variation information and returns a varied value for test data.

### `_agentic_fill_repair` — function · line 792

```
def _agentic_fill_repair(_table, _auto, _row, _index, _attempt, _exc, _lookup)
```

Accepts a rejected fill value and its column information and returns a repaired candidate value.

### `_agentic_fill_insert` — function · line 819

```
def _agentic_fill_insert(_table, _auto, _rows, _lookup)
```

Accepts a table and row values and inserts the generated row into the database.

### `_agentic_fill_empty_tables` — function · line 847

```
def _agentic_fill_empty_tables()
```

Finds empty application tables and fills them with generated rows.

# Dependencies

Project files this file uses:

- [backend/app/api/admin_components.py](/files/backend/app/api/admin_components.py.md)
- [backend/app/api/auth.py](/files/backend/app/api/auth.py.md)
- [backend/app/api/jobs.py](/files/backend/app/api/jobs.py.md)
- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `logging`, `contextlib`, `fastapi`, `fastapi.middleware.cors`, `fastapi.responses`, `mimetypes`, `pathlib`

# Related

- [Architecture overview](/architecture.md)
