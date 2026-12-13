---
type: Source File
title: frontend/src/components/ContentInventory.jsx
description: Displays searchable extracted content units for a project, including their text, topics, source location, and evidence status.
resource: frontend/src/components/ContentInventory.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 29
symbols: 3
source_sha256: 125994a3aad57769443b8811fcdc40e729afe11a8bc38d472d7c83a64c626c56
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Displays searchable extracted content units for a project, including their text, topics, source location, and evidence status.

# Functions and classes

### `ContentInventory` — React component · line 4

```
export default function ContentInventory({ projectId })
```

ContentInventory({ projectId }) renders a search form and a table of matching extracted content units for the project.

### `search` — function · line 10

```
async function search(searchText = query)
```

search(searchText = query) fetches up to 50 content items for the project using the supplied search text and updates the result, loading, and error state.

### `submitSearch` — function · line 19

```
function submitSearch(event)
```

submitSearch(event) prevents the form’s default submission and searches using the current query.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
