---
type: Source File
title: frontend/src/pages/ProjectList.jsx
description: This page loads and displays the project list with links to create or open projects.
resource: frontend/src/pages/ProjectList.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 56
symbols: 2
source_sha256: 3d7372ca4e5bfa570b2e751f5744b5effb7dadf9b6d2a8f46a2b164d568454b4
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

This page loads and displays the project list with links to create or open projects.

# Functions and classes

### `displayDate` — function · line 5

```
function displayDate(value)
```

Formats a date value as a localized date and time, returning an em dash when the value is missing or invalid.

### `ProjectList` — React component · line 11

```
export default function ProjectList()
```

Loads projects with `fetchProjects` and renders loading, error, empty, or table states with links to create a project or open a project workspace.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
