---
type: Source File
title: backend/tests/test_deletion.py
description: Tests the project deletion API, including deletion state, responses, and validation.
resource: backend/tests/test_deletion.py
tags:
- python
- tests
role: Tests
language: python
lines: 207
symbols: 17
source_sha256: dac1de9c838d916a2ab67004cf62118d312a090209fb6e8e4c50ddd3aeb592da
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Tests the project deletion API, including deletion state, responses, and validation.

# Functions and classes

### `client` — function · line 34

```
def client()
```

Creates the application tables and provides a module-scoped TestClient that runs application startup.

### `db_session` — function · line 42

```
def db_session()
```

Provides a SessionLocal database session for a test and closes it afterward.

### `_create_project_with_settings` — function · line 51

```
def _create_project_with_settings(client, name)
```

Posts a project with the supplied name and required test settings to /api/projects and returns the HTTP response.

### `TestProjectDeletion` — class · line 71

```
class TestProjectDeletion
```

Groups tests for project deletion responses, status transitions, and retrieval.

#### `TestProjectDeletion.test_delete_project_returns_202_accepted` — method · line 75

```
def test_delete_project_returns_202_accepted(self, client)
```

Creates a project and checks that DELETE /api/projects/{id} returns HTTP 202 Accepted.

#### `TestProjectDeletion.test_delete_project_sets_status_to_deletion_pending` — method · line 84

```
def test_delete_project_sets_status_to_deletion_pending(self, client)
```

Creates and deletes a project, then checks that its retrieved status is deletion_pending.

#### `TestProjectDeletion.test_delete_project_sets_workflow_stage_to_deletion` — method · line 96

```
def test_delete_project_sets_workflow_stage_to_deletion(self, client)
```

Creates and deletes a project, then checks that its retrieved workflow_stage is deletion.

#### `TestProjectDeletion.test_delete_nonexistent_project_returns_404` — method · line 108

```
def test_delete_nonexistent_project_returns_404(self, client)
```

Sends a deletion request for a generated UUID with no project and checks for HTTP 404.

#### `TestProjectDeletion.test_delete_response_includes_project_id` — method · line 115

```
def test_delete_response_includes_project_id(self, client)
```

Creates and deletes a project, then checks that the deletion response contains its project_id.

#### `TestProjectDeletion.test_delete_is_idempotent` — method · line 125

```
def test_delete_is_idempotent(self, client)
```

Deletes the same project twice and checks that both responses are HTTP 202 and the second reports deletion_pending.

#### `TestProjectDeletion.test_deleted_project_still_retrievable` — method · line 138

```
def test_deleted_project_still_retrievable(self, client)
```

Deletes a project and checks that GET /api/projects/{id} still returns it with deletion status.

### `TestDeletionWithFiles` — class · line 150

```
class TestDeletionWithFiles
```

Groups project deletion tests involving uploaded project files.

#### `TestDeletionWithFiles.test_delete_project_with_template` — method · line 154

```
def test_delete_project_with_template(self, client)
```

Tests deletion of a project that has a template file.

#### `TestDeletionWithFiles.test_delete_project_with_sources` — method · line 169

```
def test_delete_project_with_sources(self, client)
```

Tests deletion of a project that has source files.

### `TestDeletionValidation` — class · line 184

```
class TestDeletionValidation
```

Groups tests for deletion request validation and response contracts.

#### `TestDeletionValidation.test_delete_invalid_uuid_format` — method · line 188

```
def test_delete_invalid_uuid_format(self, client)
```

Sends a deletion request with an invalid UUID string and checks the validation response.

#### `TestDeletionValidation.test_delete_response_schema_matches_contract` — method · line 194

```
def test_delete_response_schema_matches_contract(self, client)
```

Checks that a project deletion response matches the expected API contract.

# Dependencies

Project files this file uses:

- [backend/app/config.py](/files/backend/app/config.py.md)
- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)

Libraries: `os`, `tempfile`, `uuid`, `unittest.mock`, `pytest`, `fastapi.testclient`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
