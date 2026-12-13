---
type: Source File
title: backend/tests/test_generation.py
description: Tests generation prerequisites and the API responses for workflow runs, run slides, slide regeneration, and generation validation.
resource: backend/tests/test_generation.py
tags:
- python
- tests
role: Tests
language: python
lines: 363
symbols: 20
source_sha256: 4a4ec5a36834ef001e7361eeb49851e2cba963b9dc8816ff7b7eb8dcefdb5830
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Tests generation prerequisites and the API responses for workflow runs, run slides, slide regeneration, and generation validation.

# Functions and classes

### `client` — function · line 29

```
def client()
```

Creates the database tables and yields a FastAPI test client for the module.

### `db_session` — function · line 37

```
def db_session()
```

Yields a SQLAlchemy session for a test and closes it afterward.

### `TestGenerationWorkflow` — class · line 46

```
class TestGenerationWorkflow
```

Groups tests of project generation prerequisites and responses.

#### `TestGenerationWorkflow.test_generation_requires_approved_plan` — method · line 50

```
def test_generation_requires_approved_plan(self, client)
```

Creates a project without an approved plan, requests generation, and checks for a 409 response mentioning approval.

#### `TestGenerationWorkflow.test_generation_with_draft_plan_fails` — method · line 70

```
def test_generation_with_draft_plan_fails(self, client)
```

Creates a project and draft plan, requests generation, and asserts that generation returns status 409.

#### `TestGenerationWorkflow.test_generation_returns_workflow_run` — method · line 91

```
def test_generation_returns_workflow_run(self, client)
```

Creates and approves a plan, requests generation, and checks the response status for the generation workflow.

### `TestGenerationRuns` — class · line 127

```
class TestGenerationRuns
```

Groups tests of listing and retrieving project workflow runs.

#### `TestGenerationRuns.test_list_runs_returns_items_and_total` — method · line 131

```
def test_list_runs_returns_items_and_total(self, client)
```

Creates a project, lists its runs, and checks for an items list and integer total.

#### `TestGenerationRuns.test_get_run_returns_workflow_run_schema` — method · line 155

```
def test_get_run_returns_workflow_run_schema(self, client)
```

Requests a run and checks that the response has the expected WorkflowRun fields.

#### `TestGenerationRuns.test_list_runs_for_nonexistent_project` — method · line 174

```
def test_list_runs_for_nonexistent_project(self, client)
```

Lists runs for a nonexistent project and checks the endpoint's response.

### `TestRunSlides` — class · line 181

```
class TestRunSlides
```

Groups tests of listing slides belonging to a workflow run.

#### `TestRunSlides.test_list_slides_returns_items` — method · line 185

```
def test_list_slides_returns_items(self, client)
```

Requests slides for a run and checks that the response contains an items list.

#### `TestRunSlides.test_list_slides_for_nonexistent_run` — method · line 205

```
def test_list_slides_for_nonexistent_run(self, client)
```

Requests slides for a nonexistent run and checks that the endpoint's response indicates the run is missing.

### `TestSlideRegeneration` — class · line 225

```
class TestSlideRegeneration
```

Groups tests of slide regeneration requirements and inputs.

#### `TestSlideRegeneration.test_regenerate_requires_existing_slide` — method · line 229

```
def test_regenerate_requires_existing_slide(self, client)
```

Requests regeneration for a nonexistent slide and checks that the request is rejected.

#### `TestSlideRegeneration.test_regenerate_requires_project` — method · line 252

```
def test_regenerate_requires_project(self, client)
```

Requests slide regeneration without a valid project and checks that the request is rejected.

#### `TestSlideRegeneration.test_regenerate_accepts_change_instruction` — method · line 263

```
def test_regenerate_accepts_change_instruction(self, client)
```

Requests regeneration of a slide with a change instruction and checks that the instruction is accepted by the endpoint.

### `TestGenerationValidation` — class · line 289

```
class TestGenerationValidation
```

Groups tests of pre-generation conflict and layout-mapping validation.

#### `TestGenerationValidation.test_generation_checks_unresolved_conflicts` — method · line 293

```
def test_generation_checks_unresolved_conflicts(self, client)
```

Requests generation while conflicts are unresolved and checks that the validation prevents generation.

#### `TestGenerationValidation.test_generation_checks_layout_mappings` — method · line 329

```
def test_generation_checks_layout_mappings(self, client)
```

Requests generation without required layout mappings and checks that the validation prevents generation.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)

Libraries: `uuid`, `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
