---
type: Source File
title: frontend/src/components/OutlineEditor.jsx
description: Provides a project slide-outline editor for creating, arranging, validating, saving, and approving a presentation plan.
resource: frontend/src/components/OutlineEditor.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 65
symbols: 8
source_sha256: 0f6252b81ea8e2c4d77ad6a39f9a19ac11917f20fda0382c37ab4a21cd78fc68
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Provides a project slide-outline editor for creating, arranging, validating, saving, and approving a presentation plan.

# Functions and classes

### `newItem` — function · line 4

```
function newItem(sequence)
```

newItem(sequence) returns a new slide item with the supplied sequence, a generated ID, and default outline fields.

### `OutlineEditor` — React component · line 8

```
export default function OutlineEditor({ projectId })
```

OutlineEditor({ projectId }) renders a slide-outline editor that creates and saves a plan for the project, with controls for editing and ordering its slides.

### `startDraft` — function · line 15

```
async function startDraft()
```

startDraft() creates a draft plan for the current project, clears the slide items, and updates the loading, error, and notice state.

### `handleItemChange` — function · line 22

```
function handleItemChange(event)
```

handleItemChange(event) updates the matching slide item using the input name and value, or checkbox state, from the event.

### `addItem` — function · line 28

```
function addItem()
```

addItem() appends a new slide item with a sequence number following the current items.

### `removeItem` — function · line 29

```
function removeItem(itemId)
```

removeItem(itemId) removes the slide with the given ID and renumbers the remaining slides.

### `moveItem` — function · line 30

```
function moveItem(index, direction)
```

moveItem(index, direction) moves the slide at the given index by the specified direction when the destination is in range, then renumbers the slides.

### `persist` — function · line 40

```
async function persist(approved)
```

persist(approved) validates the plan and slide titles and takeaways, saves the slide items for the project with the supplied approval flag, and updates the plan, items, and status message.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
