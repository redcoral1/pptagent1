---
type: Source File
title: frontend/src/components/OutputVersions.jsx
description: Lists a project’s output artifacts and allows ready artifacts to be downloaded.
resource: frontend/src/components/OutputVersions.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 32
symbols: 2
source_sha256: b7b480e1a1e6e7c554662d120f4bbd6fc914a8069c676f1cc73b6640cfbc937b
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Lists a project’s output artifacts and allows ready artifacts to be downloaded.

# Functions and classes

### `OutputVersions` — React component · line 4

```
export default function OutputVersions({ projectId, outputs })
```

Renders the supplied outputs as a table with artifact details and download controls, disabling downloads for artifacts that are not ready.

### `download` — function · line 9

```
async function download(output)
```

Downloads the supplied output for the current projectId as a browser file, then displays success or error feedback.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
