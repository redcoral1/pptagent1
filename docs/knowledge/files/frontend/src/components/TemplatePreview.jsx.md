---
type: Source File
title: frontend/src/components/TemplatePreview.jsx
description: This component displays a detected presentation template profile, including its dimensions, fonts, colours, and confirmation status.
resource: frontend/src/components/TemplatePreview.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 62
symbols: 3
source_sha256: 22b5277e42167a8fe06bad0eddfc007aaa20c94981d819f39304bddd35ce8183
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

This component displays a detected presentation template profile, including its dimensions, fonts, colours, and confirmation status.

# Functions and classes

### `displayValue` — function · line 1

```
function displayValue(value, fallback = "Not provided")
```

displayValue takes a value and optional fallback and returns the value as a string when it is a nonempty string, number, or boolean, or the fallback otherwise.

### `ProfileDetails` — React component · line 7

```
function ProfileDetails({ title, values })
```

ProfileDetails takes a title and values object and renders a definition list of its scalar entries, or renders nothing when there are no eligible entries.

### `TemplatePreview` — React component · line 29

```
export default function TemplatePreview({ profile, loading = false, error = "" })
```

TemplatePreview takes a profile, loading flag, and error string and renders the corresponding loading, error, empty, or template-profile view.

# Related

- [Architecture overview](/architecture.md)
