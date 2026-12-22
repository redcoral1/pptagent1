---
type: Source File
title: backend/app/services/presentation_generation.py
description: Generates and regenerates presentation storylines and presentation content, and coordinates job status and generated records.
resource: backend/app/services/presentation_generation.py
tags:
- python
- business-logic-service
role: Business logic (service)
language: python
lines: 408
symbols: 10
source_sha256: 8a0fe042ea6279726112d055789c0b36d1bc8800c3f76c9c37aab19fc06cea0f
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Generates and regenerates presentation storylines and presentation content, and coordinates job status and generated records.

# Functions and classes

### `generate_storyline` — function · line 41

```
def generate_storyline(db: Session, job: PresentationJob) -> Storyline
```

Uses a database session and presentation job to generate a storyline from the job brief and checkpoint, save its slide specs, update job status, and return the storyline.

### `_build_storyline_prompt` — function · line 93

```
def _build_storyline_prompt(brief: dict[str, Any], checkpoint: dict[str, Any]) -> str
```

Uses a presentation brief and checkpoint to build and return the text prompt for storyline generation.

### `_parse_storyline_response` — function · line 152

```
def _parse_storyline_response(response_text: str) -> dict[str, Any]
```

Parses a model response string as storyline JSON and returns its data, falling back to a minimal storyline structure if parsing fails.

### `regenerate_content` — function · line 184

```
def regenerate_content(db: Session, job: PresentationJob, scope: str, target_ids: list[uuid.UUID], instruction: str) -> PresentationJob
```

Uses a database session, job, regeneration scope, target IDs, and instruction to regenerate selected presentation content and returns the updated job.

### `_regenerate_deck` — function · line 227

```
def _regenerate_deck(db: Session, job: PresentationJob, instruction: str) -> PresentationJob
```

Regenerates deck-level content using the supplied job and regeneration instruction.

### `_regenerate_section` — function · line 262

```
def _regenerate_section(db: Session, job: PresentationJob, target_ids: list[uuid.UUID], instruction: str) -> PresentationJob
```

Regenerates section-level content using the supplied job, section target, and instruction.

### `_regenerate_slides` — function · line 273

```
def _regenerate_slides(db: Session, job: PresentationJob, target_ids: list[uuid.UUID], instruction: str) -> PresentationJob
```

Regenerates slide-level content for supplied targets using the job and instruction.

### `_regenerate_elements` — function · line 304

```
def _regenerate_elements(db: Session, job: PresentationJob, target_ids: list[uuid.UUID], instruction: str) -> PresentationJob
```

Regenerates element-level content for supplied targets using the job and instruction.

### `generate_presentation` — function · line 329

```
def generate_presentation(db: Session, job: PresentationJob, scope: str='deck') -> PresentationArtifact
```

Generates presentation output for the supplied job using a database session and returns the result of that generation operation.

### `retry_stage` — function · line 391

```
def retry_stage(db: Session, job: PresentationJob, stage: str) -> PresentationJob
```

Retries a specified processing stage for a presentation job using a database session and returns the result of the retry.

# Dependencies

Project files this file uses:

- [backend/app/models/presentation.py](/files/backend/app/models/presentation.py.md)
- [backend/app/models/storyline.py](/files/backend/app/models/storyline.py.md)
- [backend/app/services/__init__.py](/files/backend/app/services/__init__.py.md)
- [backend/app/services/job_orchestrator.py](/files/backend/app/services/job_orchestrator.py.md)
- [backend/app/models/artifact.py](/files/backend/app/models/artifact.py.md)

Libraries: `json`, `logging`, `uuid`, `typing`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
