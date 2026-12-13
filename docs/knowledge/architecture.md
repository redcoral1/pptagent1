---
type: Architecture
title: PPTAgent1 architecture
description: Stack, components, API, data model, screens and file map of PPTAgent1.
tags:
- architecture
- overview
stack:
- FastAPI
- SQLAlchemy
- Pydantic
- pandas
- React
- Vite
- axios
- React Router
- Recharts
- Docker
- PostgreSQL
files_documented: 61
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Overview

PPTAgent1 has 61 documented source files built with FastAPI, SQLAlchemy, Pydantic, pandas, React, Vite, axios, React Router, Recharts, Docker, PostgreSQL.

Start here, then open a file's doc for every function in it. Each doc links back to its source path; read the source only when the doc is not enough.

# Components

| Part | Files | Entry points |
|------|-------|--------------|
| `(repository root)` | 1 | - |
| `backend` | 32 | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| `frontend` | 28 | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md), [`frontend/src/main.jsx`](/files/frontend/src/main.jsx.md) |

# API endpoints

| Method | Path | File |
|--------|------|------|
| GET | `/` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/api/health` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/api/projects` | [`backend/app/api/projects.py`](/files/backend/app/api/projects.py.md) |
| POST | `/api/projects` | [`backend/app/api/projects.py`](/files/backend/app/api/projects.py.md) |
| DELETE | `/api/projects/{project_id}` | [`backend/app/api/projects.py`](/files/backend/app/api/projects.py.md) |
| GET | `/api/projects/{project_id}` | [`backend/app/api/projects.py`](/files/backend/app/api/projects.py.md) |
| POST | `/api/projects/{project_id}/classification` | [`backend/app/api/workflow.py`](/files/backend/app/api/workflow.py.md) |
| GET | `/api/projects/{project_id}/conflicts` | [`backend/app/api/workflow.py`](/files/backend/app/api/workflow.py.md) |
| PUT | `/api/projects/{project_id}/conflicts` | [`backend/app/api/workflow.py`](/files/backend/app/api/workflow.py.md) |
| GET | `/api/projects/{project_id}/content` | [`backend/app/api/content.py`](/files/backend/app/api/content.py.md) |
| POST | `/api/projects/{project_id}/extraction` | [`backend/app/api/workflow.py`](/files/backend/app/api/workflow.py.md) |
| POST | `/api/projects/{project_id}/generate` | [`backend/app/api/generation.py`](/files/backend/app/api/generation.py.md) |
| GET | `/api/projects/{project_id}/mappings` | [`backend/app/api/workflow.py`](/files/backend/app/api/workflow.py.md) |
| PUT | `/api/projects/{project_id}/mappings` | [`backend/app/api/workflow.py`](/files/backend/app/api/workflow.py.md) |
| GET | `/api/projects/{project_id}/outputs/{output_id}/download` | [`backend/app/api/outputs.py`](/files/backend/app/api/outputs.py.md) |
| GET | `/api/projects/{project_id}/plan` | [`backend/app/api/plans.py`](/files/backend/app/api/plans.py.md) |
| POST | `/api/projects/{project_id}/plan` | [`backend/app/api/plans.py`](/files/backend/app/api/plans.py.md) |
| PUT | `/api/projects/{project_id}/plan` | [`backend/app/api/plans.py`](/files/backend/app/api/plans.py.md) |
| GET | `/api/projects/{project_id}/runs` | [`backend/app/api/generation.py`](/files/backend/app/api/generation.py.md) |
| GET | `/api/projects/{project_id}/runs/{run_id}` | [`backend/app/api/generation.py`](/files/backend/app/api/generation.py.md) |
| GET | `/api/projects/{project_id}/runs/{run_id}/slides` | [`backend/app/api/generation.py`](/files/backend/app/api/generation.py.md) |
| POST | `/api/projects/{project_id}/slides/{slide_id}/regenerate` | [`backend/app/api/generation.py`](/files/backend/app/api/generation.py.md) |
| POST | `/api/projects/{project_id}/sources` | [`backend/app/api/files.py`](/files/backend/app/api/files.py.md) |
| POST | `/api/projects/{project_id}/template` | [`backend/app/api/files.py`](/files/backend/app/api/files.py.md) |
| GET | `/api/projects/{project_id}/template-analysis` | [`backend/app/api/template.py`](/files/backend/app/api/template.py.md) |
| POST | `/api/projects/{project_id}/template-analysis` | [`backend/app/api/template.py`](/files/backend/app/api/template.py.md) |
| GET | `/health` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/{full_path:path}` | [`backend/app/main.py`](/files/backend/app/main.py.md) |

# Data model

| Table | Model | Columns | File |
|-------|-------|---------|------|
| `presenter_audit_events` | `AuditEvent` | id, project_id, event_type, event_data, user_id, ip_address, created_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_conflicts` | `Conflict` | id, project_id, metric, comparison_context, content_unit_ids, severity, status, resolution, created_at, updated_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_content_unit_topics` | `ContentUnitTopic` | id, content_unit_id, topic_id, confidence, created_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_content_units` | `ContentUnit` | id, project_id, source_file_id, source_type, location, extracted_text, structured_value, extraction_confidence, source_date, evidence_status, duplicate_of_id, omission_reason | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_extracted_assets` | `ExtractedAsset` | id, project_id, source_file_id, asset_type, storage_path, original_format, width, height, extraction_confidence, created_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_file_assets` | `FileAsset` | id, project_id, role, original_name, media_type, sha256, size_bytes, storage_path, processing_status, warning, page_count, created_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_generated_slides` | `GeneratedSlide` | id, generation_run_id, plan_item_id, sequence, title, storage_path, status, created_at, updated_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_generation_runs` | `GenerationRun` | id, project_id, plan_id, status, stage, attempt_count, started_at, completed_at, last_error, selected_slide_ids, configuration, created_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_output_artifacts` | `OutputArtifact` | id, project_id, generation_run_id, artifact_type, version_number, storage_path, sha256, readiness, created_at, updated_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_project_settings` | `ProjectSettings` | id, project_id, purpose, audience, slide_count_min, slide_count_max, tone, language, presentation_type, must_include_topics, exclusions, appendix_preference | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_projects` | `Project` | id, name, description, workflow_stage, status, last_error, created_at, updated_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_qa_findings` | `QAFinding` | id, project_id, generation_run_id, finding_type, severity, description, slide_id, status, resolution, created_at, updated_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_slide_layout_mappings` | `SlideLayoutMapping` | id, plan_item_id, layout_id, pattern_id, reference_slide_id, confidence, rationale, warning, created_at, updated_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_slide_patterns` | `Pattern` | id, profile_id, pattern_name, communication_purpose, reference_slide_id, layout_id, confidence, rationale, user_corrected, created_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_slide_plan_items` | `SlidePlanItem` | id, plan_id, sequence, title, audience_takeaway, supporting_points, evidence_unit_ids, visual_type, proposed_pattern_id, speaker_notes, requires_user_input, created_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_slide_plans` | `SlidePlan` | id, project_id, version, status, approved_at, created_at, updated_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_source_citations` | `SourceCitation` | id, generated_slide_id, content_unit_id, citation_type, confidence, created_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_template_layouts` | `SlideMappingLayout` | id, profile_id, layout_name, layout_index, placeholders, reference_slide_id, confidence, created_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_template_profiles` | `TemplateProfile` | id, project_id, file_asset_id, slide_width, slide_height, theme_data, masters_data, brand_elements, constraints, analysis_status, created_at, updated_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |
| `presenter_topics` | `Topic` | id, project_id, name, description, parent_topic_id, created_at | [`backend/app/models.py`](/files/backend/app/models.py.md) |

# Screens

| URL | Component | File |
|-----|-----------|------|
| `/` | `ProjectList` | [`frontend/src/pages/ProjectList.jsx`](/files/frontend/src/pages/ProjectList.jsx.md) |
| `/projects/new` | `ProjectSetup` | [`frontend/src/pages/ProjectSetup.jsx`](/files/frontend/src/pages/ProjectSetup.jsx.md) |
| `/projects/:projectId` | `ProjectWorkspace` | [`frontend/src/pages/ProjectWorkspace.jsx`](/files/frontend/src/pages/ProjectWorkspace.jsx.md) |
| `*` | `ProjectList` | [`frontend/src/pages/ProjectList.jsx`](/files/frontend/src/pages/ProjectList.jsx.md) |

# File map

Every documented file, grouped by folder: path, role and a short description.

## Repository root

| File | Role | Description |
|------|------|-------------|
| [`Dockerfile`](/files/Dockerfile.md) | Container build | Builds the container image from node:20-slim, python:3.11-slim; starts with ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "3000"]. |

## `backend/`

| File | Role | Description |
|------|------|-------------|
| [`backend/requirements.txt`](/files/backend/requirements.txt.md) | Python dependencies | Python packages: fastapi, uvicorn, pydantic, pydantic-settings, sqlalchemy, psycopg2-binary, alembic, python-multipart, python-dotenv, httpx, boto3,… |
| [`backend/secretsmanager.py`](/files/backend/secretsmanager.py.md) | Python module | Python module: `_sanitize_db_url`, `get_secret`, `get_bedrock_model_id`, `get_aws_region` and 1 more. |

## `backend/app/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/__init__.py`](/files/backend/app/__init__.py.md) | Python module | Package init. |
| [`backend/app/agentic_db_schema.py`](/files/backend/app/agentic_db_schema.py.md) | Python module | Python module (agentic_db_schema.py). |
| [`backend/app/config.py`](/files/backend/app/config.py.md) | Configuration | Configuration: `Settings`. |
| [`backend/app/database.py`](/files/backend/app/database.py.md) | Database connection | Configures the SQLAlchemy database engine, session factory, ORM base, and database-session dependency. |
| [`backend/app/main.py`](/files/backend/app/main.py.md) | Application entry point | This file configures the FastAPI application, prepares database tables and schema updates, exposes health checks, and serves the frontend static application. |
| [`backend/app/models.py`](/files/backend/app/models.py.md) | Database models | Defines SQLAlchemy database models for projects, uploaded files, template analysis, content, slide planning, generation, quality findings, outputs, and audit… |
| [`backend/app/schemas.py`](/files/backend/app/schemas.py.md) | Request/response schemas | This file defines request and response schemas for workflow runs and API errors, including lenient conversion of database values in response fields. |
| [`backend/app/secretsmanager.py`](/files/backend/app/secretsmanager.py.md) | Python module | Python module: `_sanitize_db_url`, `get_secret`, `get_bedrock_model_id`, `get_aws_region` and 1 more. |
| [`backend/app/storage.py`](/files/backend/app/storage.py.md) | Python module | Python module: `get_storage_path`, `compute_sha256`, `compute_sha256_stream`, `save_file` and 6 more. |

## `backend/app/api/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/api/__init__.py`](/files/backend/app/api/__init__.py.md) | Python module | Package init. |
| [`backend/app/api/content.py`](/files/backend/app/api/content.py.md) | API routes | Provides a project content search endpoint that returns extracted content units with pagination. |
| [`backend/app/api/files.py`](/files/backend/app/api/files.py.md) | API routes | This file provides endpoints for uploading a project’s PowerPoint template and source PowerPoint or Word files. |
| [`backend/app/api/generation.py`](/files/backend/app/api/generation.py.md) | API routes | This file exposes API endpoints for listing generation runs and slides, starting generation, and regenerating slides for a project. |
| [`backend/app/api/outputs.py`](/files/backend/app/api/outputs.py.md) | API routes | Provides an endpoint for downloading ready presentation and traceability-report artifacts. |
| [`backend/app/api/plans.py`](/files/backend/app/api/plans.py.md) | API routes | This file provides endpoints to retrieve a project’s latest outline, create a draft plan, and save or approve plan items. |
| [`backend/app/api/projects.py`](/files/backend/app/api/projects.py.md) | API routes | This file provides endpoints to list, create, retrieve, and delete presentation projects and their associated settings or assets. |
| [`backend/app/api/template.py`](/files/backend/app/api/template.py.md) | API routes | Provides API routes to start template analysis and retrieve a project's template profile, layouts, and patterns. |
| [`backend/app/api/workflow.py`](/files/backend/app/api/workflow.py.md) | API routes | This file provides project workflow endpoints for starting extraction and classification, reviewing conflicts, and managing mappings. |

## `backend/tests/`

| File | Role | Description |
|------|------|-------------|
| [`backend/tests/__init__.py`](/files/backend/tests/__init__.py.md) | Tests | Package init. |
| [`backend/tests/conftest.py`](/files/backend/tests/conftest.py.md) | Tests | Provides backend test fixtures and setup that run tests against the application, its database, and its startup state. |
| [`backend/tests/test_api_contract.py`](/files/backend/tests/test_api_contract.py.md) | Tests | Validates response shapes and error contracts for the application's health, project, upload, search, plan, generation, conflict, and mapping endpoints. |
| [`backend/tests/test_deletion.py`](/files/backend/tests/test_deletion.py.md) | Tests | Tests the project deletion API, including deletion state, responses, and validation. |
| [`backend/tests/test_end_to_end_workflow.py`](/files/backend/tests/test_end_to_end_workflow.py.md) | Tests | Tests end-to-end project creation and presentation workflow API behavior, including uploads, analysis, planning, and conflicts. |
| [`backend/tests/test_extraction.py`](/files/backend/tests/test_extraction.py.md) | Tests | Tests project content extraction, content search, content-unit responses, and classification workflow endpoints. |
| [`backend/tests/test_generation.py`](/files/backend/tests/test_generation.py.md) | Tests | Tests generation prerequisites and the API responses for workflow runs, run slides, slide regeneration, and generation validation. |
| [`backend/tests/test_outputs.py`](/files/backend/tests/test_outputs.py.md) | Tests | Tests output artifact metadata and the project output download API. |
| [`backend/tests/test_plans.py`](/files/backend/tests/test_plans.py.md) | Tests | Tests creating, updating, approving, and validating project plans and their items through the API. |
| [`backend/tests/test_projects.py`](/files/backend/tests/test_projects.py.md) | Tests | Tests project creation, listing, retrieval, settings, and initial workflow state through the API. |
| [`backend/tests/test_uploads.py`](/files/backend/tests/test_uploads.py.md) | Tests | Tests the project template and source-file upload endpoints, including validation, storage, and file limits. |
| [`backend/tests/test_zz_api_smoke.py`](/files/backend/tests/test_zz_api_smoke.py.md) | Tests | API smoke tests, written by the pipeline (AGENTIC_SDLC_API_SMOKE). |

## `frontend/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/index.html`](/files/frontend/index.html.md) | HTML page | HTML page titled "PPTAgent1". |
| [`frontend/package.json`](/files/frontend/package.json.md) | Node package manifest | Package `pptagent1-frontend` v1.0.0; dependencies: axios, react, react-dom, react-router-dom, recharts; scripts: dev, build, test |
| [`frontend/vite.config.js`](/files/frontend/vite.config.js.md) | Build/tool configuration | Build/tool configuration (vite.config.js). |

## `frontend/scripts/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/scripts/agentic-syntax-check.cjs`](/files/frontend/scripts/agentic-syntax-check.cjs.md) | Script | Script (agentic-syntax-check.cjs). |

## `frontend/src/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) | App shell and routing | Defines the frontend application shell, brand header, navigation, and page routes. |
| [`frontend/src/App.smoke.test.jsx`](/files/frontend/src/App.smoke.test.jsx.md) | Tests | Render smoke test (generated by the pipeline — deterministic). |
| [`frontend/src/App.test.jsx`](/files/frontend/src/App.test.jsx.md) | Tests | Tests: `jsonResponse`. |
| [`frontend/src/agentic-base.css`](/files/frontend/src/agentic-base.css.md) | Stylesheet | Styles. |
| [`frontend/src/main.jsx`](/files/frontend/src/main.jsx.md) | Frontend entry point | Frontend entry point (main.jsx). |

