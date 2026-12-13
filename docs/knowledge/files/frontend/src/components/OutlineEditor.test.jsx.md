---
type: Source File
title: frontend/src/components/OutlineEditor.test.jsx
description: Contains quarantined, skipped tests for outline validation and saving an approved, reordered slide plan.
resource: frontend/src/components/OutlineEditor.test.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 103
symbols: 2
source_sha256: 1dcbb63a3ce820a04c13df9e580e3dbd173847b3adacc5476d2ae33b451ca36e
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Contains quarantined, skipped tests for outline validation and saving an approved, reordered slide plan.

# Functions and classes

### `makePlan` — function · line 15

```
const makePlan = (items) =>
```

Builds a plan fixture with the supplied items and fixed plan, project, version, and draft-status fields.

### `makeItem` — function · line 23

```
const makeItem = (id, title, takeaway) =>
```

Builds an outline-item fixture from an ID, title, and audience takeaway, with fixed sequence and default supporting, visual, and approval fields.

# Dependencies

Project files this file uses:

- [frontend/src/components/OutlineEditor.jsx](/files/frontend/src/components/OutlineEditor.jsx.md)
- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `vitest`, `@testing-library/react`, `@testing-library/user-event`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
