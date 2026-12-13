---
type: Source File
title: frontend/src/pages/ProjectSetup.jsx
description: This page collects a project brief and presentation settings, validates them, and creates a project.
resource: frontend/src/pages/ProjectSetup.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 93
symbols: 3
source_sha256: 01b8e5d4f86a75693339acdfeb001cbc40561be7403fe4c8b3e886d0aca1e86e
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

This page collects a project brief and presentation settings, validates them, and creates a project.

# Functions and classes

### `ProjectSetup` — React component · line 11

```
export default function ProjectSetup()
```

Renders the new-project form and its validation or request status, then navigates to the created project workspace when creation succeeds.

### `handleChange` — function · line 18

```
const handleChange = (e) =>
```

Updates the form field named by the changed input using its value, or its checked state for a checkbox.

### `handleSubmit` — function · line 26

```
async function handleSubmit(event)
```

Validates the project name, required brief fields, and slide-count range, then submits the project name, description, and presentation settings to `createProject` and navigates to the returned project ID on success.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
