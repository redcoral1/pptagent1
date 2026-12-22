---
type: Source File
title: backend/app/security.py
description: 'Python module: `get_current_user`, `require_roles`, `require_admin`, `require_user` and 1 more.'
resource: backend/app/security.py
tags:
- python
- python-module
role: Python module
language: python
lines: 157
symbols: 5
source_sha256: b1531a2f670c79cd458adfd4d3f96fa9eba16e4caf923b6c720f5f291dc4985b
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Python module: `get_current_user`, `require_roles`, `require_admin`, `require_user` and 1 more.

# Functions and classes

### `get_current_user` — function · line 34

```
def get_current_user(credentials: HTTPAuthorizationCredentials=Depends(security), db: Session=Depends(get_db)) -> dict[str, Any]
```

Dependency that extracts and validates the current user from JWT token.

### `require_roles` — function · line 88

```
def require_roles(roles: list[str])
```

Dependency factory that requires specific roles.

### `require_admin` — function · line 106

```
def require_admin(current_user: dict=Depends(get_current_user)) -> dict
```

Dependency that requires admin role.

### `require_user` — function · line 117

```
def require_user(current_user: dict=Depends(get_current_user)) -> dict
```

Dependency that requires at least user role (any authenticated user).

### `optional_user` — function · line 122

```
def optional_user(credentials: HTTPAuthorizationCredentials | None=Depends(HTTPBearer(auto_error=False)), db: Session=Depends(get_db)) -> dict[str, Any] | None
```

Dependency that optionally extracts user if token is present.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/services/auth.py](/files/backend/app/services/auth.py.md)

Libraries: `logging`, `typing`, `uuid`, `fastapi`, `fastapi.security`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
