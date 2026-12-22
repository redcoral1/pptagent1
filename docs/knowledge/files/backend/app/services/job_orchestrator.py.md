---
type: Source File
title: backend/app/services/job_orchestrator.py
description: Provides database operations for presentation jobs and their storylines, slides, elements, artifacts, quality checks, facts, themes, and audit events.
resource: backend/app/services/job_orchestrator.py
tags:
- python
- business-logic-service
role: Business logic (service)
language: python
lines: 511
symbols: 30
source_sha256: 26c595f9d301c5f8f4f8155db4a27a58a94b81b047979115eeddaeef70041bfb
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Provides database operations for presentation jobs and their storylines, slides, elements, artifacts, quality checks, facts, themes, and audit events.

# Functions and classes

### `create_job` — function · line 61

```
def create_job(db: Session, user_id: uuid.UUID, brief: dict[str, Any]) -> PresentationJob
```

Uses a database session, user ID, and brief to create and return a queued presentation job, then records a job-created audit event.

### `get_job` — function · line 83

```
def get_job(db: Session, job_id: uuid.UUID) -> PresentationJob | None
```

Uses a database session and job ID to return the matching presentation job or None.

### `get_user_jobs` — function · line 88

```
def get_user_jobs(db: Session, user_id: uuid.UUID) -> list[PresentationJob]
```

Uses a database session and user ID to return that user’s jobs ordered by creation time, newest first.

### `update_job_status` — function · line 98

```
def update_job_status(db: Session, job: PresentationJob, status: str, stage: str | None=None, checkpoint: dict[str, Any] | None=None) -> PresentationJob
```

Uses a database session, job, status, and optional stage and checkpoint to validate and save the job’s workflow state, then returns the refreshed job.

### `set_clarification_questions` — function · line 126

```
def set_clarification_questions(db: Session, job: PresentationJob, questions: list[dict[str, Any]]) -> PresentationJob
```

Uses a database session, job, and question list to save clarification questions, set the job status to clarification_required, and return the refreshed job.

### `submit_clarification_answers` — function · line 141

```
def submit_clarification_answers(db: Session, job: PresentationJob, answers: dict[str, str], proceed: bool) -> PresentationJob
```

Uses a database session, job, answer mapping, and proceed flag to save the clarification response and update the job state, then returns the refreshed job.

### `create_storyline` — function · line 166

```
def create_storyline(db: Session, job: PresentationJob, content: dict[str, Any]) -> Storyline
```

Uses a database session, job, and storyline content to create the next-version draft storyline, record an audit event, and return it.

### `get_storyline` — function · line 195

```
def get_storyline(db: Session, storyline_id: uuid.UUID) -> Storyline | None
```

Uses a database session and storyline ID to return the matching storyline or None.

### `get_job_storyline` — function · line 200

```
def get_job_storyline(db: Session, job_id: uuid.UUID) -> Storyline | None
```

Uses a database session and job ID to return that job’s latest-version storyline or None.

### `update_storyline` — function · line 210

```
def update_storyline(db: Session, storyline: Storyline, content: dict[str, Any]) -> Storyline
```

Uses a database session, storyline, and replacement content to save the content and return the refreshed storyline.

### `create_slide_specs` — function · line 224

```
def create_slide_specs(db: Session, storyline: Storyline, slides_data: list[dict[str, Any]]) -> list[SlideSpec]
```

Creates slide-spec records for a storyline from supplied slide data and returns the created specs.

### `get_slide_spec` — function · line 250

```
def get_slide_spec(db: Session, slide_id: uuid.UUID) -> SlideSpec | None
```

Looks up and returns a slide spec using the supplied database session and identifier, or returns None if no match exists.

### `update_slide_lock` — function · line 255

```
def update_slide_lock(db: Session, slide: SlideSpec, is_locked: bool) -> SlideSpec
```

Updates a slide spec’s lock state using the supplied database session and slide data, then returns the updated record.

### `create_element_spec` — function · line 269

```
def create_element_spec(db: Session, slide: SlideSpec, element_kind: str, content: dict[str, Any], component_manifest_id: uuid.UUID | None=None, source_reference_ids: list[str] | None=None) -> ElementSpec
```

Creates an element spec from the supplied database session and element data, then returns the created record.

### `get_element_spec` — function · line 292

```
def get_element_spec(db: Session, element_id: uuid.UUID) -> ElementSpec | None
```

