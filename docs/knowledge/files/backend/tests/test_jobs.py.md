---
type: Source File
title: backend/tests/test_jobs.py
description: 'Tests: `test_engine`, `db_session`, `client`, `test_user` and 8 more.'
resource: backend/tests/test_jobs.py
tags:
- python
- tests
role: Tests
language: python
lines: 379
symbols: 28
source_sha256: ace12b35e9fec8cfb8bba90073fb4c99267d0a62cb1e076103471f98a1d22e7e
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Tests: `test_engine`, `db_session`, `client`, `test_user` and 8 more.

# Functions and classes

### `test_engine` — function · line 40

```
def test_engine()
```

Create test database engine.

### `db_session` — function · line 49

```
def db_session(test_engine)
```

Create a database session for each test.

### `client` — function · line 61

```
def client()
```

Create a test client.

### `test_user` — function · line 67

```
def test_user(db_session: Session) -> User
```

Create a test user.

### `admin_user` — function · line 79

```
def admin_user(db_session: Session) -> User
```

Create an admin user.

### `user_token` — function · line 91

```
def user_token(test_user: User) -> str
```

Create an access token for the test user.

### `admin_token` — function · line 97

```
def admin_token(admin_user: User) -> str
```

Create an access token for the admin user.

### `TestJobCreation` — class · line 102

```
class TestJobCreation
```

Tests for job creation.

#### `TestJobCreation.test_create_job_success` — method · line 105

```
def test_create_job_success(self, client: TestClient, user_token: str)
```

Create job with valid brief returns 201.

#### `TestJobCreation.test_create_job_with_duration` — method · line 131

```
def test_create_job_with_duration(self, client: TestClient, user_token: str)
```

Create job with duration instead of slide count.

#### `TestJobCreation.test_create_job_requires_slide_count_or_duration` — method · line 153

```
def test_create_job_requires_slide_count_or_duration(self, client: TestClient, user_token: str)
```

Job creation requires slide_count or duration_minutes.

#### `TestJobCreation.test_create_job_validates_required_fields` — method · line 174

```
def test_create_job_validates_required_fields(self, client: TestClient, user_token: str)
```

Job creation validates all required fields.

#### `TestJobCreation.test_create_job_validates_aspect_ratio` — method · line 188

```
def test_create_job_validates_aspect_ratio(self, client: TestClient, user_token: str)
```

Job creation validates aspect_ratio enum.

### `TestJobRetrieval` — class · line 211

```
class TestJobRetrieval
```

Tests for job retrieval.

#### `TestJobRetrieval.test_get_job_by_id` — method · line 214

```
def test_get_job_by_id(self, client: TestClient, user_token: str, test_user: User, db_session: Session)
```

Get job by ID returns job details.

#### `TestJobRetrieval.test_get_nonexistent_job_returns_404` — method · line 240

```
def test_get_nonexistent_job_returns_404(self, client: TestClient, user_token: str)
```

Get nonexistent job returns 404.

#### `TestJobRetrieval.test_cannot_access_other_user_job` — method · line 251

```
def test_cannot_access_other_user_job(self, client: TestClient, test_user: User, admin_user: User, db_session: Session)
```

Users cannot access jobs they don't own.

### `TestJobStatus` — class · line 277

```
class TestJobStatus
```

Tests for job status transitions.

#### `TestJobStatus.test_job_initial_status_is_queued` — method · line 280

```
def test_job_initial_status_is_queued(self, test_user: User, db_session: Session)
```

New jobs start with status 'queued'.

#### `TestJobStatus.test_update_job_status` — method · line 288

```
def test_update_job_status(self, test_user: User, db_session: Session)
```

Job status can be updated.

#### `TestJobStatus.test_invalid_status_rejected` — method · line 298

```
def test_invalid_status_rejected(self, test_user: User, db_session: Session)
```

Invalid status raises error.

### `TestClarificationQuestions` — class · line 307

```
class TestClarificationQuestions
```

Tests for clarification question handling.

#### `TestClarificationQuestions.test_set_clarification_questions` — method · line 310

```
def test_set_clarification_questions(self, test_user: User, db_session: Session)
```

Clarification questions can be set.

#### `TestClarificationQuestions.test_submit_clarification_answers` — method · line 325

```
def test_submit_clarification_answers(self, test_user: User, db_session: Session)
```

Clarification answers can be submitted.

#### `TestClarificationQuestions.test_clarification_endpoint` — method · line 337

```
def test_clarification_endpoint(self, client: TestClient, user_token: str, test_user: User, db_session: Session)
```

Clarification endpoint accepts answers.

### `TestJobOwnership` — class · line 355

```
class TestJobOwnership
```

Tests for job ownership isolation.

#### `TestJobOwnership.test_user_can_only_see_own_jobs` — method · line 358

```
def test_user_can_only_see_own_jobs(self, test_user: User, admin_user: User, db_session: Session)
```

Users can only retrieve their own jobs.

#### `TestJobOwnership.test_job_belongs_to_creator` — method · line 373

```
def test_job_belongs_to_creator(self, test_user: User, db_session: Session)
```

Job user_id matches creator.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/models/presentation.py](/files/backend/app/models/presentation.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/services/auth.py](/files/backend/app/services/auth.py.md)
- [backend/app/services/job_orchestrator.py](/files/backend/app/services/job_orchestrator.py.md)

Libraries: `uuid`, `datetime`, `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
