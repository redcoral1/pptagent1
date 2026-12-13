---
type: Source File
title: backend/app/schemas.py
description: This file defines request and response schemas for workflow runs and API errors, including lenient conversion of database values in response fields.
resource: backend/app/schemas.py
tags:
- python
- request-response-schemas
role: Request/response schemas
language: python
lines: 87
symbols: 5
source_sha256: 06162468e8e23186288bb32edd062f2389cb557f82fef97ce17959930d6fdb07
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

This file defines request and response schemas for workflow runs and API errors, including lenient conversion of database values in response fields.

# Functions and classes

### `_agentic_lenient_value` — function · line 12

```
def _agentic_lenient_value(cls, name, value)
```

Converts selected database values to match a model field’s declared type, including numeric or date values for strings, numeric values for integers, and JSON text for collection fields, and returns the converted or original value.

### `WorkflowRunCreate` — class · line 59

```
class WorkflowRunCreate(BaseModel)
```

Defines the request schema for creating a workflow run and accepts model attributes as input.

### `WorkflowRunResponse` — class · line 65

```
class WorkflowRunResponse(BaseModel)
```

Defines the response fields for a workflow run, including its IDs, status, stage, attempt count, timestamps, and last error, and accepts model attributes as input.

#### `WorkflowRunResponse._agentic_lenient` — method · line 79

```
def _agentic_lenient(cls, value, info)
```

Validates each workflow-run response field before normal validation by passing its value and field name to `_agentic_lenient_value` and returning the converted or original value.

### `ErrorResponse` — class · line 83

```
class ErrorResponse(BaseModel)
```

Defines an API error response containing the required string `detail` field.

# Dependencies

Libraries: `pydantic`, `datetime`, `typing`, `uuid`

# Related

- [Architecture overview](/architecture.md)
