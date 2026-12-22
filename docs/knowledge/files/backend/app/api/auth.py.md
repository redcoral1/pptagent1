---
type: Source File
title: backend/app/api/auth.py
description: This file defines API routes for account signup, login, refresh-token handling, logout, and password-reset requests.
resource: backend/app/api/auth.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 222
symbols: 6
source_sha256: 54d057dfb579c08608d4fe067a6f479c6a3cfb882452ca84d6aba79779418f23
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

This file defines API routes for account signup, login, refresh-token handling, logout, and password-reset requests.

# Functions and classes

### `signup` — API endpoint · line 51

```
def signup(data: UserCreate, db: Session=Depends(get_db)) -> User
```

Accepts validated user signup data and a database session, rejects an existing email, and returns the newly created user.

### `login` — API endpoint · line 76

```
def login(data: LoginRequest, response: Response, db: Session=Depends(get_db)) -> dict
```

Accepts login credentials and a response, authenticates the user, sets an HTTP-only refresh-token cookie, and returns an access token and user data.

### `refresh_token` — API endpoint · line 120

```
def refresh_token(response: Response, db: Session=Depends(get_db)) -> dict
```

Accepts a response and database session but currently returns an HTTP 401 error because refresh-token extraction is not implemented.

### `logout` — API endpoint · line 143

```
def logout(response: Response, db: Session=Depends(get_db)) -> None
```

Accepts a response and database session, clears the `refresh_token` cookie, and returns no content.

### `request_password_reset` — API endpoint · line 158

```
def request_password_reset(data: PasswordResetRequest, db: Session=Depends(get_db)) -> dict
```

Accepts a password-reset email request and database session, attempts to send a reset link when configured, and returns a non-enumerating message response.

### `confirm_password_reset` — API endpoint · line 197

```
def confirm_password_reset(data: PasswordResetConfirm, db: Session=Depends(get_db)) -> dict
```

Accepts a password-reset confirmation and database session, confirms the reset through the authentication service, and returns the password-reset result.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/schemas/auth.py](/files/backend/app/schemas/auth.py.md)
- [backend/app/services/__init__.py](/files/backend/app/services/__init__.py.md)
- [backend/app/services/integrations.py](/files/backend/app/services/integrations.py.md)

Libraries: `logging`, `datetime`, `fastapi`, `fastapi.security`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
