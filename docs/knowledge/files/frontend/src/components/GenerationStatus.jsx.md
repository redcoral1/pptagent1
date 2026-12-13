---
type: Source File
title: frontend/src/components/GenerationStatus.jsx
description: Lets users start project extraction, classification, and presentation generation, and displays retained workflow runs.
resource: frontend/src/components/GenerationStatus.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 40
symbols: 3
source_sha256: 2ef314cc9ae4e95aa1f8114ab6a0f20db3ab73ca224cf78c1903f7864672935f
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Lets users start project extraction, classification, and presentation generation, and displays retained workflow runs.

# Functions and classes

### `GenerationStatus` — React component · line 4

```
export default function GenerationStatus({ projectId })
```

GenerationStatus({ projectId }) renders workflow action buttons and a table of the project’s runs with their stage, status, attempts, and creation time.

### `refreshRuns` — function · line 11

```
async function refreshRuns()
```

refreshRuns() fetches the project’s workflow runs, stores returned items, and updates loading or error state.

### `runAction` — function · line 21

```
async function runAction(action)
```

runAction(action) starts the requested extraction, classification, or generation stage for the project, displays the result status, and refreshes the run list.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
