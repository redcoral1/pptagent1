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
files_documented: 67
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Overview

PPTAgent1 has 67 documented source files built with FastAPI, SQLAlchemy, Pydantic, pandas, React, Vite, axios, React Router, Recharts, Docker, PostgreSQL.

Start here, then open a file's doc for every function in it. Each doc links back to its source path; read the source only when the doc is not enough.

# Components

| Part | Files | Entry points |
|------|-------|--------------|
| `(repository root)` | 1 | - |
| `backend` | 36 | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| `frontend` | 30 | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md), [`frontend/src/main.jsx`](/files/frontend/src/main.jsx.md), [`frontend/src/pages/StorylineEditorPage.test.jsx`](/files/frontend/src/pages/StorylineEditorPage.test.jsx.md) |

# API endpoints

| Method | Path | File |
|--------|------|------|
| GET | `/` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/admin` | [`backend/app/security.py`](/files/backend/app/security.py.md) |
| POST | `/api/admin/components` | [`backend/app/api/admin_components.py`](/files/backend/app/api/admin_components.py.md) |
| POST | `/api/auth/login` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/logout` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/password-reset/confirm` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/password-reset/request` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/refresh` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/signup` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| GET | `/api/health` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| POST | `/api/jobs` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| GET | `/api/jobs/{job_id}` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| POST | `/api/jobs/{job_id}/approve` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| POST | `/api/jobs/{job_id}/clarifications` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| GET | `/api/jobs/{job_id}/export` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| POST | `/api/jobs/{job_id}/generate` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| GET | `/api/jobs/{job_id}/qa` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| POST | `/api/jobs/{job_id}/regenerate` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| POST | `/api/jobs/{job_id}/retry` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| PATCH | `/api/jobs/{job_id}/slides/{slide_id}/elements/{element_id}` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| PATCH | `/api/jobs/{job_id}/slides/{slide_id}/lock` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| POST | `/api/jobs/{job_id}/sources` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| POST | `/api/jobs/{job_id}/sources/{asset_id}/review` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| GET | `/api/jobs/{job_id}/storyline` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| PUT | `/api/jobs/{job_id}/storyline` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| POST | `/api/jobs/{job_id}/storyline/generate` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| POST | `/api/jobs/{job_id}/template/analyze` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| GET | `/api/jobs/{job_id}/versions` | [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) |
| GET | `/health` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/health` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/{full_path:path}` | [`backend/app/main.py`](/files/backend/app/main.py.md) |

# Data model

