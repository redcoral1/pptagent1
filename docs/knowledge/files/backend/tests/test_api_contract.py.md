---
type: Source File
title: backend/tests/test_api_contract.py
description: Validates response shapes and error contracts for the application's health, project, upload, search, plan, generation, conflict, and mapping endpoints.
resource: backend/tests/test_api_contract.py
tags:
- python
- tests
role: Tests
language: python
lines: 393
symbols: 24
source_sha256: 2f04b3bf4321abcbf83850b1f85ff7df50f89f410f18b8c8116881d37403d115
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Validates response shapes and error contracts for the application's health, project, upload, search, plan, generation, conflict, and mapping endpoints.

# Functions and classes

### `client` — function · line 28

```
def client()
```

Creates the database tables and yields a FastAPI test client for the module.

### `db_session` — function · line 36

```
def db_session()
```

Yields a SQLAlchemy session for the module and closes it after the tests.

### `TestHealthEndpoint` — class · line 45

```
class TestHealthEndpoint
```

Groups contract tests for the health endpoint.

#### `TestHealthEndpoint.test_health_returns_ok` — method · line 48

```
def test_health_returns_ok(self, client)
```

Gets /api/health and asserts a 200 response whose status field is ok.

### `TestProjectsContract` — class · line 56

```
class TestProjectsContract
```

Groups contract tests for project endpoints.

#### `TestProjectsContract.test_list_projects_returns_items_and_total` — method · line 59

```
def test_list_projects_returns_items_and_total(self, client)
```

Gets /api/projects and checks for an items list and integer total.

#### `TestProjectsContract.test_create_project_requires_name` — method · line 69

```
def test_create_project_requires_name(self, client)
```

Posts a project with an empty name and asserts that validation returns status 422.

#### `TestProjectsContract.test_create_project_returns_project_detail` — method · line 85

```
def test_create_project_returns_project_detail(self, client)
```

Creates a project and checks for a 201 response containing the expected ProjectDetail fields.

#### `TestProjectsContract.test_get_project_returns_404_for_missing` — method · line 118

```
def test_get_project_returns_404_for_missing(self, client)
```

Gets a randomly generated project ID and asserts that the endpoint returns status 404.

#### `TestProjectsContract.test_delete_project_returns_deletion_pending` — method · line 126

```
def test_delete_project_returns_deletion_pending(self, client)
```

Creates and deletes a project, then checks for status 202 and a deletion_pending response tied to that project ID.

### `TestFileUploadContract` — class · line 153

```
class TestFileUploadContract
```

Groups contract tests for template and source upload validation.

#### `TestFileUploadContract.test_template_upload_requires_pptx` — method · line 157

```
def test_template_upload_requires_pptx(self, client)
```

Creates a project, posts a non-PPTX file to its template endpoint, and checks that the file is rejected.

#### `TestFileUploadContract.test_source_upload_requires_pptx_or_docx` — method · line 184

```
def test_source_upload_requires_pptx_or_docx(self, client)
```

Creates a project, posts an unsupported file to its source endpoint, and checks that only PPTX or DOCX uploads are accepted.

### `TestContentSearchContract` — class · line 211

```
class TestContentSearchContract
```

Groups contract tests for project content search.

#### `TestContentSearchContract.test_content_search_returns_paginated_result` — method · line 215

```
def test_content_search_returns_paginated_result(self, client)
```

Gets a project's content and checks for the paginated response fields.

### `TestPlanContract` — class · line 244

```
class TestPlanContract
```

Groups contract tests for plan creation.

#### `TestPlanContract.test_create_plan_returns_plan_schema` — method · line 248

```
def test_create_plan_returns_plan_schema(self, client)
```

Creates a project and plan, then checks that the response contains the expected plan fields.

### `TestGenerationContract` — class · line 278

```
class TestGenerationContract
```

Groups contract tests for generation endpoints.

#### `TestGenerationContract.test_generate_requires_approved_plan` — method · line 282

```
def test_generate_requires_approved_plan(self, client)
```

Creates a project without an approved plan, requests generation, and checks that generation is rejected.

#### `TestGenerationContract.test_list_runs_returns_items_and_total` — method · line 306

```
def test_list_runs_returns_items_and_total(self, client)
```

Gets a project's runs and checks for an items list and integer total.

### `TestConflictContract` — class · line 333

```
class TestConflictContract
```

Groups contract tests for conflict listing.

#### `TestConflictContract.test_list_conflicts_returns_items_and_total` — method · line 337

```
def test_list_conflicts_returns_items_and_total(self, client)
```

Gets a project's conflicts and checks for an items list and integer total.

### `TestMappingsContract` — class · line 364

```
class TestMappingsContract
```

Groups contract tests for layout mapping listing.

#### `TestMappingsContract.test_list_mappings_returns_items` — method · line 368

```
def test_list_mappings_returns_items(self, client)
```

Gets a project's mappings and checks that the response contains an items list.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)

Libraries: `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
