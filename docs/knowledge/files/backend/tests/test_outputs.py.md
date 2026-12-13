---
type: Source File
title: backend/tests/test_outputs.py
description: Tests output artifact metadata and the project output download API.
resource: backend/tests/test_outputs.py
tags:
- python
- tests
role: Tests
language: python
lines: 393
symbols: 17
source_sha256: 79839ddf7197e798a24c3c4909d8c4d86a7320128e780ea66aed68f8cb8d772a
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Tests output artifact metadata and the project output download API.

# Functions and classes

### `client` — function · line 33

```
def client()
```

Creates the application tables and provides a module-scoped TestClient that runs application startup.

### `db_session` — function · line 41

```
def db_session()
```

Provides a SessionLocal database session for a test and closes it afterward.

### `TestOutputDownload` — class · line 50

```
class TestOutputDownload
```

Groups tests for project output artifact download responses.

#### `TestOutputDownload.test_download_requires_existing_project` — method · line 54

```
def test_download_requires_existing_project(self, client)
```

Requests an output download for a nonexistent project and artifact and checks for HTTP 404.

#### `TestOutputDownload.test_download_requires_existing_artifact` — method · line 62

```
def test_download_requires_existing_artifact(self, client)
```

Creates a project, requests a download for a nonexistent artifact, and checks for HTTP 404.

#### `TestOutputDownload.test_download_requires_ready_artifact` — method · line 82

```
def test_download_requires_ready_artifact(self, client)
```

Creates a project and draft OutputArtifact, then checks that downloading it returns HTTP 409 with a not-ready detail.

#### `TestOutputDownload.test_download_blocked_artifact` — method · line 121

```
def test_download_blocked_artifact(self, client)
```

Creates a project and blocked OutputArtifact, then checks that downloading it returns HTTP 409.

### `TestOutputArtifactSchema` — class · line 159

```
class TestOutputArtifactSchema
```

Groups tests for output artifact data included in project details.

#### `TestOutputArtifactSchema.test_project_detail_includes_outputs` — method · line 163

```
def test_project_detail_includes_outputs(self, client)
```

Checks that a project's detail response includes an outputs array.

#### `TestOutputArtifactSchema.test_output_artifact_has_required_fields` — method · line 185

```
def test_output_artifact_has_required_fields(self, client)
```

Checks that an output artifact in the API response contains the contract's required fields.

### `TestOutputTypes` — class · line 228

```
class TestOutputTypes
```

Groups tests for supported output artifact types.

#### `TestOutputTypes.test_pptx_artifact_type` — method · line 232

```
def test_pptx_artifact_type(self, client)
```

Checks that a PowerPoint output artifact is represented with the pptx artifact type.

#### `TestOutputTypes.test_traceability_report_artifact_type` — method · line 271

```
def test_traceability_report_artifact_type(self, client)
```

Checks that a traceability report output artifact is represented with its expected artifact type.

### `TestOutputVersioning` — class · line 310

```
class TestOutputVersioning
```

Groups tests for output artifact version metadata.

#### `TestOutputVersioning.test_output_version_number` — method · line 314

```
def test_output_version_number(self, client)
```

Checks the version number reported for an output artifact.

### `TestDownloadFileHandling` — class · line 353

```
class TestDownloadFileHandling
```

Groups tests for missing files during output downloads.

#### `TestDownloadFileHandling.test_download_missing_file_returns_404` — method · line 357

```
def test_download_missing_file_returns_404(self, client)
```

Checks that downloading a ready artifact whose file is missing returns HTTP 404.

# Dependencies

Project files this file uses:

- [backend/app/config.py](/files/backend/app/config.py.md)
- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)

Libraries: `os`, `tempfile`, `uuid`, `unittest.mock`, `pytest`, `fastapi.testclient`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
