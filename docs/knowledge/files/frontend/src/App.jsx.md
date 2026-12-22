---
type: Source File
title: frontend/src/App.jsx
description: This file renders the application header and configures public and protected routes for account and presentation screens.
resource: frontend/src/App.jsx
tags:
- javascript
- app-shell-and-routing
role: App shell and routing
language: javascript
lines: 79
symbols: 3
source_sha256: 8e55590f6d67c80ddc0ff863045a740cd6a93aa2cdb820b5f159d17afd6b3826
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

This file renders the application header and configures public and protected routes for account and presentation screens.

- Screens (routes): `/login`, `/signup`, `/password-reset`, `/jobs/new`, `/jobs/:jobId`, `/jobs/:jobId/review`, `/jobs/:jobId/storyline`, `/`, `*`

# Functions and classes

### `AppHeader` — React component · line 12

```
function AppHeader()
```

This component renders the PPTAgent1 brand, account navigation, and—when signed in—the user email and sign-out control.

### `handleSignOut` — function · line 16

```
const handleSignOut = async () =>
```

This handler calls the authentication context's `signOut` function and navigates to `/login` even if signing out fails.

### `App` — React component · line 55

```
export default function App()
```

This component renders the application shell and routes users to login, signup, password reset, protected job screens, or the default jobs page.

# Dependencies

Project files this file uses:

- [frontend/src/components/ProtectedRoute.jsx](/files/frontend/src/components/ProtectedRoute.jsx.md)
- [frontend/src/context/AuthContext.jsx](/files/frontend/src/context/AuthContext.jsx.md)
- [frontend/src/pages/JobCreatePage.jsx](/files/frontend/src/pages/JobCreatePage.jsx.md)
- [frontend/src/pages/JobProgressPage.jsx](/files/frontend/src/pages/JobProgressPage.jsx.md)
- [frontend/src/pages/JobReviewPage.jsx](/files/frontend/src/pages/JobReviewPage.jsx.md)
- [frontend/src/pages/LoginPage.jsx](/files/frontend/src/pages/LoginPage.jsx.md)
- [frontend/src/pages/PasswordResetPage.jsx](/files/frontend/src/pages/PasswordResetPage.jsx.md)
- [frontend/src/pages/SignupPage.jsx](/files/frontend/src/pages/SignupPage.jsx.md)
- [frontend/src/pages/StorylineEditorPage.jsx](/files/frontend/src/pages/StorylineEditorPage.jsx.md)

Libraries: `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
