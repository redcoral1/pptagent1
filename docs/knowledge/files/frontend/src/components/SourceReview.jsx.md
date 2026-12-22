---
type: Source File
title: frontend/src/components/SourceReview.jsx
description: Renders a source-file upload and extracted-fact review panel for a presentation job.
resource: frontend/src/components/SourceReview.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 263
symbols: 8
source_sha256: b5312ae0671b7c6048e3ed922d2e080ead71d90abbd8b9496ecf0a5970f658ed
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Renders a source-file upload and extracted-fact review panel for a presentation job.

# Functions and classes

### `displayValue` — function · line 10

```
function displayValue(value, fallback = "Not provided")
```

Takes a value and optional fallback and returns a displayable primitive as text or the fallback for missing or unsupported values.

### `getFacts` — function · line 18

```
function getFacts(asset)
```

Takes an asset and returns its extracted facts when they form an array, or an empty array otherwise.

### `factIdentifier` — function · line 23

```
function factIdentifier(fact)
```

Takes a fact and returns its string fact_id or an empty string.

### `FactCard` — React component · line 27

```
function FactCard({ fact, index, decision, onDecisionChange })
```

Renders an extracted fact’s claim, value, period, provenance, conflict status, and review-decision selector when the fact has an identifier.

### `SourceReview` — React component · line 84

```
export default function SourceReview({ jobId })
```

Renders the upload and fact-review interface for the supplied job ID and manages upload, decision, and review state.

### `handleUpload` — function · line 95

```
const handleUpload = async (event) =>
```

Handles the upload form submission by validating the job ID and selected file, calling uploadSource, and updating the asset, status message, and error state.

### `handleDecisionChange` — function · line 123

```
const handleDecisionChange = (factId, decision) =>
```

Stores the selected review decision for a fact ID and clears the current status message.

### `handleReview` — function · line 128

```
const handleReview = async (event) =>
```

Handles review submission by validating the job and asset, collecting valid fact decisions, calling reviewSource, and updating the status message or error.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
