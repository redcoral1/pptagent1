---
type: Source File
title: backend/app/schemas/job.py
description: Defines Pydantic request and response schemas for presentation jobs, uploaded assets, reviews, storylines, slides, generation, QA, approvals, artifacts, and components.
resource: backend/app/schemas/job.py
tags:
- python
- request-response-schemas
role: Request/response schemas
language: python
lines: 398
symbols: 38
source_sha256: 56fa9fb8bb1f17839371e9fe4e2f31b3f2f1aff3add06791b441bb16ab3252a3
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Defines Pydantic request and response schemas for presentation jobs, uploaded assets, reviews, storylines, slides, generation, QA, approvals, artifacts, and components.

# Functions and classes

### `_agentic_lenient_value` — function · line 13

```
def _agentic_lenient_value(cls, name, value)
```

Converts selected database values to a form compatible with a response model field, taking the model class, field name, and value and returning the adjusted or original value.

### `BriefInput` — class · line 60

```
class BriefInput(BaseModel)
```

Validates the presentation brief fields supplied when creating a job and returns a typed request model.

### `JobResponse` — class · line 78

```
class JobResponse(BaseModel)
```

Defines the response representation of a presentation job, including its identifiers, brief, status, stage, checkpoint, clarification questions, and timestamps.

#### `JobResponse._agentic_lenient` — method · line 95

```
def _agentic_lenient(cls, value, info)
```

Adapts each incoming job response field value through _agentic_lenient_value before Pydantic validates it.

### `SourceUpload` — class · line 99

```
class SourceUpload(BaseModel)
```

Validates the asset kind, source or template, supplied for a source upload request.

### `SourceResponse` — class · line 106

```
class SourceResponse(BaseModel)
```

Defines the response representation of an uploaded asset, including its job and uploader identifiers, file metadata, validation data, extracted content, and creation time.

#### `SourceResponse._agentic_lenient` — method · line 126

```
def _agentic_lenient(cls, value, info)
```

Adapts each incoming source response field value through _agentic_lenient_value before Pydantic validates it.

### `FactDecision` — class · line 130

```
class FactDecision(BaseModel)
```

Validates a fact review decision using a fact UUID and an accepted, rejected, or needs-clarification decision.

### `ReviewRequest` — class · line 138

```
class ReviewRequest(BaseModel)
```

Validates a non-empty list of fact decisions submitted for review.

### `ReviewResponse` — class · line 145

```
class ReviewResponse(BaseModel)
```

Defines a review result containing an optional reviewed-fact count and message.

#### `ReviewResponse._agentic_lenient` — method · line 154

```
def _agentic_lenient(cls, value, info)
```

Adapts each incoming review response field value through _agentic_lenient_value before Pydantic validates it.

### `ThemeAnalyzeRequest` — class · line 158

```
class ThemeAnalyzeRequest(BaseModel)
```

Validates the asset UUID used to request template analysis.

### `ThemeResponse` — class · line 165

```
class ThemeResponse(BaseModel)
```

Defines the response schema for template theme analysis.

#### `ThemeResponse._agentic_lenient` — method · line 180

```
def _agentic_lenient(cls, value, info)
```

Adapts each incoming theme response field value through _agentic_lenient_value before Pydantic validates it.

### `ClarificationRequest` — class · line 184

```
class ClarificationRequest(BaseModel)
```

Defines the request schema for submitting clarification information about a presentation job.

### `SlideSpecInput` — class · line 192

```
class SlideSpecInput(BaseModel)
```

Defines the input schema for a slide specification used in a storyline.

### `StorylineUpdate` — class · line 204

```
class StorylineUpdate(BaseModel)
```

Defines the request schema for updating a presentation storyline.

### `StorylineResponse` — class · line 213

```
class StorylineResponse(BaseModel)
```

Defines the response schema for a presentation storyline.

#### `StorylineResponse._agentic_lenient` — method · line 228

```
def _agentic_lenient(cls, value, info)
```

Adapts each incoming storyline response field value through _agentic_lenient_value before Pydantic validates it.

### `SlideResponse` — class · line 232

```
class SlideResponse(BaseModel)
```

Defines the response schema for a slide in a presentation storyline.

#### `SlideResponse._agentic_lenient` — method · line 250

```
def _agentic_lenient(cls, value, info)
```

Adapts each incoming slide response field value through _agentic_lenient_value before Pydantic validates it.

### `SlideLockUpdate` — class · line 254

```
class SlideLockUpdate(BaseModel)
```

Defines the request schema for changing a slide's locked state.

### `ElementUpdate` — class · line 261

```
class ElementUpdate(BaseModel)
```

Defines the request schema for updating a presentation element.

### `ElementResponse` — class · line 269

```
class ElementResponse(BaseModel)
```

Defines the response schema for a presentation element.

#### `ElementResponse._agentic_lenient` — method · line 286

```
def _agentic_lenient(cls, value, info)
```

Adapts each incoming element response field value through _agentic_lenient_value before Pydantic validates it.

### `GenerateRequest` — class · line 290

```
class GenerateRequest(BaseModel)
```

Defines the request schema for generating presentation output.

### `RegenerateRequest` — class · line 297

```
class RegenerateRequest(BaseModel)
```

Defines the request schema for regenerating presentation output.

### `RetryRequest` — class · line 306

```
class RetryRequest(BaseModel)
```

Defines the request schema for retrying a presentation operation.

### `QAResponse` — class · line 313

```
class QAResponse(BaseModel)
```

Defines the response schema for presentation quality-assurance results.

#### `QAResponse._agentic_lenient` — method · line 327

```
def _agentic_lenient(cls, value, info)
```

Adapts each incoming QA response field value through _agentic_lenient_value before Pydantic validates it.

### `ApproveRequest` — class · line 331

```
class ApproveRequest(BaseModel)
```

Defines the request schema for approving presentation output.

### `ArtifactResponse` — class · line 338

```
class ArtifactResponse(BaseModel)
```

Defines the response schema for a generated presentation artifact.

#### `ArtifactResponse._agentic_lenient` — method · line 355

```
def _agentic_lenient(cls, value, info)
```

Adapts each incoming artifact response field value through _agentic_lenient_value before Pydantic validates it.

### `ArtifactListResponse` — class · line 359

```
class ArtifactListResponse(BaseModel)
```

Defines the response schema for a list of presentation artifacts.

#### `ArtifactListResponse._agentic_lenient` — method · line 368

```
def _agentic_lenient(cls, value, info)
```

Adapts each incoming artifact-list response field value through _agentic_lenient_value before Pydantic validates it.

### `ComponentManifestInput` — class · line 372

```
class ComponentManifestInput(BaseModel)
```

Defines the request schema for a component manifest.

### `ComponentResponse` — class · line 381

```
class ComponentResponse(BaseModel)
```

Defines the response schema for a presentation component.

#### `ComponentResponse._agentic_lenient` — method · line 396

```
def _agentic_lenient(cls, value, info)
```

Adapts each incoming component response field value through _agentic_lenient_value before Pydantic validates it.

# Dependencies

Libraries: `pydantic`, `datetime`, `typing`, `uuid`

# Related

- [Architecture overview](/architecture.md)
