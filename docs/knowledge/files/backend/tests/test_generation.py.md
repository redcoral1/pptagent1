---
type: Source File
title: backend/tests/test_generation.py
description: 'Tests: `test_engine`, `db_session`, `client`, `test_user` and 8 more.'
resource: backend/tests/test_generation.py
tags:
- python
- tests
role: Tests
language: python
lines: 436
symbols: 26
source_sha256: b9bdf4f89178f6ddb40e59afd474a5b0c440e5a852fc0c5a8752dab1307aae5b
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Tests: `test_engine`, `db_session`, `client`, `test_user` and 8 more.

# Functions and classes

### `test_engine` — function · line 53

```
def test_engine()
```

Create test database engine.

### `db_session` — function · line 62

```
def db_session(test_engine)
```

Create a database session for each test.

### `client` — function · line 74

```
def client()
```

Create a test client.

### `test_user` — function · line 80

```
def test_user(db_session: Session) -> User
```

Create a test user.

### `user_token` — function · line 92

```
def user_token(test_user: User) -> str
```

Create an access token for the test user.

### `test_job` — function · line 98

```
def test_job(db_session: Session, test_user: User) -> PresentationJob
```

Create a test presentation job.

### `test_storyline` — function · line 116

```
def test_storyline(db_session: Session, test_job: PresentationJob) -> Storyline
```

Create a test storyline.

### `TestStorylineGeneration` — class · line 140

```
class TestStorylineGeneration
```

Tests for storyline generation.

#### `TestStorylineGeneration.test_generate_storyline_endpoint` — method · line 143

```
def test_generate_storyline_endpoint(self, client: TestClient, user_token: str, test_job: PresentationJob)
```

Storyline generation endpoint returns 202.

#### `TestStorylineGeneration.test_get_storyline` — method · line 153

```
def test_get_storyline(self, client: TestClient, user_token: str, test_storyline: Storyline)
```

Get storyline returns storyline data.

#### `TestStorylineGeneration.test_update_storyline` — method · line 165

```
def test_update_storyline(self, client: TestClient, user_token: str, test_storyline: Storyline)
```

Update storyline saves changes.

### `TestSlideLocking` — class · line 190

```
class TestSlideLocking
```

Tests for slide locking.

#### `TestSlideLocking.test_lock_slide` — method · line 193

```
def test_lock_slide(self, client: TestClient, user_token: str, test_storyline: Storyline, db_session: Session)
```

Locking a slide sets is_locked to True.

#### `TestSlideLocking.test_unlock_slide` — method · line 218

```
def test_unlock_slide(self, client: TestClient, user_token: str, test_storyline: Storyline, db_session: Session)
```

Unlocking a slide sets is_locked to False.

### `TestPresentationGeneration` — class · line 244

```
class TestPresentationGeneration
```

Tests for presentation generation.

#### `TestPresentationGeneration.test_generate_presentation_endpoint` — method · line 247

```
def test_generate_presentation_endpoint(self, client: TestClient, user_token: str, test_job: PresentationJob, test_storyline: Storyline)
```

Generate presentation endpoint returns 202.

#### `TestPresentationGeneration.test_regenerate_content_endpoint` — method · line 258

```
def test_regenerate_content_endpoint(self, client: TestClient, user_token: str, test_job: PresentationJob, test_storyline: Storyline, db_session: Session)
```

Regenerate content endpoint returns 202.

#### `TestPresentationGeneration.test_retry_failed_stage` — method · line 284

```
def test_retry_failed_stage(self, client: TestClient, user_token: str, test_job: PresentationJob)
```

Retry endpoint returns 202.

### `TestQAResults` — class · line 298

```
class TestQAResults
```

Tests for QA results.

#### `TestQAResults.test_get_qa_status` — method · line 301

```
def test_get_qa_status(self, client: TestClient, user_token: str, test_job: PresentationJob, db_session: Session)
```

Get QA status returns QA results.

#### `TestQAResults.test_qa_blocks_approval_on_fail` — method · line 320

```
def test_qa_blocks_approval_on_fail(self, client: TestClient, user_token: str, test_job: PresentationJob, db_session: Session)
```

Critical QA defects block approval.

### `TestArtifactApproval` — class · line 348

```
class TestArtifactApproval
```

Tests for artifact approval and export.

#### `TestArtifactApproval.test_approve_artifact` — method · line 351

```
def test_approve_artifact(self, client: TestClient, user_token: str, test_job: PresentationJob, test_user: User, db_session: Session)
```

Approve artifact sets approval status.

#### `TestArtifactApproval.test_list_artifact_versions` — method · line 380

```
def test_list_artifact_versions(self, client: TestClient, user_token: str, test_job: PresentationJob, db_session: Session)
```

List artifact versions returns all versions.

#### `TestArtifactApproval.test_export_approved_artifact` — method · line 396

```
def test_export_approved_artifact(self, client: TestClient, user_token: str, test_job: PresentationJob, test_user: User, db_session: Session)
```

Export approved artifact returns file.

#### `TestArtifactApproval.test_export_rejects_unapproved_artifact` — method · line 419

```
def test_export_rejects_unapproved_artifact(self, client: TestClient, user_token: str, test_job: PresentationJob, db_session: Session)
```

Export rejects unapproved artifact.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/models/artifact.py](/files/backend/app/models/artifact.py.md)
- [backend/app/models/presentation.py](/files/backend/app/models/presentation.py.md)
- [backend/app/models/storyline.py](/files/backend/app/models/storyline.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/services/auth.py](/files/backend/app/services/auth.py.md)
- [backend/app/services/job_orchestrator.py](/files/backend/app/services/job_orchestrator.py.md)
- [backend/app/services/presentation_generation.py](/files/backend/app/services/presentation_generation.py.md)

Libraries: `uuid`, `datetime`, `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
