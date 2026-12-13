---
type: Source File
title: backend/tests/conftest.py
description: Provides backend test fixtures and setup that run tests against the application, its database, and its startup state.
resource: backend/tests/conftest.py
tags:
- python
- tests
role: Tests
language: python
lines: 277
symbols: 17
source_sha256: 0d44e3761e4159d499eb73b139b480e87d380c5c11d71acc817378076d496790
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Provides backend test fixtures and setup that run tests against the application, its database, and its startup state.

# Functions and classes

### `_require_app` — function · line 63

```
def _require_app()
```

Returns the imported FastAPI application or raises a RuntimeError containing the import failure.

### `_postgres_length_checks` — function · line 69

```
def _postgres_length_checks()
```

Adds named SQL CHECK constraints to bounded String columns so SQLite tests detect values that would exceed PostgreSQL column lengths.

### `_fresh_tables` — function · line 91

```
def _fresh_tables()
```

On a SQLite engine, recreates tables after adding length checks; it leaves non-SQLite databases untouched.

### `_TestTimeout` — class · line 117

```
class _TestTimeout(Exception)
```

Defines the exception raised when a test phase exceeds the configured timeout.

### `_time_limited` — function · line 121

```
def _time_limited(phase)
```

Takes a pytest phase name and returns a hook wrapper that raises _TestTimeout if that phase exceeds AGENTIC_TEST_TIMEOUT when signal alarms are available.

### `_sqlite_file` — function · line 162

```
def _sqlite_file()
```

Returns the application's on-disk SQLite database path, or None for other SQLite configurations and non-SQLite engines.

### `_copy_sqlite` — function · line 172

```
def _copy_sqlite(source, target)
```

Copies a SQLite database file for test setup or restoration.

### `_agentic_startup_state` — function · line 187

```
def _agentic_startup_state(tmp_path_factory)
```

Captures application startup state used by the agentic test fixtures.

### `_agentic_fresh_tables` — function · line 222

```
def _agentic_fresh_tables()
```

Prepares fresh test tables and the application startup database state for agentic tests.

### `_client` — function · line 233

```
def _client()
```

Creates a TestClient for the application and runs it with startup handling.

### `client` — function · line 241

```
def client()
```

Provides the application TestClient fixture for tests.

### `test_client` — function · line 246

```
def test_client()
```

Provides the application TestClient under the alternate test_client fixture name.

### `_session` — function · line 250

```
def _session()
```

Creates and yields a session from the application's SessionLocal, then closes it.

### `db` — function · line 261

```
def db()
```

Provides a database session from the application's SessionLocal.

### `db_session` — function · line 266

```
def db_session()
```

Provides a database session from the application's SessionLocal.

### `session` — function · line 271

```
def session()
```

Provides a database session from the application's SessionLocal.

### `override_get_db` — function · line 275

```
def override_get_db()
```

Overrides the application's get_db dependency so requests use the test database session.

# Dependencies

Libraries: `importlib`, `os`, `signal`, `sys`, `threading`, `pathlib`, `pytest`

# Related

- [Architecture overview](/architecture.md)
