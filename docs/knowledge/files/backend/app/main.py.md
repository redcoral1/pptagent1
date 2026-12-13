---
type: Source File
title: backend/app/main.py
description: This file configures the FastAPI application, prepares database tables and schema updates, exposes health checks, and serves the frontend static application.
resource: backend/app/main.py
tags:
- python
- application-entry-point
role: Application entry point
language: python
lines: 940
symbols: 33
source_sha256: 09e098e77c59806830c38e191000de3d2bf93b8ebfc0f29c73d34db5ac27bbd2
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

This file configures the FastAPI application, prepares database tables and schema updates, exposes health checks, and serves the frontend static application.

# Functions and classes

### `_agentic_unify_metadata` — function · line 32

```
def _agentic_unify_metadata()
```

Scans loaded `app` modules and copies tables from separate SQLAlchemy metadata collections into `Base.metadata`.

### `_agentic_type_family` — function · line 59

```
def _agentic_type_family(_type)
```

Takes a SQLAlchemy column type and returns its normalized `uuid`, `integer`, `text`, or type-name family.

### `_agentic_key_type_mismatches` — function · line 74

```
def _agentic_key_type_mismatches(_tables)
```

Takes SQLAlchemy tables and returns descriptions of foreign-key columns whose type families differ from their referenced columns.

### `_agentic_drop_drifted_tables` — function · line 90

```
def _agentic_drop_drifted_tables(_log, _tables)
```

Takes a logger and SQLAlchemy tables, and in QA PostgreSQL runs drops existing tables whose primary-key or foreign-key column types drift from the models.

### `_agentic_create_each` — function · line 125

```
def _agentic_create_each(_log, _tables)
```

Takes a logger and table list, tries batch table creation, then retries individual table creation and logs failures.

### `_agentic_create_tables_safely` — function · line 159

```
def _agentic_create_tables_safely()
```

Takes a logger and safely prepares database tables, using individual creation when batch creation fails.

### `_ensure_additive_schema_updates` — function · line 203

```
def _ensure_additive_schema_updates()
```

Applies additive database schema updates without removing existing schema objects.

### `_agentic_additive_schema_updates_unsafe` — function · line 213

```
def _agentic_additive_schema_updates_unsafe()
```

Runs the additive schema-update SQL statements against the database.

### `lifespan` — function · line 260

```
async def lifespan(app: FastAPI)
```

Provides FastAPI startup and shutdown handling, including database schema preparation during application startup.

### `health_check` — API endpoint · line 289

```
def health_check()
```

Handles the health-check request and returns the application health response.

### `_agentic_health` — API endpoint · line 305

```
async def _agentic_health()
```

Provides the health-check response used by the application’s health endpoint.

### `_spa_media_type` — function · line 334

```
def _spa_media_type(path)
```

Takes a static-file path and returns the media type used to serve it.

### `_spa_file_response` — function · line 338

```
def _spa_file_response(path)
```

Takes a static-file path and returns a response for that file, or an appropriate fallback when it cannot be served.

### `_spa_find_static_dir` — function · line 343

```
def _spa_find_static_dir() -> _SpaPath
```

Searches configured locations for the frontend static directory and returns the directory path when found.

### `_agentic_spa_root` — API endpoint · line 365

```
async def _agentic_spa_root()
```

Serves the frontend single-page application root document.

### `_agentic_spa_fallback` — API endpoint · line 373

```
async def _agentic_spa_fallback(full_path: str)
```

Handles frontend routes by serving the single-page application fallback document.

### `_agentic_bootstrap_tables` — function · line 404

```
def _agentic_bootstrap_tables() -> None
```

Creates or prepares database tables used by the application’s startup and QA bootstrap routines.

### `_agentic_fill_label` — function · line 468

```
def _agentic_fill_label(_text)
```

Takes a table or column description and returns a human-readable label for generated fill data.

### `_agentic_fill_entity` — function · line 472

```
def _agentic_fill_entity(_table_name)
```

Takes a table description and returns the entity name used when generating fill data.

### `_agentic_fill_hint` — function · line 484

```
def _agentic_fill_hint(_table_name, _column_name)
```

Takes a column description and returns a hint for choosing a fill value.

### `_agentic_fill_check_sql` — function · line 495

```
def _agentic_fill_check_sql(_table, _column)
```

Takes a column description and returns SQL check-constraint text relevant to generating a valid value.

### `_agentic_fill_check_values` — function · line 512

```
def _agentic_fill_check_values(_table, _column)
```

Takes a column description and returns permitted values from its check constraints when available.

### `_agentic_fill_check_bounds` — function · line 526

```
def _agentic_fill_check_bounds(_table, _column)
```

Takes a column description and returns lower and upper bounds from its check constraints when available.

### `_agentic_fill_number` — function · line 551

```
def _agentic_fill_number(_type, _name, _index, _hint)
```

Takes a column description and returns a numeric fill value consistent with the available column constraints.

### `_agentic_fill_text` — function · line 577

```
def _agentic_fill_text(_table, _column, _index, _hint)
```

Takes a column description and returns a text fill value suited to that column.

### `_agentic_fill_value` — function · line 623

```
def _agentic_fill_value(_table, _column, _index, _lookup)
```

Takes a table and column and returns a generated fill value appropriate to the column type and constraints.

### `_agentic_fill_auto_pk` — function · line 697

```
def _agentic_fill_auto_pk(_table)
```

Takes a table and identifies whether its primary key can be generated automatically.

### `_agentic_fill_rejected_columns` — function · line 706

```
def _agentic_fill_rejected_columns(_table, _message)
```

Takes a table and database error text and returns the columns implicated in a rejected insert.

### `_agentic_fill_next_id` — function · line 726

```
def _agentic_fill_next_id(_column)
```

Takes a table and column and returns the next integer identifier to use when filling rows.

### `_agentic_fill_vary` — function · line 733

```
def _agentic_fill_vary(_table, _column, _value, _index, _attempt, _lookup)
```

Takes a base fill value and variation information and returns a varied value for another row.

### `_agentic_fill_repair` — function · line 764

```
def _agentic_fill_repair(_table, _auto, _row, _index, _attempt, _exc, _lookup)
```

Takes a table, row values, and a database insertion error and adjusts the values to address rejected columns.

### `_agentic_fill_insert` — function · line 791

```
def _agentic_fill_insert(_table, _auto, _rows, _lookup)
```

Takes a table and generated row values and attempts to insert the row into the database.

### `_agentic_fill_empty_tables` — function · line 819

```
def _agentic_fill_empty_tables()
```

Finds empty application tables and attempts to populate them with generated rows.

# Dependencies

Project files this file uses:

- [backend/app/api/__init__.py](/files/backend/app/api/__init__.py.md)
- [backend/app/config.py](/files/backend/app/config.py.md)
- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `logging`, `contextlib`, `fastapi`, `fastapi.middleware.cors`, `mimetypes`, `pathlib`, `fastapi.responses`

# Related

- [Architecture overview](/architecture.md)
