---
type: Source File
title: backend/tests/test_sources.py
description: 'Tests: `test_engine`, `db_session`, `client`, `test_user` and 9 more.'
resource: backend/tests/test_sources.py
tags:
- python
- tests
role: Tests
language: python
lines: 589
symbols: 42
source_sha256: 4371b7b06e1d6f2652c167d3be20206df3cfd544bbe8a2e707479a53ab4cdc1e
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Tests: `test_engine`, `db_session`, `client`, `test_user` and 9 more.

# Functions and classes

### `test_engine` — function · line 43

```
def test_engine()
```

Create test database engine.

### `db_session` — function · line 52

```
def db_session(test_engine)
```

Create a database session for each test.

### `client` — function · line 64

```
def client()
```

Create a test client.

### `test_user` — function · line 70

```
def test_user(db_session: Session) -> User
```

Create a test user.

### `user_token` — function · line 82

```
def user_token(test_user: User) -> str
```

Create an access token for the test user.

### `test_job` — function · line 88

```
def test_job(db_session: Session, test_user: User) -> PresentationJob
```

Create a test presentation job.

### `TestFileValidation` — class · line 105

```
class TestFileValidation
```

Tests for file validation.

#### `TestFileValidation.test_detect_media_type_pdf` — method · line 108

```
def test_detect_media_type_pdf(self)
```

Detect PDF media type.

#### `TestFileValidation.test_detect_media_type_png` — method · line 114

```
def test_detect_media_type_png(self)
```

Detect PNG media type.

#### `TestFileValidation.test_detect_media_type_jpeg` — method · line 120

```
def test_detect_media_type_jpeg(self)
```

Detect JPEG media type.

#### `TestFileValidation.test_detect_media_type_docx` — method · line 126

```
def test_detect_media_type_docx(self)
```

Detect DOCX media type.

#### `TestFileValidation.test_detect_media_type_xlsx` — method · line 132

```
def test_detect_media_type_xlsx(self)
```

Detect XLSX media type.

#### `TestFileValidation.test_detect_media_type_pptx` — method · line 138

```
def test_detect_media_type_pptx(self)
```

Detect PPTX media type.

#### `TestFileValidation.test_compute_sha256` — method · line 144

```
def test_compute_sha256(self)
```

SHA-256 hash is computed correctly.

#### `TestFileValidation.test_validate_source_file_valid` — method · line 151

```
def test_validate_source_file_valid(self)
```

Valid source file passes validation.

#### `TestFileValidation.test_validate_source_file_too_large` — method · line 162

```
def test_validate_source_file_too_large(self)
```

File exceeding size limit is rejected.

#### `TestFileValidation.test_validate_source_file_empty` — method · line 170

```
def test_validate_source_file_empty(self)
```

Empty file is rejected.

#### `TestFileValidation.test_validate_source_file_unsupported_type` — method · line 178

```
def test_validate_source_file_unsupported_type(self)
```

Unsupported source file type is rejected.

#### `TestFileValidation.test_validate_template_file_valid` — method · line 186

```
def test_validate_template_file_valid(self)
```

Valid template file passes validation.

#### `TestFileValidation.test_validate_template_file_wrong_type` — method · line 194

```
def test_validate_template_file_wrong_type(self)
```

Non-PPTX template is rejected.

### `TestSourceUpload` — class · line 203

```
class TestSourceUpload
```

Tests for source file upload.

#### `TestSourceUpload.test_upload_source_file_success` — method · line 206

```
def test_upload_source_file_success(self, client: TestClient, user_token: str, test_job: PresentationJob)
```

Upload source file returns 201.

#### `TestSourceUpload.test_upload_template_file_success` — method · line 224

```
def test_upload_template_file_success(self, client: TestClient, user_token: str, test_job: PresentationJob)
```

Upload template file returns 201.

#### `TestSourceUpload.test_upload_rejected_file_type` — method · line 240

```
def test_upload_rejected_file_type(self, client: TestClient, user_token: str, test_job: PresentationJob)
```

