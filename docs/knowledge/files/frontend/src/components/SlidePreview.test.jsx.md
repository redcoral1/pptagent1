---
type: Source File
title: frontend/src/components/SlidePreview.test.jsx
description: Tests slide-preview rendering, empty and error states, and submission of a selected slide’s regeneration request.
resource: frontend/src/components/SlidePreview.test.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 104
symbols: 1
source_sha256: d5e71517204ceb3d7c27f3490200dc4f73fe3353b3f12b79b409e3dc25d95e9e
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Tests slide-preview rendering, empty and error states, and submission of a selected slide’s regeneration request.

# Functions and classes

### `renderPreview` — function · line 22

```
const renderPreview = () =>
```

Renders SlidePreview with projectId project-1 and runId run-1 inside a MemoryRouter.

# Dependencies

Project files this file uses:

- [frontend/src/components/SlidePreview.jsx](/files/frontend/src/components/SlidePreview.jsx.md)
- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `vitest`, `@testing-library/react`, `@testing-library/user-event`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
