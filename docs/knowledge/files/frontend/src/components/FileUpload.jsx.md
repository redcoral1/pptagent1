---
type: Source File
title: frontend/src/components/FileUpload.jsx
description: Provides file-selection and upload controls for a project’s PowerPoint template or PowerPoint and Word source files.
resource: frontend/src/components/FileUpload.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 70
symbols: 3
source_sha256: 93c685cc394e572438143885aa8660ac61cc0a20463bcd426d466685b27600f1
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Provides file-selection and upload controls for a project’s PowerPoint template or PowerPoint and Word source files.

# Functions and classes

### `FileUpload` — React component · line 4

```
export default function FileUpload({ projectId, role, onUploaded })
```

FileUpload({ projectId, role, onUploaded }) renders a template or source-file upload form, validates file extensions, uploads selected files, and reports returned assets through onUploaded.

### `handleFilesChange` — function · line 11

```
function handleFilesChange(event)
```

handleFilesChange(event) checks selected files against the allowed extensions for the current role and stores supported files or an error.

### `handleUpload` — function · line 32

```
async function handleUpload(event)
```

handleUpload(event) prevents form submission, uploads the selected template or source files for the project, passes returned asset details to onUploaded, and updates upload status.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
