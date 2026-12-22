---
type: Source File
title: frontend/src/services/api.js
description: This file provides the frontend API client for authentication, presentation jobs, storyline editing, generation, review, and artifact operations.
resource: frontend/src/services/api.js
tags:
- javascript
- api-client
role: API client
language: javascript
lines: 209
symbols: 35
source_sha256: f9bbd2d81133d29c66af79726027790c80382de8eb88f0a3c548c2b87bca529d
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

This file provides the frontend API client for authentication, presentation jobs, storyline editing, generation, review, and artifact operations.

# Functions and classes

### `ApiError` — class · line 4

```
class ApiError extends Error
```

This error class represents a failed API request and carries its HTTP status and response details.

#### `ApiError.constructor` — method · line 5

```
constructor(message, status, details = null)
```

This constructor accepts an error message, HTTP status, and optional details and stores them on the error instance.

### `setAccessToken` — function · line 13

```
export function setAccessToken(token)
```

This function stores a nonempty string as the access token or clears the token for any other input.

### `getAccessToken` — function · line 17

```
export function getAccessToken()
```

This function returns the currently stored access token.

### `notifyUnauthorized` — function · line 21

```
function notifyUnauthorized()
```

This function dispatches the `pptagent:unauthorized` browser event when `window` is available.

### `parseResponse` — function · line 27

```
async function parseResponse(response)
```

This function parses a fetch response as JSON when its content type is JSON, as text otherwise, and returns `null` for status 204 or unparseable JSON.

### `errorMessage` — function · line 40

```
function errorMessage(body, status)
```

This function extracts a message, detail, or error string from a response body and otherwise returns a status-based fallback message.

### `refreshForRetry` — function · line 49

```
async function refreshForRetry()
```

This function posts to `/auth/refresh`, stores and returns a renewed access token, or clears the token, notifies unauthorized listeners, and throws an `ApiError` on failure.

### `request` — function · line 64

```
async function request(path, options = {}, settings = {})
```

This function sends a fetch request with configured credentials, headers, and optional bearer-token refresh retry, then returns the parsed response or throws an `ApiError`.

### `jsonBody` — function · line 123

```
function jsonBody(value)
```

This function JSON-serializes a value for use as an API request body.

### `signup` — function · line 127

```
export const signup = (data) =>
```

This function posts signup data to `/auth/signup` without requiring an access token and returns the parsed response.

### `login` — function · line 128

```
export const login = (data) =>
```

This function posts login data to `/auth/login` without requiring an access token and returns the parsed response.

### `refreshAccessToken` — function · line 129

```
export const refreshAccessToken = () =>
```

This function refreshes the access token through the refresh endpoint and returns the renewed token.

### `logout` — function · line 130

```
export const logout = () =>
```

This function posts to `/auth/logout` without requiring an access token and returns the parsed response.

### `requestPasswordReset` — function · line 131

```
export const requestPasswordReset = (data) =>
```

This function posts password-reset request data to `/auth/password-reset/request` and returns the parsed response.

### `confirmPasswordReset` — function · line 132

```
export const confirmPasswordReset = (data) =>
```

This function posts password-reset confirmation data to `/auth/password-reset/confirm` and returns the parsed response.

### `createJob` — function · line 134

```
export const createJob = (brief) =>
```

This function posts a presentation brief to `/api/jobs` and returns the created job response.

### `getJob` — function · line 135

```
export const getJob = (jobId) =>
```

This function fetches a job by its encoded ID from `/api/jobs/{jobId}` and returns the job response.

### `uploadSource` — function · line 136

```
export const uploadSource = (jobId, file, assetKind) =>
```

This function uploads a file and asset kind as form data to the specified job's sources endpoint and returns the parsed response.

### `reviewSource` — function · line 142

```
export const reviewSource = (jobId, assetId, factDecisions) =>
```

This function posts fact decisions for a source asset to the specified job's source-review endpoint and returns the parsed response.

### `analyzeTemplate` — function · line 143

```
export const analyzeTemplate = (jobId, assetId) =>
```

This function posts a template asset ID to the specified job's template-analysis endpoint and returns the parsed response.

### `submitClarifications` — function · line 144

```
export const submitClarifications = (jobId, answers, proceed) =>
```

This function posts clarification answers and a proceed flag to the specified job's clarifications endpoint and returns the parsed response.

### `generateStoryline` — function · line 145

```
export const generateStoryline = (jobId) =>
```

This function posts to the specified job's storyline-generation endpoint and returns the parsed response.

### `getStoryline` — function · line 146

```
export const getStoryline = (jobId) =>
```

This function fetches the storyline for the specified job and returns the parsed response.

### `updateStoryline` — function · line 147

```
export const updateStoryline = (jobId, storyline) =>
```

This function sends the supplied storyline to the specified job's storyline endpoint for updating and returns the parsed response.

### `setSlideLock` — function · line 148

```
export const setSlideLock = (jobId, slideId, isLocked) =>
```

This function requests a lock-state change for a slide in a specified job and returns the parsed response.

### `updateSlideElement` — function · line 149

```
export const updateSlideElement = (jobId, slideId, elementId, content, isLocked) =>
```

This function requests an update to an element on a slide in a specified job and returns the parsed response.

### `generatePresentation` — function · line 154

```
export const generatePresentation = (jobId) =>
```

This function requests presentation generation for a specified job and returns the parsed response.

### `regeneratePresentation` — function · line 155

```
export const regeneratePresentation = (jobId, scope, targetIds, instruction) =>
```

This function requests regeneration of a specified job's presentation and returns the parsed response.

### `retryJobStage` — function · line 156

```
export const retryJobStage = (jobId, stage) =>
```

This function requests a retry of a stage for a specified job and returns the parsed response.

### `getQualityFindings` — function · line 157

```
export const getQualityFindings = (jobId) =>
```

This function fetches quality findings for a specified job and returns the parsed response.

### `approveArtifact` — function · line 158

```
export const approveArtifact = (jobId, artifactId) =>
```

This function requests approval of an artifact and returns the parsed response.

### `getArtifactVersions` — function · line 159

```
export const getArtifactVersions = (jobId) =>
```

This function fetches the versions of an artifact and returns the parsed response.

### `exportArtifact` — function · line 161

```
export async function exportArtifact(jobId, format)
```

This function requests export of an artifact and returns the parsed response.

### `registerComponentManifest` — function · line 180

```
export const registerComponentManifest = (data) =>
```

This function submits a component manifest for registration and returns the parsed response.

# Related

- [Architecture overview](/architecture.md)
