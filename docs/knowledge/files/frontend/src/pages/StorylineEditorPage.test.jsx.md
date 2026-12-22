---
type: Source File
title: frontend/src/pages/StorylineEditorPage.test.jsx
description: This file tests loading, validation, saving, and recoverable load errors in the storyline editor screen.
resource: frontend/src/pages/StorylineEditorPage.test.jsx
tags:
- javascript
- app-shell-and-routing
role: App shell and routing
language: javascript
lines: 135
symbols: 1
source_sha256: a47edef081976576a47362bf6ba05dc2160c09ad2abff9f3bd83ec4be20fd6c5
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

This file tests loading, validation, saving, and recoverable load errors in the storyline editor screen.

- Screens (routes): `/jobs/:jobId/storyline`

# Functions and classes

### `renderStorylinePage` — function · line 50

```
function renderStorylinePage()
```

This helper renders `StorylineEditorPage` in a memory router at `/jobs/job-123/storyline`.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)
- [frontend/src/pages/StorylineEditorPage.jsx](/files/frontend/src/pages/StorylineEditorPage.jsx.md)

Libraries: `vitest`, `@testing-library/react`, `@testing-library/user-event`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
