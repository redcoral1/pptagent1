---
type: Source File
title: frontend/src/pages/JobProgressPage.jsx
description: 'Page (screen): `questionText`, `readableDate`, `JobProgressPage`, `handleChange` and 3 more.'
resource: frontend/src/pages/JobProgressPage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 297
symbols: 7
source_sha256: d775d42b9f2569b80fe61a9ed9bb3d156a88bcdba1bbaaa6d121a4d722f63e8a
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Page (screen): `questionText`, `readableDate`, `JobProgressPage`, `handleChange` and 3 more.

# Functions and classes

### `questionText` — function · line 7

```
function questionText(question)
```

Handles question text. Takes `question`.

### `readableDate` — function · line 16

```
function readableDate(value)
```

Handles readable date. Takes `value`.

### `JobProgressPage` — React component · line 22

```
export default function JobProgressPage()
```

React component that renders the job progress page view.

### `handleChange` — function · line 59

```
const handleChange = (e) =>
```

Handles change. Takes `e`.

### `handleClarificationSubmit` — function · line 69

```
const handleClarificationSubmit = async (event) =>
```

Handles clarification submit. Takes `event`.

### `handleRetry` — function · line 99

```
const handleRetry = async () =>
```

Handles retry.

### `handleGenerateStoryline` — function · line 115

```
const handleGenerateStoryline = async () =>
```

Handles generate storyline.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)
- [frontend/src/components/ArtifactExport.jsx](/files/frontend/src/components/ArtifactExport.jsx.md)
- [frontend/src/components/QAFindings.jsx](/files/frontend/src/components/QAFindings.jsx.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
