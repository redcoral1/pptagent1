---
type: Source File
title: frontend/src/pages/ProjectWorkspace.jsx
description: This page displays a project’s status and workflow tabs, rendering the component for the selected project stage.
resource: frontend/src/pages/ProjectWorkspace.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 74
symbols: 2
source_sha256: 9df901ff31d305ec39b906575c0bbbc35adc91eb040f6f618a9fda4c0676db29
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

This page displays a project’s status and workflow tabs, rendering the component for the selected project stage.

# Functions and classes

### `ProjectWorkspace` — React component · line 16

```
export default function ProjectWorkspace()
```

Loads the project identified by the route parameter and renders its status, file list, deletion control, and selected workflow component.

### `handleDelete` — function · line 38

```
async function handleDelete()
```

Asks for confirmation, sends a delete request for the current project, and displays the result or error before navigating to the project list on success.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)
- [frontend/src/components/FileUpload.jsx](/files/frontend/src/components/FileUpload.jsx.md)
- [frontend/src/components/TemplateReview.jsx](/files/frontend/src/components/TemplateReview.jsx.md)
- [frontend/src/components/ContentInventory.jsx](/files/frontend/src/components/ContentInventory.jsx.md)
- [frontend/src/components/ConflictReview.jsx](/files/frontend/src/components/ConflictReview.jsx.md)
- [frontend/src/components/OutlineEditor.jsx](/files/frontend/src/components/OutlineEditor.jsx.md)
- [frontend/src/components/LayoutMapping.jsx](/files/frontend/src/components/LayoutMapping.jsx.md)
- [frontend/src/components/GenerationStatus.jsx](/files/frontend/src/components/GenerationStatus.jsx.md)
- [frontend/src/components/SlidePreview.jsx](/files/frontend/src/components/SlidePreview.jsx.md)
- [frontend/src/components/OutputVersions.jsx](/files/frontend/src/components/OutputVersions.jsx.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
