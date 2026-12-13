---
type: Source File
title: frontend/src/App.jsx
description: Defines the frontend application shell, brand header, navigation, and page routes.
resource: frontend/src/App.jsx
tags:
- javascript
- app-shell-and-routing
role: App shell and routing
language: javascript
lines: 40
symbols: 2
source_sha256: b612f54e17fb8e3e21d665e09addab08713c63d93f0a0e45b30c92f4c2b38ad1
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Defines the frontend application shell, brand header, navigation, and page routes.

- Screens (routes): `/`, `/projects/new`, `/projects/:projectId`, `*`

# Functions and classes

### `Brand` — React component · line 7

```
function Brand()
```

Renders the PPTAgent1 home link with its logo mark and product name.

### `App` — React component · line 19

```
export default function App()
```

Renders the application shell with the brand, navigation links, and routes for the project list, new-project setup, and project workspace, falling back to the project list for unmatched paths.

# Dependencies

Project files this file uses:

- [frontend/src/pages/ProjectList.jsx](/files/frontend/src/pages/ProjectList.jsx.md)
- [frontend/src/pages/ProjectSetup.jsx](/files/frontend/src/pages/ProjectSetup.jsx.md)
- [frontend/src/pages/ProjectWorkspace.jsx](/files/frontend/src/pages/ProjectWorkspace.jsx.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
