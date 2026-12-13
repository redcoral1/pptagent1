---
type: Source File
title: backend/tests/test_projects.py
description: Tests project creation, listing, retrieval, settings, and initial workflow state through the API.
resource: backend/tests/test_projects.py
tags:
- python
- tests
role: Tests
language: python
lines: 420
symbols: 25
source_sha256: 8b1f3ee7b3e2132b78c40478b1eaddca79f552c5d55dda28a12936f08ca356b5
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Tests project creation, listing, retrieval, settings, and initial workflow state through the API.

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

### `TestProjectCreation` — class · line 46

```
class TestProjectCreation
```

Groups tests of project creation and input validation.

#### `TestProjectCreation.test_create_project_returns_201` — method · line 50

```
def test_create_project_returns_201(self, client)
```

Posts a project name and settings and asserts that project creation returns status 201.

#### `TestProjectCreation.test_create_project_returns_project_detail` — method · line 66

```
def test_create_project_returns_project_detail(self, client)
```

Creates a project with description and settings and checks that the response includes ProjectDetail fields.

#### `TestProjectCreation.test_create_project_requires_name` — method · line 98

```
def test_create_project_requires_name(self, client)
```

Posts a project with an empty name and asserts that validation returns status 422.

#### `TestProjectCreation.test_create_project_validates_slide_count_range` — method · line 113

```
def test_create_project_validates_slide_count_range(self, client)
```

Posts settings with a zero minimum slide count and asserts that validation returns status 422.

#### `TestProjectCreation.test_create_project_validates_slide_count_order` — method · line 130

```
def test_create_project_validates_slide_count_order(self, client)
```

Posts settings whose minimum slide count exceeds the maximum and asserts that validation returns status 422.

#### `TestProjectCreation.test_create_project_with_defaults` — method · line 148

```
def test_create_project_with_defaults(self, client)
```

Creates a project with basic settings and checks the default slide counts, tone, language, and appendix preference.

### `TestProjectList` — class · line 170

```
class TestProjectList
```

Groups tests of the project-list endpoint and its response schema.

#### `TestProjectList.test_list_projects_returns_items_and_total` — method · line 173

```
def test_list_projects_returns_items_and_total(self, client)
```

Gets the project list and checks that the response contains an items array and integer total.

#### `TestProjectList.test_list_projects_includes_created_project` — method · line 184

```
def test_list_projects_includes_created_project(self, client)
```

Creates a project, lists projects, and checks that the created project appears in the results.

#### `TestProjectList.test_list_projects_summary_schema` — method · line 203

```
def test_list_projects_summary_schema(self, client)
```

Gets the project list and checks the fields in each project summary.

### `TestProjectRetrieval` — class · line 215

```
class TestProjectRetrieval
```

Groups tests of retrieving a project by ID.

#### `TestProjectRetrieval.test_get_project_returns_project_detail` — method · line 219

```
def test_get_project_returns_project_detail(self, client)
```

Creates a project, retrieves it by ID, and checks the ProjectDetail response.

#### `TestProjectRetrieval.test_get_nonexistent_project_returns_404` — method · line 243

```
def test_get_nonexistent_project_returns_404(self, client)
```

Gets a randomly generated project ID and asserts that the endpoint returns status 404.

#### `TestProjectRetrieval.test_get_project_includes_settings` — method · line 250

```
def test_get_project_includes_settings(self, client)
```

Creates and retrieves a project and checks that its settings are included.

#### `TestProjectRetrieval.test_get_project_includes_files` — method · line 286

```
def test_get_project_includes_files(self, client)
```

Creates and retrieves a project and checks that its files field is included.

#### `TestProjectRetrieval.test_get_project_includes_outputs` — method · line 306

```
def test_get_project_includes_outputs(self, client)
```

Creates and retrieves a project and checks that its outputs field is included.

### `TestProjectSettings` — class · line 326

```
class TestProjectSettings
```

Groups tests of project settings persistence and accepted values.

#### `TestProjectSettings.test_settings_persisted_correctly` — method · line 330

```
def test_settings_persisted_correctly(self, client)
```

Creates a project with settings, retrieves it, and checks that the settings persist correctly.

#### `TestProjectSettings.test_appendix_preference_values` — method · line 367

```
def test_appendix_preference_values(self, client)
```

Checks the accepted appendix-preference values when creating a project.

### `TestProjectWorkflowStage` — class · line 386

```
class TestProjectWorkflowStage
```

Groups tests of the initial workflow stage and status for new projects.

#### `TestProjectWorkflowStage.test_new_project_has_setup_stage` — method · line 390

```
def test_new_project_has_setup_stage(self, client)
```

Creates a project and checks that its initial workflow stage is setup.

#### `TestProjectWorkflowStage.test_new_project_has_active_status` — method · line 406

```
def test_new_project_has_active_status(self, client)
```

Creates a project and checks that its initial status is active.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)

Libraries: `uuid`, `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
