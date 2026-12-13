---
type: Source File
title: frontend/src/services/api.js
description: This file provides functions for calling the project, workflow, slide, and output endpoints under `/api`.
resource: frontend/src/services/api.js
tags:
- javascript
- api-client
role: API client
language: javascript
lines: 79
symbols: 25
source_sha256: cb1580b2672aac48a8bc5182dc3af897e6d29a67f565323aab8d7671577f7b36
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

This file provides functions for calling the project, workflow, slide, and output endpoints under `/api`.

# Functions and classes

### `request` — function · line 3

```
async function request(path, options = {})
```

Sends a fetch request to `/api` plus the supplied path, parses JSON or text responses, throws an error for unsuccessful responses, and returns the parsed payload.

### `jsonOptions` — function · line 20

```
function jsonOptions(method, body)
```

Builds JSON request options from an HTTP method and body, returning the method, JSON content-type header, and stringified body.

### `fetchProjects` — function · line 24

```
export const fetchProjects = () =>
```

Fetches the project collection from `GET /api/projects` and returns the response payload.

### `createProject` — function · line 25

```
export const createProject = (payload) =>
```

Creates a project by sending the supplied payload as JSON to `POST /api/projects` and returns the response payload.

### `fetchProject` — function · line 26

```
export const fetchProject = (projectId) =>
```

Fetches the project identified by `projectId` from `GET /api/projects/{projectId}` and returns the response payload.

### `deleteProject` — function · line 27

```
export const deleteProject = (projectId) =>
```

Deletes the project identified by `projectId` using `DELETE /api/projects/{projectId}` and returns the response payload.

### `uploadTemplate` — function · line 29

```
export function uploadTemplate(projectId, file)
```

Uploads `file` as multipart form data to the project’s `POST /template` endpoint and returns the response payload.

### `uploadSources` — function · line 35

```
export function uploadSources(projectId, files)
```

Uploads each file in `files` as multipart form data to the project’s `POST /sources` endpoint and returns the response payload.

### `startTemplateAnalysis` — function · line 41

```
export const startTemplateAnalysis = (projectId) =>
```

Starts template analysis for `projectId` with `POST /template-analysis` and returns the response payload.

### `fetchTemplateProfile` — function · line 42

```
export const fetchTemplateProfile = (projectId) =>
```

Fetches the template analysis profile for `projectId` from `GET /template-analysis` and returns the response payload.

### `startExtraction` — function · line 43

```
export const startExtraction = (projectId) =>
```

Starts source extraction for `projectId` with `POST /extraction` and returns the response payload.

### `fetchContent` — function · line 44

```
export const fetchContent = (projectId, filters = {}) =>
```

Fetches project content from `GET /content`, adding nonempty values from `filters` as query parameters, and returns the response payload.

### `startClassification` — function · line 52

```
export const startClassification = (projectId) =>
```

Starts content classification for `projectId` with `POST /classification` and returns the response payload.

### `fetchConflicts` — function · line 53

```
export const fetchConflicts = (projectId) =>
```

Fetches conflict data for `projectId` from `GET /conflicts` and returns the response payload.

### `saveConflictResolutions` — function · line 54

```
export const saveConflictResolutions = (projectId, resolutions) =>
```

Saves `resolutions` as JSON to the project’s `PUT /conflicts` endpoint and returns the response payload.

### `createPlan` — function · line 55

```
export const createPlan = (projectId) =>
```

Creates a plan for `projectId` with `POST /plan` and returns the response payload.

### `savePlan` — function · line 56

```
export const savePlan = (projectId, items, approved) =>
```

Saves `items` and the `approved` flag as JSON to the project’s `PUT /plan` endpoint and returns the response payload.

### `fetchMappings` — function · line 57

```
export const fetchMappings = (projectId) =>
```

Fetches layout mappings for `projectId` from `GET /mappings` and returns the response payload.

### `saveMappings` — function · line 58

```
export const saveMappings = (projectId, items) =>
```

Saves `items` as JSON to the project’s `PUT /mappings` endpoint and returns the response payload.

### `startGeneration` — function · line 59

```
export const startGeneration = (projectId) =>
```

Starts presentation generation for `projectId` with `POST /generate` and returns the response payload.

### `fetchRuns` — function · line 60

```
export const fetchRuns = (projectId) =>
```

Fetches workflow runs for `projectId` from `GET /runs` and returns the response payload.

### `fetchRun` — function · line 61

```
export const fetchRun = (projectId, runId) =>
```

Fetches the run identified by `runId` under `projectId` and returns the response payload.

### `fetchSlides` — function · line 62

```
export const fetchSlides = (projectId, runId) =>
```

Fetches slides for the specified project run from `GET /runs/{runId}/slides` and returns the response payload.

### `regenerateSlide` — function · line 63

```
export const regenerateSlide = (projectId, slideId, payload) =>
```

Sends `payload` as JSON to regenerate `slideId` in `projectId` and returns the response payload.

### `downloadOutput` — function · line 65

```
export async function downloadOutput(projectId, outputId)
```

Fetches the specified project output’s download endpoint, throws an error if the response is unsuccessful, and returns the successful response as a Blob.

# Related

- [Architecture overview](/architecture.md)
