---
type: Source File
title: frontend/src/pages/JobCreatePage.test.jsx
description: Tests the presentation creation screen’s required-field validation and successful and pending submission states.
resource: frontend/src/pages/JobCreatePage.test.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 96
symbols: 2
source_sha256: 80c83917edf0158621d75278b068386f3d294381fa7c889120385abd24646a6f
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Tests the presentation creation screen’s required-field validation and successful and pending submission states.

# Functions and classes

### `renderCreatePage` — function · line 13

```
function renderCreatePage()
```

Renders the JobCreatePage inside a MemoryRouter and returns the Testing Library render result.

### `completeBrief` — function · line 21

```
async function completeBrief(user)
```

Uses the supplied user-event instance to fill the objective, audience, topic, intended use, slide count, and tone fields with test values.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)
- [frontend/src/pages/JobCreatePage.jsx](/files/frontend/src/pages/JobCreatePage.jsx.md)

Libraries: `vitest`, `@testing-library/react`, `@testing-library/user-event`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
