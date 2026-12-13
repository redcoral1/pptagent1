---
type: Source File
title: backend/tests/test_end_to_end_workflow.py
description: Tests end-to-end project creation and presentation workflow API behavior, including uploads, analysis, planning, and conflicts.
resource: backend/tests/test_end_to_end_workflow.py
tags:
- python
- tests
role: Tests
language: python
lines: 397
symbols: 15
source_sha256: bd9b7c5f1b323cecd028d7eadf9ebb94ab38643acca7b76bd0865ea68f7cdb41
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Tests end-to-end project creation and presentation workflow API behavior, including uploads, analysis, planning, and conflicts.

# Functions and classes

### `client` — function · line 30

```
def client()
```

Creates the application tables and provides a module-scoped TestClient that runs application startup.

### `db_session` — function · line 38

```
def db_session()
```

Provides a SessionLocal database session for a test and closes it afterward.

### `TestCompleteWorkflow` — class · line 47

```
class TestCompleteWorkflow
```

Groups tests for the presentation generation workflow and its approval requirements.

#### `TestCompleteWorkflow.test_full_workflow_happy_path` — method · line 51

```
def test_full_workflow_happy_path(self, client)
```

Exercises project creation, template and source uploads, analysis, extraction, classification, conflict retrieval, and plan creation and update through the API.

#### `TestCompleteWorkflow.test_workflow_blocks_generation_without_approval` — method · line 161

```
def test_workflow_blocks_generation_without_approval(self, client)
```

Checks that the workflow does not allow generation before the required approval.

#### `TestCompleteWorkflow.test_workflow_allows_generation_after_approval` — method · line 184

```
def test_workflow_allows_generation_after_approval(self, client)
```

Checks that the workflow allows generation after the required approval.

### `TestProjectLifecycle` — class · line 221

```
class TestProjectLifecycle
```

Groups tests for project creation, listing, and persistence of settings.

#### `TestProjectLifecycle.test_project_appears_in_list_after_creation` — method · line 225

```
def test_project_appears_in_list_after_creation(self, client)
```

Creates a project and checks that it appears in the project list.

#### `TestProjectLifecycle.test_project_settings_persisted_correctly` — method · line 245

```
def test_project_settings_persisted_correctly(self, client)
```

Creates a project with settings and checks that the settings are returned correctly when retrieved.

### `TestFileUploadWorkflow` — class · line 282

```
class TestFileUploadWorkflow
```

Groups tests for project template and source file uploads.

#### `TestFileUploadWorkflow.test_template_upload_workflow` — method · line 286

```
def test_template_upload_workflow(self, client)
```

Uploads a template file to a project and checks the template upload workflow response.

#### `TestFileUploadWorkflow.test_multiple_source_uploads` — method · line 315

```
def test_multiple_source_uploads(self, client)
```

Uploads multiple source files to a project and checks the upload response.

### `TestConflictResolutionWorkflow` — class · line 349

```
class TestConflictResolutionWorkflow
```

Groups tests for conflict listing and resolution API behavior.

#### `TestConflictResolutionWorkflow.test_conflict_list_endpoint` — method · line 353

```
def test_conflict_list_endpoint(self, client)
```

Requests a project's conflicts and checks the conflict-list endpoint response.

#### `TestConflictResolutionWorkflow.test_conflict_resolution_endpoint` — method · line 374

```
def test_conflict_resolution_endpoint(self, client)
```

Submits a conflict resolution request and checks the endpoint response.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)

Libraries: `uuid`, `unittest.mock`, `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
