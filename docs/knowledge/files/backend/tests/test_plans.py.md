---
type: Source File
title: backend/tests/test_plans.py
description: Tests creating, updating, approving, and validating project plans and their items through the API.
resource: backend/tests/test_plans.py
tags:
- python
- tests
role: Tests
language: python
lines: 448
symbols: 19
source_sha256: 29755ce36edb9dd807e0bc5d74666730427b23ca0fafedcb2603e2653a962cb5
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Tests creating, updating, approving, and validating project plans and their items through the API.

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

### `TestPlanCreation` — class · line 46

```
class TestPlanCreation
```

Groups tests of project plan creation.

#### `TestPlanCreation.test_create_plan_returns_201` — method · line 50

```
def test_create_plan_returns_201(self, client)
```

Creates a project plan and asserts that the endpoint returns status 201.

#### `TestPlanCreation.test_create_plan_returns_plan_schema` — method · line 69

```
def test_create_plan_returns_plan_schema(self, client)
```

Creates a project plan and checks for its ID, project ID, version, status, and items fields.

#### `TestPlanCreation.test_create_plan_increments_version` — method · line 95

```
def test_create_plan_increments_version(self, client)
```

Creates two plans for one project and checks that their versions increment from one to two.

#### `TestPlanCreation.test_create_plan_for_nonexistent_project` — method · line 117

```
def test_create_plan_for_nonexistent_project(self, client)
```

Attempts to create a plan for a randomly generated project ID and checks for status 404.

### `TestPlanUpdate` — class · line 124

```
class TestPlanUpdate
```

Groups tests of updating a project's plan.

#### `TestPlanUpdate.test_update_plan_returns_200` — method · line 128

```
def test_update_plan_returns_200(self, client)
```

Creates a project and plan, updates the plan with an item, and asserts that the update returns status 200.

#### `TestPlanUpdate.test_update_plan_with_multiple_items` — method · line 162

```
def test_update_plan_with_multiple_items(self, client)
```

Updates a plan with multiple items and checks that their order is preserved.

#### `TestPlanUpdate.test_update_plan_approves_plan` — method · line 214

```
def test_update_plan_approves_plan(self, client)
```

Updates a plan with approval enabled and checks that it becomes approved.

#### `TestPlanUpdate.test_update_nonexistent_plan` — method · line 250

```
def test_update_nonexistent_plan(self, client)
```

Attempts to update a plan that does not exist and checks that the request is rejected.

### `TestPlanItemSchema` — class · line 275

```
class TestPlanItemSchema
```

Groups tests of required plan-item fields and evidence references.

#### `TestPlanItemSchema.test_plan_item_has_required_fields` — method · line 279

```
def test_plan_item_has_required_fields(self, client)
```

Creates or updates a plan item and checks that the response includes its required fields.

#### `TestPlanItemSchema.test_plan_item_with_evidence_references` — method · line 323

```
def test_plan_item_with_evidence_references(self, client)
```

Creates or updates a plan item with evidence unit IDs and checks that the references are represented in the response.

### `TestPlanApproval` — class · line 360

```
class TestPlanApproval
```

Groups tests of plan approval timestamps and subsequent drafts.

#### `TestPlanApproval.test_approval_sets_approved_at` — method · line 364

```
def test_approval_sets_approved_at(self, client)
```

Approves a plan and checks that its approved_at field is set.

#### `TestPlanApproval.test_draft_plan_has_no_approved_at` — method · line 400

```
def test_draft_plan_has_no_approved_at(self, client)
```

Creates a draft plan and checks that its approved_at field is unset.

#### `TestPlanApproval.test_can_create_new_draft_after_approval` — method · line 421

```
def test_can_create_new_draft_after_approval(self, client)
```

Approves a plan, creates another plan for the project, and checks that a new draft can be created.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)

Libraries: `uuid`, `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