| Table | Model | Columns | File |
|-------|-------|---------|------|
| `presentai_audit_events` | `AuditEvent` | id, user_id, job_id, event_type, event_data, created_at | [`backend/app/models/audit.py`](/files/backend/app/models/audit.py.md) |
| `presentai_component_manifests` | `ComponentManifest` | id, name, version, manifest, is_active, created_by, created_at | [`backend/app/models/component.py`](/files/backend/app/models/component.py.md) |
| `presentai_element_specs` | `ElementSpec` | id, slide_spec_id, component_manifest_id, element_kind, content, source_reference_ids, is_locked, created_at, updated_at | [`backend/app/models/storyline.py`](/files/backend/app/models/storyline.py.md) |
| `presentai_facts` | `Fact` | id, job_id, claim, value, unit, fact_kind, confidence, warning, conflict_group, source_reference_ids, review_status, created_at | [`backend/app/models/source.py`](/files/backend/app/models/source.py.md) |
| `presentai_password_reset_tokens` | `PasswordResetToken` | id, user_id, token_hash, expires_at, used_at, created_at | [`backend/app/models/user.py`](/files/backend/app/models/user.py.md) |
| `presentai_presentation_artifacts` | `PresentationArtifact` | id, job_id, version, format, file_data, change_summary, generation_manifest, approval_status, approved_by, created_at | [`backend/app/models/artifact.py`](/files/backend/app/models/artifact.py.md) |
| `presentai_presentation_jobs` | `PresentationJob` | id, user_id, brief, status, current_stage, checkpoint, clarification_questions, created_at, updated_at | [`backend/app/models/presentation.py`](/files/backend/app/models/presentation.py.md) |
| `presentai_qa_results` | `QAResult` | id, job_id, artifact_id, status, findings, created_at | [`backend/app/models/artifact.py`](/files/backend/app/models/artifact.py.md) |
| `presentai_refresh_tokens` | `RefreshToken` | id, user_id, token_hash, expires_at, revoked_at, created_at | [`backend/app/models/user.py`](/files/backend/app/models/user.py.md) |
| `presentai_slide_specs` | `SlideSpec` | id, storyline_id, position, purpose, headline, takeaway, supporting_content, is_locked, created_at, updated_at | [`backend/app/models/storyline.py`](/files/backend/app/models/storyline.py.md) |
| `presentai_source_assets` | `SourceAsset` | id, job_id, uploaded_by, asset_kind, filename, media_type, file_size_bytes, file_sha256, file_data, validation_status, validation_report, extracted_content | [`backend/app/models/source.py`](/files/backend/app/models/source.py.md) |
| `presentai_source_references` | `SourceReference` | id, source_asset_id, location_type, location_value, excerpt, source_metadata, created_at | [`backend/app/models/source.py`](/files/backend/app/models/source.py.md) |
| `presentai_storylines` | `Storyline` | id, job_id, version, content, status, created_at, updated_at | [`backend/app/models/storyline.py`](/files/backend/app/models/storyline.py.md) |
| `presentai_theme_profiles` | `ThemeProfile` | id, job_id, source_asset_id, profile_version, profile_data, confirmation_status, created_at | [`backend/app/models/source.py`](/files/backend/app/models/source.py.md) |
| `presentai_users` | `User` | id, email, password_hash, role, created_at, updated_at | [`backend/app/models/user.py`](/files/backend/app/models/user.py.md) |

# Screens

| URL | Component | File |
|-----|-----------|------|
| `/login` | `LoginPage` | [`frontend/src/pages/LoginPage.jsx`](/files/frontend/src/pages/LoginPage.jsx.md) |
| `/signup` | `SignupPage` | [`frontend/src/pages/SignupPage.jsx`](/files/frontend/src/pages/SignupPage.jsx.md) |
| `/password-reset` | `PasswordResetPage` | [`frontend/src/pages/PasswordResetPage.jsx`](/files/frontend/src/pages/PasswordResetPage.jsx.md) |
| `/jobs/new` | `JobCreatePage` | [`frontend/src/pages/JobCreatePage.jsx`](/files/frontend/src/pages/JobCreatePage.jsx.md) |
| `/jobs/:jobId` | `JobProgressPage` | [`frontend/src/pages/JobProgressPage.jsx`](/files/frontend/src/pages/JobProgressPage.jsx.md) |
| `/jobs/:jobId/review` | `JobReviewPage` | [`frontend/src/pages/JobReviewPage.jsx`](/files/frontend/src/pages/JobReviewPage.jsx.md) |
| `/jobs/:jobId/storyline` | `StorylineEditorPage` | [`frontend/src/pages/StorylineEditorPage.jsx`](/files/frontend/src/pages/StorylineEditorPage.jsx.md) |
| `/` | `Navigate` | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) |
| `*` | `Navigate` | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) |
| `/jobs/:jobId/storyline` | `StorylineEditorPage` | [`frontend/src/pages/StorylineEditorPage.jsx`](/files/frontend/src/pages/StorylineEditorPage.jsx.md) |

# File map

Every documented file, grouped by folder: path, role and a short description.

## Repository root

| File | Role | Description |
|------|------|-------------|
| [`Dockerfile`](/files/Dockerfile.md) | Container build | Builds the container image from node:20-slim, python:3.11-slim; starts with ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "3000"]. |

## `backend/`

