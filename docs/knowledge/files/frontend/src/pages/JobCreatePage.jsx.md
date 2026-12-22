---
type: Source File
title: frontend/src/pages/JobCreatePage.jsx
description: This file renders the new-presentation form, validates its brief, creates a job, and uploads selected source and template files.
resource: frontend/src/pages/JobCreatePage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 337
symbols: 7
source_sha256: 5579f4e7b3a12cc7d3d47342b94ccbc51f7b3ad2df8efa3acbe5d7fc15f0a3bc
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

This file renders the new-presentation form, validates its brief, creates a job, and uploads selected source and template files.

# Functions and classes

### `validateBrief` — function · line 20

```
function validateBrief(formData)
```

This function accepts the form data and returns field-level errors for missing or out-of-range brief values, slide sizing, and output format.

### `JobCreatePage` — React component · line 72

```
export default function JobCreatePage()
```

This component renders the presentation-creation form and manages its brief fields, selected files, validation errors, submission state, and created job.

### `handleChange` — function · line 83

```
const handleChange = (e) =>
```

This handler updates a form field from an input event, clears that field's validation error, and resets submission and created-job feedback.

### `handleSourceFilesChange` — function · line 97

```
const handleSourceFilesChange = (event) =>
```

This handler stores the selected source files from a file-input event and clears prior submission and created-job feedback.

### `handleTemplateChange` — function · line 103

```
const handleTemplateChange = (event) =>
```

This handler stores the selected template file, or `null` if none is selected, and clears prior submission and created-job feedback.

### `handleSubmit` — function · line 109

```
const handleSubmit = async (event) =>
```

This handler validates the brief, creates a job, uploads selected source and template files, and records submission or upload errors.

### `handleOpenJob` — function · line 165

```
const handleOpenJob = () =>
```

This handler opens the created presentation job in the application's job screen.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
