# backend/tests/

* [__init__.py](/files/backend/tests/__init__.py.md) - Package init.
* [conftest.py](/files/backend/tests/conftest.py.md) - Provides backend test fixtures and setup that run tests against the application, its database, and its startup state.
* [test_api_contract.py](/files/backend/tests/test_api_contract.py.md) - Validates response shapes and error contracts for the application's health, project, upload, search, plan, generation, conflict, and mapping endpoints.
* [test_deletion.py](/files/backend/tests/test_deletion.py.md) - Tests the project deletion API, including deletion state, responses, and validation.
* [test_end_to_end_workflow.py](/files/backend/tests/test_end_to_end_workflow.py.md) - Tests end-to-end project creation and presentation workflow API behavior, including uploads, analysis, planning, and conflicts.
* [test_extraction.py](/files/backend/tests/test_extraction.py.md) - Tests project content extraction, content search, content-unit responses, and classification workflow endpoints.
* [test_generation.py](/files/backend/tests/test_generation.py.md) - Tests generation prerequisites and the API responses for workflow runs, run slides, slide regeneration, and generation validation.
* [test_outputs.py](/files/backend/tests/test_outputs.py.md) - Tests output artifact metadata and the project output download API.
* [test_plans.py](/files/backend/tests/test_plans.py.md) - Tests creating, updating, approving, and validating project plans and their items through the API.
* [test_projects.py](/files/backend/tests/test_projects.py.md) - Tests project creation, listing, retrieval, settings, and initial workflow state through the API.
* [test_uploads.py](/files/backend/tests/test_uploads.py.md) - Tests the project template and source-file upload endpoints, including validation, storage, and file limits.
* [test_zz_api_smoke.py](/files/backend/tests/test_zz_api_smoke.py.md) - API smoke tests, written by the pipeline (AGENTIC_SDLC_API_SMOKE).
