---
type: Source File
title: frontend/src/components/SlideEditor.jsx
description: Renders an editable presentation storyline slide list and lets users change slide content, ordering, and lock state before saving it.
resource: frontend/src/components/SlideEditor.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 459
symbols: 13
source_sha256: 8a203f93fea579ef2cafc8fc164a1488f34be4e81ee68bc0b8cae074c9c89ad9
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Renders an editable presentation storyline slide list and lets users change slide content, ordering, and lock state before saving it.

# Functions and classes

### `getSlides` — function · line 4

```
function getSlides(storyline)
```

Takes a storyline and returns its content slides when they form an array, or an empty array otherwise.

### `createSlideId` — function · line 9

```
function createSlideId()
```

Creates and returns a UUID for a new slide, using crypto.randomUUID when available and a generated UUID-shaped value otherwise.

### `supportingFields` — function · line 20

```
function supportingFields(slide)
```

Takes a slide and returns supporting text, evidence, and proposed-visual fields derived from its supporting_content entries.

### `createSupportingContent` — function · line 39

```
function createSupportingContent(slide, field, value)
```

Takes a slide, a supporting-content field name, and a value, then returns updated supporting_content entries while preserving the first existing object’s additional details.

### `SlideCard` — React component · line 68

```
function SlideCard({ slide, index, count, busy, onFieldChange, onMove, onRemove, onLock })
```

Renders one slide’s purpose, primary message, takeaway, and supporting details, and calls its supplied callbacks when the user edits, moves, removes, or locks the slide.

### `handleChange` — function · line 85

```
const handleChange = (e) =>
```

Handles a slide form input event by updating local form state and calling onFieldChange with the slide ID, field name, and value.

### `SlideEditor` — React component · line 235

```
export default function SlideEditor({ jobId, storyline, onSaved })
```

Renders the storyline slide editor and manages slide editing, ordering, locking, and saving through the storyline API.

### `handleFieldChange` — function · line 282

```
const handleFieldChange = (slideId, field, value) =>
```

Updates a slide field in the editor’s storyline state when given the slide ID, field name, and new value.

### `handleAddSlide` — function · line 293

```
const handleAddSlide = () =>
```

Adds a new slide to the storyline using a generated slide ID.

### `handleRemoveSlide` — function · line 308

```
const handleRemoveSlide = (slideId) =>
```

Removes the selected slide from the storyline using its slide ID.

### `handleMoveSlide` — function · line 313

```
const handleMoveSlide = (index, direction) =>
```

Changes a slide’s position in the storyline using its slide ID and requested direction or position.

### `handleLockSlide` — function · line 324

```
const handleLockSlide = async (slide) =>
```

Updates a slide’s locked state through the slide-lock API using the slide ID and requested lock state.

### `handleSave` — function · line 342

```
const handleSave = async (event) =>
```

Saves the edited storyline through the update-storyline API.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