## `frontend/src/components/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/components/ConflictReview.jsx`](/files/frontend/src/components/ConflictReview.jsx.md) | UI component | Displays a project’s source conflicts and lets the user save a resolution approach for unresolved conflicts. |
| [`frontend/src/components/ContentInventory.jsx`](/files/frontend/src/components/ContentInventory.jsx.md) | UI component | Displays searchable extracted content units for a project, including their text, topics, source location, and evidence status. |
| [`frontend/src/components/FileUpload.jsx`](/files/frontend/src/components/FileUpload.jsx.md) | UI component | Provides file-selection and upload controls for a project’s PowerPoint template or PowerPoint and Word source files. |
| [`frontend/src/components/GenerationStatus.jsx`](/files/frontend/src/components/GenerationStatus.jsx.md) | UI component | Lets users start project extraction, classification, and presentation generation, and displays retained workflow runs. |
| [`frontend/src/components/LayoutMapping.jsx`](/files/frontend/src/components/LayoutMapping.jsx.md) | UI component | Shows planned slide-to-template layout mappings and lets the user choose and save an available layout for each slide. |
| [`frontend/src/components/OutlineEditor.jsx`](/files/frontend/src/components/OutlineEditor.jsx.md) | UI component | Provides a project slide-outline editor for creating, arranging, validating, saving, and approving a presentation plan. |
| [`frontend/src/components/OutlineEditor.test.jsx`](/files/frontend/src/components/OutlineEditor.test.jsx.md) | UI component | Contains quarantined, skipped tests for outline validation and saving an approved, reordered slide plan. |
| [`frontend/src/components/OutputVersions.jsx`](/files/frontend/src/components/OutputVersions.jsx.md) | UI component | Lists a project’s output artifacts and allows ready artifacts to be downloaded. |
| [`frontend/src/components/ProjectSetup.test.jsx`](/files/frontend/src/components/ProjectSetup.test.jsx.md) | UI component | Tests project-creation defaults, required-field validation, and submission of project settings. |
| [`frontend/src/components/SlidePreview.jsx`](/files/frontend/src/components/SlidePreview.jsx.md) | UI component | Displays a project’s generation runs and slide previews, and lets users request regeneration of a selected slide. |
| [`frontend/src/components/SlidePreview.test.jsx`](/files/frontend/src/components/SlidePreview.test.jsx.md) | UI component | Tests slide-preview rendering, empty and error states, and submission of a selected slide’s regeneration request. |
| [`frontend/src/components/TemplateReview.jsx`](/files/frontend/src/components/TemplateReview.jsx.md) | UI component | Shows a project’s detected template profile and lets the user start template analysis. |

