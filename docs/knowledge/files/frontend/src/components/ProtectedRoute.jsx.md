---
type: Source File
title: frontend/src/components/ProtectedRoute.jsx
description: This component gates nested routes on authentication and, optionally, the user's required role.
resource: frontend/src/components/ProtectedRoute.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 37
symbols: 1
source_sha256: e572daf315901b45b2183a041531a30265269b7e6c0ce734ff22c289e1936518
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

This component gates nested routes on authentication and, optionally, the user's required role.

# Functions and classes

### `ProtectedRoute` — React component · line 4

```
export default function ProtectedRoute({ requiredRole })
```

ProtectedRoute takes an optional requiredRole and renders a session-loading state, redirects unauthenticated users to login, shows an access-denied view for users with the wrong role, or renders the nested route.

# Dependencies

Project files this file uses:

- [frontend/src/context/AuthContext.jsx](/files/frontend/src/context/AuthContext.jsx.md)

Libraries: `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
