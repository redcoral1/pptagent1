---
type: Source File
title: frontend/src/components/QAFindings.jsx
description: This component displays quality findings and their evidence, suggested actions, and optional statuses.
resource: frontend/src/components/QAFindings.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 26
symbols: 1
source_sha256: 1047d95d27abb7be9484d21008f6ecd125b9f1312a8224f69c28561526e4130f
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

This component displays quality findings and their evidence, suggested actions, and optional statuses.

# Functions and classes

### `QAFindings` — React component · line 3

```
export default function QAFindings({ findings = [] })
```

QAFindings takes a findings array and renders either an empty-state message or a list of each finding's severity, evidence, suggested fix, and optional status.

# Dependencies

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
