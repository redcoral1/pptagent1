---
type: Source File
title: frontend/src/components/ConflictReview.jsx
description: Displays a project’s source conflicts and lets the user save a resolution approach for unresolved conflicts.
resource: frontend/src/components/ConflictReview.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 50
symbols: 4
source_sha256: 99f89df4a7312ac5b86e3547c980c5c3347db702420b98d6be467083b47fc67a
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Displays a project’s source conflicts and lets the user save a resolution approach for unresolved conflicts.

# Functions and classes

### `ConflictReview` — React component · line 4

```
export default function ConflictReview({ projectId })
```

ConflictReview({ projectId }) renders the project’s conflicts, their comparison context and evidence counts, and controls for choosing and saving resolutions.

### `load` — function · line 12

```
async function load()
```

load() fetches conflicts for the current project and stores the returned items, or records an error, while updating the loading state.

### `handleResolutionChange` — function · line 23

```
function handleResolutionChange(event)
```

handleResolutionChange(event) stores the selected value or checkbox state under the event target’s name in the resolution choices.

### `saveResolutions` — function · line 28

```
async function saveResolutions(event)
```

saveResolutions(event) prevents form submission, sends a resolution for each unresolved conflict using the selected approach or the default precedence rule, and updates the conflicts and notice from the response.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