Looks up and returns an element spec using the supplied database session and identifier, or returns None if no match exists.

### `update_element_spec` — function · line 297

```
def update_element_spec(db: Session, element: ElementSpec, content: dict[str, Any] | None=None, is_locked: bool | None=None) -> ElementSpec
```

Updates an element spec using the supplied database session and replacement data, then returns the updated record.

### `create_artifact` — function · line 315

```
def create_artifact(db: Session, job: PresentationJob, version: int, format: str, file_data: bytes, change_summary: str='', generation_manifest: dict[str, Any] | None=None) -> PresentationArtifact
```

Creates a presentation artifact using the supplied database session and artifact data, then returns the created record.

### `get_artifact` — function · line 342

```
def get_artifact(db: Session, artifact_id: uuid.UUID) -> PresentationArtifact | None
```

Looks up and returns a presentation artifact using the supplied database session and identifier, or returns None if no match exists.

### `get_job_artifacts` — function · line 347

```
def get_job_artifacts(db: Session, job_id: uuid.UUID) -> list[PresentationArtifact]
```

Uses a database session and job ID to return the artifacts associated with that job.

### `approve_artifact` — function · line 357

```
def approve_artifact(db: Session, artifact: PresentationArtifact, approved_by: uuid.UUID) -> PresentationArtifact
```

Updates an artifact’s approval state using the supplied database session and artifact data, then returns the updated record.

### `create_qa_result` — function · line 373

```
def create_qa_result(db: Session, job: PresentationJob, status: str, findings: list[dict[str, Any]], artifact_id: uuid.UUID | None=None) -> QAResult
```

Creates a quality-assurance result using the supplied database session and result data, then returns the created record.

### `get_qa_result` — function · line 393

```
def get_qa_result(db: Session, job_id: uuid.UUID) -> QAResult | None
```

Looks up and returns a quality-assurance result using the supplied database session and identifier, or returns None if no match exists.

### `create_fact` — function · line 403

```
def create_fact(db: Session, job: PresentationJob, claim: str, value: dict[str, Any], fact_kind: str, unit: str | None=None, confidence: float | None=None, source_reference_ids: list[str] | None=None) -> Fact
```

Creates a fact record using the supplied database session and fact data, then returns the created record.

### `get_fact` — function · line 430

```
def get_fact(db: Session, fact_id: uuid.UUID) -> Fact | None
```

Looks up and returns a fact using the supplied database session and identifier, or returns None if no match exists.

### `update_fact_review` — function · line 435

```
def update_fact_review(db: Session, fact: Fact, decision: str) -> Fact
```

Updates a fact’s review state using the supplied database session and review data, then returns the updated record.

### `create_theme_profile` — function · line 448

```
def create_theme_profile(db: Session, job: PresentationJob, profile_data: dict[str, Any], source_asset_id: uuid.UUID | None=None) -> ThemeProfile
```

Creates a theme profile using the supplied database session and theme data, then returns the created record.

### `get_theme_profile` — function · line 468

```
def get_theme_profile(db: Session, profile_id: uuid.UUID) -> ThemeProfile | None
```

Looks up and returns a theme profile using the supplied database session and identifier, or returns None if no match exists.

### `get_job_theme_profile` — function · line 473

```
def get_job_theme_profile(db: Session, job_id: uuid.UUID) -> ThemeProfile | None
```

Uses a database session and job ID to return that job’s theme profile, if one exists.

### `confirm_theme_profile` — function · line 478

```
def confirm_theme_profile(db: Session, profile: ThemeProfile, confirmed: bool) -> ThemeProfile
```

Updates a theme profile’s confirmation state using the supplied database session and profile data, then returns the updated record.

### `_log_audit` — function · line 491

```
def _log_audit(db: Session, user_id: uuid.UUID | None, job_id: uuid.UUID | None, event_type: str, event_data: dict[str, Any]) -> None
```

Uses a database session, user ID, job ID, event name, and event details to record an audit event.

# Dependencies

Project files this file uses:

- [backend/app/models/artifact.py](/files/backend/app/models/artifact.py.md)
- [backend/app/models/audit.py](/files/backend/app/models/audit.py.md)
- [backend/app/models/presentation.py](/files/backend/app/models/presentation.py.md)
- [backend/app/models/source.py](/files/backend/app/models/source.py.md)
- [backend/app/models/storyline.py](/files/backend/app/models/storyline.py.md)

Libraries: `logging`, `uuid`, `datetime`, `typing`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
