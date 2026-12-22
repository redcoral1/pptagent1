---
type: Source File
title: frontend/src/components/ArtifactExport.jsx
description: This component lists presentation versions for a job and lets users download approved PPTX or PDF exports.
resource: frontend/src/components/ArtifactExport.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 136
symbols: 3
source_sha256: 91cb5472d33a9cc41b1f6fb6421089fe59679dae1b86e985edd8d785c5466906
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

This component lists presentation versions for a job and lets users download approved PPTX or PDF exports.

# Functions and classes

### `ArtifactExport` — React component · line 6

```
export default function ArtifactExport({ jobId })
```

ArtifactExport takes a jobId and renders the presentation version list, loading and error states, and download controls for approved formats.

### `loadVersions` — function · line 17

```
async function loadVersions()
```

loadVersions takes no arguments, fetches versions for the enclosing component's jobId, updates its version and loading state, and records any loading error.

### `handleExport` — function · line 51

```
const handleExport = async (format) =>
```

handleExport takes a format, requests that format for the enclosing component's jobId, triggers a browser download, and updates the export status or error message.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
