---
type: Source File
title: backend/tests/test_extraction.py
description: Tests project content extraction, content search, content-unit responses, and classification workflow endpoints.
resource: backend/tests/test_extraction.py
tags:
- python
- tests
role: Tests
language: python
lines: 374
symbols: 18
source_sha256: 28c413e9e9a234c3a76462c633e92b8dad0e3aa6b4a9d0359bd19bd507d132b9
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Tests project content extraction, content search, content-unit responses, and classification workflow endpoints.

# Functions and classes

### `client` — function · line 29

```
def client()
```

Creates the database tables and yields a FastAPI test client for the module.

### `db_session` — function · line 37

```
def db_session()
```

Yields a SQLAlchemy session for a test and closes it afterward.

### `TestExtractionWorkflow` — class · line 46

```
class TestExtractionWorkflow
```

Groups tests of starting extraction for project source files.

#### `TestExtractionWorkflow.test_extraction_requires_source_files` — method · line 50

```
def test_extraction_requires_source_files(self, client)
```

Requests extraction for a project without source files and checks for a 409 response mentioning source files.

#### `TestExtractionWorkflow.test_extraction_starts_with_sources` — method · line 70

```
def test_extraction_starts_with_sources(self, client)
```

Uploads a PPTX source and requests extraction, then checks for a 202 response queued at the extraction stage.

#### `TestExtractionWorkflow.test_extraction_returns_workflow_run_schema` — method · line 98

```
def test_extraction_returns_workflow_run_schema(self, client)
```

Uploads a PPTX source, requests extraction, and checks that the response contains workflow-run fields.

### `TestContentSearch` — class · line 127

```
class TestContentSearch
```

Groups tests of project content search, filters, and pagination.

#### `TestContentSearch.test_content_search_returns_paginated_result` — method · line 131

```
def test_content_search_returns_paginated_result(self, client)
```

Gets project content and checks for the paginated response fields and types.

#### `TestContentSearch.test_content_search_with_query_parameter` — method · line 157

```
def test_content_search_with_query_parameter(self, client)
```

Gets project content with a query parameter and checks that the endpoint accepts the search query.

#### `TestContentSearch.test_content_search_with_pagination` — method · line 179

```
def test_content_search_with_pagination(self, client)
```

Gets project content with pagination parameters and checks the returned page.

#### `TestContentSearch.test_content_search_limit_bounds` — method · line 204

```
def test_content_search_limit_bounds(self, client)
```

Requests content with an out-of-bounds limit and checks that the limit is validated.

#### `TestContentSearch.test_content_search_filter_by_source_file` — method · line 226

```
def test_content_search_filter_by_source_file(self, client)
```

Gets project content filtered by source-file ID and checks the filtered response.

#### `TestContentSearch.test_content_search_filter_by_extraction_status` — method · line 249

```
def test_content_search_filter_by_extraction_status(self, client)
```

Gets project content filtered by extraction status and checks the filtered response.

### `TestContentUnitSchema` — class · line 271

```
class TestContentUnitSchema
```

Groups tests of the content-unit response schema.

#### `TestContentUnitSchema.test_content_unit_has_required_fields` — method · line 275

```
def test_content_unit_has_required_fields(self, client)
```

Gets content units and checks that each unit contains the required fields.

### `TestClassificationWorkflow` — class · line 304

```
class TestClassificationWorkflow
```

Groups tests of project content classification requirements and response.

#### `TestClassificationWorkflow.test_classification_requires_content` — method · line 308

```
def test_classification_requires_content(self, client)
```

Requests classification for a project without content and checks that classification is rejected.

#### `TestClassificationWorkflow.test_classification_returns_workflow_run` — method · line 328

```
def test_classification_returns_workflow_run(self, client)
```

Requests classification for a project with content and checks that the response has the workflow-run shape.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)

Libraries: `uuid`, `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
