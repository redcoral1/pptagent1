---
type: Source File
title: frontend/src/components/LayoutMapping.jsx
description: Shows planned slide-to-template layout mappings and lets the user choose and save an available layout for each slide.
resource: frontend/src/components/LayoutMapping.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 44
symbols: 4
source_sha256: 5a03a9871c2b45deddb583e8571a8ae783ad3339a18b5ed087a9da37102c8f56
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Shows planned slide-to-template layout mappings and lets the user choose and save an available layout for each slide.

# Functions and classes

### `LayoutMapping` — React component · line 4

```
export default function LayoutMapping({ projectId })
```

LayoutMapping({ projectId }) renders the project’s slide layout mappings, available template layouts, and a control for saving choices.

### `load` — function · line 12

```
async function load()
```

load() fetches the project’s mappings and template profile in parallel, stores their mapping items and layouts, and updates loading or error state.

### `handleLayoutChange` — function · line 23

```
function handleLayoutChange(event)
```

handleLayoutChange(event) updates the layout ID of the mapping whose plan item ID matches the event target’s name.

### `save` — function · line 28

```
async function save()
```

save() sends the current plan item, layout, and pattern IDs to the project mappings endpoint, then stores the returned mappings or an error.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
