---
type: Source File
title: backend/tests/test_uploads.py
description: Tests the project template and source-file upload endpoints, including validation, storage, and file limits.
resource: backend/tests/test_uploads.py
tags:
- python
- tests
role: Tests
language: python
lines: 511
symbols: 26
source_sha256: 37f2b1b8d8bd685755b57f42c8e95487de4044c71b5498bb8b80a60545098275
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Tests the project template and source-file upload endpoints, including validation, storage, and file limits.

# Functions and classes

### `client` — function · line 31

```
def client()
```

Creates the database tables and yields a FastAPI test client for the module.

### `db_session` — function · line 39

```
def db_session()
```

Yields a SQLAlchemy session for a test and closes it afterward.

### `create_valid_pptx_content` — function · line 48

```
def create_valid_pptx_content()
```

Returns minimal byte content used as a PPTX upload fixture.

### `create_valid_docx_content` — function · line 53

```
def create_valid_docx_content()
```

Returns minimal byte content used as a DOCX upload fixture.

### `TestTemplateUpload` — class · line 58

```
class TestTemplateUpload
```

Groups tests of template uploads to a project.

#### `TestTemplateUpload.test_upload_template_returns_201` — method · line 62

```
def test_upload_template_returns_201(self, client)
```

Posts a PPTX template to a created project and asserts that the response status is 201.

#### `TestTemplateUpload.test_upload_template_returns_file_asset_schema` — method · line 85

```
def test_upload_template_returns_file_asset_schema(self, client)
```

Uploads a PPTX template and checks that the response contains FileAsset fields and identifies the uploaded template.

#### `TestTemplateUpload.test_upload_template_rejects_non_pptx` — method · line 117

```
def test_upload_template_rejects_non_pptx(self, client)
```

Posts a text file to the template endpoint and asserts a 400 response mentioning PPTX.

#### `TestTemplateUpload.test_upload_template_rejects_docx` — method · line 140

```
def test_upload_template_rejects_docx(self, client)
```

Posts a DOCX file to the template endpoint and asserts a 400 response.

#### `TestTemplateUpload.test_upload_template_rejects_duplicate` — method · line 163

```
def test_upload_template_rejects_duplicate(self, client)
```

Uploads a template and checks that uploading a duplicate template is rejected.

#### `TestTemplateUpload.test_upload_template_for_nonexistent_project` — method · line 192

```
def test_upload_template_for_nonexistent_project(self, client)
```

Posts a template for a nonexistent project and checks that the request is rejected.

### `TestSourceUpload` — class · line 203

```
class TestSourceUpload
```

Groups tests of project source-file uploads.

#### `TestSourceUpload.test_upload_single_source_returns_201` — method · line 207

```
def test_upload_single_source_returns_201(self, client)
```

Posts one source file to a created project and checks for a 201 response.

#### `TestSourceUpload.test_upload_multiple_sources` — method · line 230

```
def test_upload_multiple_sources(self, client)
```

Posts multiple source files to a project and checks the endpoint's response to the batch upload.

#### `TestSourceUpload.test_upload_source_returns_file_asset_schema` — method · line 260

```
def test_upload_source_returns_file_asset_schema(self, client)
```

Uploads a source file and checks that its response contains the expected FileAsset fields.

#### `TestSourceUpload.test_upload_source_rejects_unsupported_type` — method · line 291

```
def test_upload_source_rejects_unsupported_type(self, client)
```

Posts a source file with an unsupported type and checks that the upload is rejected.

#### `TestSourceUpload.test_upload_source_rejects_duplicate` — method · line 314

```
def test_upload_source_rejects_duplicate(self, client)
```

Uploads a source file and checks that uploading a duplicate is rejected.

#### `TestSourceUpload.test_upload_source_for_nonexistent_project` — method · line 343

```
def test_upload_source_for_nonexistent_project(self, client)
```

Posts a source file for a nonexistent project and checks that the request is rejected.

### `TestFileSizeValidation` — class · line 354

```
class TestFileSizeValidation
```

Groups tests of empty and oversized upload validation.

#### `TestFileSizeValidation.test_upload_empty_file_returns_400` — method · line 358

```
def test_upload_empty_file_returns_400(self, client)
```

Uploads an empty file and asserts that the endpoint returns status 400.

#### `TestFileSizeValidation.test_upload_oversized_file_returns_413` — method · line 381

```
def test_upload_oversized_file_returns_413(self, client)
```

Uploads a file exceeding the configured size limit and asserts that the endpoint returns status 413.

### `TestFileStorage` — class · line 404

```
class TestFileStorage
```

Groups tests of file storage metadata.

#### `TestFileStorage.test_file_persists_storage_path` — method · line 408

```
def test_file_persists_storage_path(self, client)
```

Uploads a file and checks that its storage path is persisted.

#### `TestFileStorage.test_file_computes_sha256` — method · line 442

```
def test_file_computes_sha256(self, client)
```

Uploads a file and checks that its recorded SHA-256 matches the uploaded bytes.

### `TestFileLimitEnforcement` — class · line 475

```
class TestFileLimitEnforcement
```

Groups tests of per-project source-file limits.

#### `TestFileLimitEnforcement.test_source_file_limit_enforced` — method · line 479

```
def test_source_file_limit_enforced(self, client)
```

Uploads source files up to and beyond the configured limit and checks that the limit is enforced.

# Dependencies

Project files this file uses:

- [backend/app/config.py](/files/backend/app/config.py.md)
- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)

Libraries: `hashlib`, `uuid`, `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