Upload of rejected file type returns 201 with rejected status.

#### `TestSourceUpload.test_upload_to_nonexistent_job` — method · line 257

```
def test_upload_to_nonexistent_job(self, client: TestClient, user_token: str)
```

Upload to nonexistent job returns 404.

#### `TestSourceUpload.test_upload_unauthenticated` — method · line 271

```
def test_upload_unauthenticated(self, client: TestClient, test_job: PresentationJob)
```

Upload without authentication returns 401.

#### `TestSourceUpload.test_upload_to_other_user_job` — method · line 283

```
def test_upload_to_other_user_job(self, client: TestClient, db_session: Session, test_user: User)
```

Upload to another user's job returns 404.

### `TestSourceAssetModel` — class · line 319

```
class TestSourceAssetModel
```

Tests for SourceAsset model operations.

#### `TestSourceAssetModel.test_create_source_asset` — method · line 322

```
def test_create_source_asset(self, db_session: Session, test_job: PresentationJob, test_user: User)
```

Create source asset stores file data.

#### `TestSourceAssetModel.test_source_asset_sha256_matches_content` — method · line 342

```
def test_source_asset_sha256_matches_content(self, db_session: Session, test_job: PresentationJob, test_user: User)
```

Source asset SHA-256 matches content.

### `TestFactReview` — class · line 359

```
class TestFactReview
```

Tests for fact review decisions.

#### `TestFactReview.test_review_facts_endpoint` — method · line 362

```
def test_review_facts_endpoint(self, client: TestClient, user_token: str, test_job: PresentationJob, db_session: Session)
```

Review facts endpoint records decisions.

#### `TestFactReview.test_review_nonexistent_asset` — method · line 410

```
def test_review_nonexistent_asset(self, client: TestClient, user_token: str, test_job: PresentationJob)
```

Review of nonexistent asset returns 404.

### `TestTemplateAnalysis` — class · line 427

```
class TestTemplateAnalysis
```

Tests for template analysis.

#### `TestTemplateAnalysis.test_analyze_template_endpoint` — method · line 430

```
def test_analyze_template_endpoint(self, client: TestClient, user_token: str, test_job: PresentationJob, db_session: Session)
```

Analyze template creates theme profile.

#### `TestTemplateAnalysis.test_analyze_nonexistent_asset` — method · line 454

```
def test_analyze_nonexistent_asset(self, client: TestClient, user_token: str, test_job: PresentationJob)
```

Analyze nonexistent asset returns 404.

### `TestProvenance` — class · line 467

```
class TestProvenance
```

Tests for source provenance tracking.

#### `TestProvenance.test_source_reference_creation` — method · line 470

```
def test_source_reference_creation(self, db_session: Session, test_job: PresentationJob, test_user: User)
```

Source reference can be created and linked.

#### `TestProvenance.test_fact_with_source_references` — method · line 497

```
def test_fact_with_source_references(self, db_session: Session, test_job: PresentationJob, test_user: User)
```

Fact can reference source material.

### `TestConflictDetection` — class · line 537

```
class TestConflictDetection
```

Tests for conflicting source claims.

#### `TestConflictDetection.test_conflicting_facts_grouped` — method · line 540

```
def test_conflicting_facts_grouped(self, db_session: Session, test_job: PresentationJob)
```

Conflicting facts can be grouped together.

#### `TestConflictDetection.test_fact_with_warning` — method · line 573

```
def test_fact_with_warning(self, db_session: Session, test_job: PresentationJob)
```

Fact can have extraction warning.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/models/presentation.py](/files/backend/app/models/presentation.py.md)
- [backend/app/models/source.py](/files/backend/app/models/source.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/services/auth.py](/files/backend/app/services/auth.py.md)
- [backend/app/services/job_orchestrator.py](/files/backend/app/services/job_orchestrator.py.md)
- [backend/app/services/file_processing.py](/files/backend/app/services/file_processing.py.md)

Libraries: `uuid`, `datetime`, `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