| File | Role | Description |
|------|------|-------------|
| [`backend/requirements.txt`](/files/backend/requirements.txt.md) | Python dependencies | Python packages: fastapi, uvicorn, pydantic, pydantic-settings, sqlalchemy, alembic, psycopg2-binary, python-multipart, python-dotenv, httpx, boto3, passlib,… |
| [`backend/secretsmanager.py`](/files/backend/secretsmanager.py.md) | Python module | Python module: `_sanitize_db_url`, `get_secret`, `get_bedrock_model_id`, `get_aws_region` and 1 more. |

## `backend/app/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/__init__.py`](/files/backend/app/__init__.py.md) | Python module | Package init. |
| [`backend/app/database.py`](/files/backend/app/database.py.md) | Database connection | This file configures SQLAlchemy engines and sessions for the application database and provides a session dependency. |
| [`backend/app/main.py`](/files/backend/app/main.py.md) | Application entry point | This file configures and starts the FastAPI application, registers its API routers, manages database schema setup, and serves health checks and the frontend. |
| [`backend/app/secretsmanager.py`](/files/backend/app/secretsmanager.py.md) | Python module | Python module: `_sanitize_db_url`, `get_secret`, `get_bedrock_model_id`, `get_aws_region` and 1 more. |
| [`backend/app/security.py`](/files/backend/app/security.py.md) | Python module | Python module: `get_current_user`, `require_roles`, `require_admin`, `require_user` and 1 more. |

## `backend/app/api/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/api/__init__.py`](/files/backend/app/api/__init__.py.md) | Python module | Package init. |
| [`backend/app/api/admin_components.py`](/files/backend/app/api/admin_components.py.md) | API routes | This file defines the administrator-only API route for registering versioned presentation component manifests. |
| [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) | API routes | This file defines API routes for account signup, login, refresh-token handling, logout, and password-reset requests. |
| [`backend/app/api/jobs.py`](/files/backend/app/api/jobs.py.md) | API routes | This file defines authenticated API routes for creating and managing presentation jobs, their sources, storylines, slides, generated artifacts, and quality… |

## `backend/app/models/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/models/__init__.py`](/files/backend/app/models/__init__.py.md) | Database models | Marks the models directory as a Python package. |
| [`backend/app/models/artifact.py`](/files/backend/app/models/artifact.py.md) | Database models | Defines SQLAlchemy models for generated presentation artifacts and their quality-review results. |
| [`backend/app/models/audit.py`](/files/backend/app/models/audit.py.md) | Database models | Defines the SQLAlchemy model for recording user actions and presentation-job audit events. |
| [`backend/app/models/component.py`](/files/backend/app/models/component.py.md) | Database models | Defines the SQLAlchemy model for versioned, reusable component manifests. |
| [`backend/app/models/presentation.py`](/files/backend/app/models/presentation.py.md) | Database models | Defines the SQLAlchemy model for an authenticated user's presentation-generation job and its workflow state. |
| [`backend/app/models/source.py`](/files/backend/app/models/source.py.md) | Database models | This file defines database models for uploaded source assets, analyzed theme profiles, source provenance references, and presentation facts. |
| [`backend/app/models/storyline.py`](/files/backend/app/models/storyline.py.md) | Database models | This file defines database models for presentation storylines, editable slide plans, and editable slide elements. |
| [`backend/app/models/user.py`](/files/backend/app/models/user.py.md) | Database models | Defines SQLAlchemy models for user accounts, refresh-token sessions, and password-reset tokens. |

## `backend/app/schemas/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/schemas/__init__.py`](/files/backend/app/schemas/__init__.py.md) | Request/response schemas | Marks the backend schemas directory as a Python package. |
| [`backend/app/schemas/auth.py`](/files/backend/app/schemas/auth.py.md) | Request/response schemas | Defines Pydantic request and response schemas for user signup, login, access-token refresh, and password reset. |
| [`backend/app/schemas/job.py`](/files/backend/app/schemas/job.py.md) | Request/response schemas | Defines Pydantic request and response schemas for presentation jobs, uploaded assets, reviews, storylines, slides, generation, QA, approvals, artifacts, and… |