## `frontend/src/pages/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/pages/ProjectList.jsx`](/files/frontend/src/pages/ProjectList.jsx.md) | Page (screen) | This page loads and displays the project list with links to create or open projects. |
| [`frontend/src/pages/ProjectSetup.jsx`](/files/frontend/src/pages/ProjectSetup.jsx.md) | Page (screen) | This page collects a project brief and presentation settings, validates them, and creates a project. |
| [`frontend/src/pages/ProjectWorkspace.jsx`](/files/frontend/src/pages/ProjectWorkspace.jsx.md) | Page (screen) | This page displays a project’s status and workflow tabs, rendering the component for the selected project stage. |

## `frontend/src/services/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/services/api.js`](/files/frontend/src/services/api.js.md) | API client | This file provides functions for calling the project, workflow, slide, and output endpoints under `/api`. |
| [`frontend/src/services/http.js`](/files/frontend/src/services/http.js.md) | API client | This file provides the shared HTTP client that adds the `/api` base, serializes requests, parses responses, and reports errors. |

## `frontend/src/styles/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/styles/app.css`](/files/frontend/src/styles/app.css.md) | Stylesheet | Styles. |

## `frontend/src/test/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/test/setup.js`](/files/frontend/src/test/setup.js.md) | Script | Script (setup.js). |
