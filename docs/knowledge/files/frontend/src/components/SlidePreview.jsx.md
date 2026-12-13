---
type: Source File
title: frontend/src/components/SlidePreview.jsx
description: Displays a project’s generation runs and slide previews, and lets users request regeneration of a selected slide.
resource: frontend/src/components/SlidePreview.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 53
symbols: 3
source_sha256: 794641cff8d2e2905eb9b3282c4ca0fa3dd6b16c9058fd2338a3f69de56e1ab8
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Displays a project’s generation runs and slide previews, and lets users request regeneration of a selected slide.

# Functions and classes

### `SlidePreview` — React component · line 4

```
export default function SlidePreview({ projectId })
```

Renders run selection, slide records, regeneration controls, and loading, empty, error, and success states for the supplied projectId.

### `loadRuns` — function · line 15

```
async function loadRuns()
```

Fetches generation runs for the current projectId, stores the returned items, selects the first run when available, and updates loading or error state.

### `regenerate` — function · line 36

```
async function regenerate(slideId)
```

Requests regeneration for the supplied slideId using the change instruction and dependent-slide option, displays the result or an error, and reloads the project’s runs.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
