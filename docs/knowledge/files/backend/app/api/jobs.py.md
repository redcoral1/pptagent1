---
type: Source File
title: backend/app/api/jobs.py
description: This file defines authenticated API routes for creating and managing presentation jobs, their sources, storylines, slides, generated artifacts, and quality checks.
resource: backend/app/api/jobs.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 805
symbols: 18
source_sha256: f0db3efc7b5cbc155c2971e3a966a3c6ad246a91d1697ff2a24c88bf68c262b1
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

This file defines authenticated API routes for creating and managing presentation jobs, their sources, storylines, slides, generated artifacts, and quality checks.

# Functions and classes

### `create_presentation_job` — API endpoint · line 93

```
def create_presentation_job(brief_data: dict[str, Any], db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> PresentationJob
```

Accepts a presentation brief, database session, and authenticated user, validates required brief fields, and returns the created presentation job.

### `get_job_details` — API endpoint · line 135

```
def get_job_details(job_id: uuid.UUID, db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> PresentationJob
```

Accepts a job UUID and authenticated user, verifies ownership, and returns the job or a not-found error.

### `upload_source` — API endpoint · line 165

```
async def upload_source(job_id: uuid.UUID, asset_kind: Literal['source', 'template']=Form(...), file: UploadFile=File(...), db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> SourceAsset
```

Accepts a job UUID, `source` or `template` asset kind, and uploaded file, then validates and returns the created source asset.

### `review_source` — API endpoint · line 215

```
def review_source(job_id: uuid.UUID, asset_id: uuid.UUID, data: ReviewRequest, db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> dict
```

Accepts a job UUID and source-review data, updates the review state of source facts, and returns the review result.

### `analyze_template` — API endpoint · line 253

```
def analyze_template(job_id: uuid.UUID, data: ThemeAnalyzeRequest, db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> ThemeProfile
```

Accepts a job UUID and template-analysis request, analyzes the job's template, and returns the resulting theme profile.

### `submit_clarifications` — API endpoint · line 291

```
def submit_clarifications(job_id: uuid.UUID, data: ClarificationRequest, db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> PresentationJob
```

Accepts a job UUID and clarification answers, submits them for the job, and returns the updated job-related response.

### `generate_storyline_endpoint` — API endpoint · line 324

```
def generate_storyline_endpoint(job_id: uuid.UUID, db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> PresentationJob
```

Accepts a job UUID and generation request, generates a storyline for the job, and returns its response.

### `get_storyline_details` — API endpoint · line 362

```
def get_storyline_details(job_id: uuid.UUID, db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> Storyline
```

Accepts a job UUID and returns the job's storyline details.

### `update_storyline_endpoint` — API endpoint · line 399

```
def update_storyline_endpoint(job_id: uuid.UUID, data: StorylineUpdate, db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> Storyline
```

Accepts a job UUID and storyline update data, updates the storyline, and returns the updated storyline response.

### `update_slide_lock_endpoint` — API endpoint · line 442

```
def update_slide_lock_endpoint(job_id: uuid.UUID, slide_id: uuid.UUID, data: SlideLockUpdate, db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> SlideSpec
```

Accepts a job UUID, slide identifier, and lock update, changes the slide's lock state, and returns the updated slide response.

### `update_element_endpoint` — API endpoint · line 480

```
def update_element_endpoint(job_id: uuid.UUID, slide_id: uuid.UUID, element_id: uuid.UUID, data: ElementUpdate, db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> ElementSpec
```

Accepts a job UUID, element identifier, and element update data, updates the slide element, and returns the updated element response.

### `generate_presentation_endpoint` — API endpoint · line 526

```
def generate_presentation_endpoint(job_id: uuid.UUID, data: GenerateRequest, db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> PresentationJob
```

Accepts a job UUID and generation request, starts presentation generation, and returns the generation or job response.

### `regenerate_presentation` — API endpoint · line 566

```
def regenerate_presentation(job_id: uuid.UUID, data: RegenerateRequest, db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> PresentationJob
```

Accepts a job UUID and regeneration request, regenerates presentation content, and returns the resulting response.

### `retry_failed_stage` — API endpoint · line 605

```
def retry_failed_stage(job_id: uuid.UUID, data: RetryRequest, db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> PresentationJob
```

Accepts a job UUID and retry request, retries a failed presentation-generation stage, and returns the retry result.

### `get_qa_status` — API endpoint · line 643

```
def get_qa_status(job_id: uuid.UUID, db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> QAResult
```

Accepts a job UUID and returns the job's quality-assurance status.

### `approve_artifact_endpoint` — API endpoint · line 678

```
def approve_artifact_endpoint(job_id: uuid.UUID, data: ApproveRequest, db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> PresentationArtifact
```

Accepts a job UUID, artifact identifier, and approval request, approves the artifact, and returns its response.

### `list_artifact_versions` — API endpoint · line 723

```
def list_artifact_versions(job_id: uuid.UUID, db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> dict
```

Accepts a job UUID and returns the available versions of its presentation artifacts.

### `export_artifact` — API endpoint · line 751

```
def export_artifact(job_id: uuid.UUID, format: Literal['pptx', 'pdf']=Query(...), db: Session=Depends(get_db), current_user: dict=Depends(get_current_user)) -> Response
```

Accepts a job UUID and artifact identifier, and returns the artifact as a streamed export response.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/artifact.py](/files/backend/app/models/artifact.py.md)
- [backend/app/models/presentation.py](/files/backend/app/models/presentation.py.md)
- [backend/app/models/source.py](/files/backend/app/models/source.py.md)
- [backend/app/models/storyline.py](/files/backend/app/models/storyline.py.md)
- [backend/app/schemas/job.py](/files/backend/app/schemas/job.py.md)
- [backend/app/security.py](/files/backend/app/security.py.md)
- [backend/app/services/__init__.py](/files/backend/app/services/__init__.py.md)
- [backend/app/services/job_orchestrator.py](/files/backend/app/services/job_orchestrator.py.md)
- [backend/app/services/presentation_generation.py](/files/backend/app/services/presentation_generation.py.md)

Libraries: `logging`, `uuid`, `typing`, `fastapi`, `fastapi.responses`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
