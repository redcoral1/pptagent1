---
type: Source File
title: frontend/src/components/TemplateReview.jsx
description: Shows a project’s detected template profile and lets the user start template analysis.
resource: frontend/src/components/TemplateReview.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 36
symbols: 3
source_sha256: ca250be1d98cfa0d82bfbcc3417059fee777c1b311bebd023f38a5352e046e99
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Shows a project’s detected template profile and lets the user start template analysis.

# Functions and classes

### `TemplateReview` — React component · line 4

```
export default function TemplateReview({ projectId })
```

Renders the template profile’s analysis status, dimensions, layouts, and patterns, with controls and feedback for loading or starting analysis for projectId.

### `loadProfile` — function · line 10

```
async function loadProfile()
```

Fetches and stores the template profile for the current projectId, updating loading and error state.

### `analyze` — function · line 19

```
async function analyze()
```

Starts template analysis for the current projectId, displays the returned message or an error, and reloads the profile after success.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