## `backend/app/services/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/services/__init__.py`](/files/backend/app/services/__init__.py.md) | Business logic (service) | Marks the backend services directory as a Python package. |
| [`backend/app/services/auth.py`](/files/backend/app/services/auth.py.md) | Business logic (service) | Implements password hashing, access and refresh token handling, user authentication, and password-reset operations. |
| [`backend/app/services/file_processing.py`](/files/backend/app/services/file_processing.py.md) | Business logic (service) | Detects and validates uploaded source and template files and manages their stored asset records and extracted content. |
| [`backend/app/services/integrations.py`](/files/backend/app/services/integrations.py.md) | Business logic (service) | Connects the application to AWS Bedrock for text generation and to configured SES or SMTP services for email delivery. |
| [`backend/app/services/job_orchestrator.py`](/files/backend/app/services/job_orchestrator.py.md) | Business logic (service) | Provides database operations for presentation jobs and their storylines, slides, elements, artifacts, quality checks, facts, themes, and audit events. |
| [`backend/app/services/presentation_generation.py`](/files/backend/app/services/presentation_generation.py.md) | Business logic (service) | Generates and regenerates presentation storylines and presentation content, and coordinates job status and generated records. |

## `backend/tests/`

| File | Role | Description |
|------|------|-------------|
| [`backend/tests/__init__.py`](/files/backend/tests/__init__.py.md) | Tests | Package init. |
| [`backend/tests/conftest.py`](/files/backend/tests/conftest.py.md) | Tests | Backend test setup, written by the pipeline (AGENTIC_SDLC_TEST_HARNESS). |
| [`backend/tests/test_access_control.py`](/files/backend/tests/test_access_control.py.md) | Tests | Tests: `test_engine`, `db_session`, `client`, `test_user` and 6 more. |
| [`backend/tests/test_auth.py`](/files/backend/tests/test_auth.py.md) | Tests | Tests: `test_engine`, `db_session`, `client`, `test_user` and 6 more. |
| [`backend/tests/test_generation.py`](/files/backend/tests/test_generation.py.md) | Tests | Tests: `test_engine`, `db_session`, `client`, `test_user` and 8 more. |
| [`backend/tests/test_jobs.py`](/files/backend/tests/test_jobs.py.md) | Tests | Tests: `test_engine`, `db_session`, `client`, `test_user` and 8 more. |
| [`backend/tests/test_sources.py`](/files/backend/tests/test_sources.py.md) | Tests | Tests: `test_engine`, `db_session`, `client`, `test_user` and 9 more. |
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
| [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) | App shell and routing | This file renders the application header and configures public and protected routes for account and presentation screens. |
| [`frontend/src/App.smoke.test.jsx`](/files/frontend/src/App.smoke.test.jsx.md) | Tests | Tests (App.smoke.test.jsx). |
| [`frontend/src/App.test.jsx`](/files/frontend/src/App.test.jsx.md) | Tests | Tests (App.test.jsx). |
| [`frontend/src/agentic-base.css`](/files/frontend/src/agentic-base.css.md) | Stylesheet | Styles. |
| [`frontend/src/main.jsx`](/files/frontend/src/main.jsx.md) | Frontend entry point | Frontend entry point (main.jsx). |

## `frontend/src/components/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/components/ArtifactExport.jsx`](/files/frontend/src/components/ArtifactExport.jsx.md) | UI component | This component lists presentation versions for a job and lets users download approved PPTX or PDF exports. |
| [`frontend/src/components/ProtectedRoute.jsx`](/files/frontend/src/components/ProtectedRoute.jsx.md) | UI component | This component gates nested routes on authentication and, optionally, the user's required role. |
| [`frontend/src/components/QAFindings.jsx`](/files/frontend/src/components/QAFindings.jsx.md) | UI component | This component displays quality findings and their evidence, suggested actions, and optional statuses. |
| [`frontend/src/components/SlideEditor.jsx`](/files/frontend/src/components/SlideEditor.jsx.md) | UI component | Renders an editable presentation storyline slide list and lets users change slide content, ordering, and lock state before saving it. |
| [`frontend/src/components/SourceReview.jsx`](/files/frontend/src/components/SourceReview.jsx.md) | UI component | Renders a source-file upload and extracted-fact review panel for a presentation job. |
| [`frontend/src/components/TemplatePreview.jsx`](/files/frontend/src/components/TemplatePreview.jsx.md) | UI component | This component displays a detected presentation template profile, including its dimensions, fonts, colours, and confirmation status. |

## `frontend/src/context/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/context/AuthContext.jsx`](/files/frontend/src/context/AuthContext.jsx.md) | State management | State management: `AuthProvider`, `handleUnauthorized`, `useAuth`. |
| [`frontend/src/context/AuthContext.test.jsx`](/files/frontend/src/context/AuthContext.test.jsx.md) | State management | State management: `dispatchEventInAct`, `AuthStatus`. |

## `frontend/src/pages/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/pages/JobCreatePage.jsx`](/files/frontend/src/pages/JobCreatePage.jsx.md) | Page (screen) | This file renders the new-presentation form, validates its brief, creates a job, and uploads selected source and template files. |
| [`frontend/src/pages/JobCreatePage.test.jsx`](/files/frontend/src/pages/JobCreatePage.test.jsx.md) | Page (screen) | Tests the presentation creation screen’s required-field validation and successful and pending submission states. |
| [`frontend/src/pages/JobProgressPage.jsx`](/files/frontend/src/pages/JobProgressPage.jsx.md) | Page (screen) | Page (screen): `questionText`, `readableDate`, `JobProgressPage`, `handleChange` and 3 more. |
| [`frontend/src/pages/JobReviewPage.jsx`](/files/frontend/src/pages/JobReviewPage.jsx.md) | Page (screen) | Page (screen): `readable`, `JobReviewPage`, `loadJob`, `handleTemplateFileChange` and 1 more. |
| [`frontend/src/pages/LoginPage.jsx`](/files/frontend/src/pages/LoginPage.jsx.md) | Page (screen) | Page (screen): `LoginPage`, `handleChange`, `handleSubmit`. |
| [`frontend/src/pages/PasswordResetPage.jsx`](/files/frontend/src/pages/PasswordResetPage.jsx.md) | Page (screen) | Page (screen): `PasswordResetPage`, `handleChange`, `handleSubmit`. |
| [`frontend/src/pages/SignupPage.jsx`](/files/frontend/src/pages/SignupPage.jsx.md) | Page (screen) | Page (screen): `SignupPage`, `handleChange`, `handleSubmit`, `handleGoToLogin`. |
| [`frontend/src/pages/StorylineEditorPage.jsx`](/files/frontend/src/pages/StorylineEditorPage.jsx.md) | Page (screen) | Page (screen): `readable`, `StorylineEditorPage`, `handleGenerate`, `handleSaved`. |
| [`frontend/src/pages/StorylineEditorPage.test.jsx`](/files/frontend/src/pages/StorylineEditorPage.test.jsx.md) | App shell and routing | This file tests loading, validation, saving, and recoverable load errors in the storyline editor screen. |

## `frontend/src/services/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/services/api.js`](/files/frontend/src/services/api.js.md) | API client | This file provides the frontend API client for authentication, presentation jobs, storyline editing, generation, review, and artifact operations. |
| [`frontend/src/services/http.js`](/files/frontend/src/services/http.js.md) | API client | This file provides a shared fetch-based HTTP client that applies the `/api` base path, serializes JSON requests, and reports readable errors. |

## `frontend/src/styles/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/styles/app.css`](/files/frontend/src/styles/app.css.md) | Stylesheet | Styles for .app-root, .app-header, .app-header-inner, .brand, .brand-mark, .app-navigation, .nav-link, .nav-user. |

## `frontend/src/test/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/test/setup.js`](/files/frontend/src/test/setup.js.md) | Script | Script (setup.js). |
