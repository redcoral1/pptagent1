---
type: Source File
title: backend/tests/test_access_control.py
description: 'Tests: `test_engine`, `db_session`, `client`, `test_user` and 6 more.'
resource: backend/tests/test_access_control.py
tags:
- python
- tests
role: Tests
language: python
lines: 298
symbols: 20
source_sha256: 58ac631a80595f363c4628e1029f7eb2a89a5fcf802531d9916f84c4bd639cd6
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Tests: `test_engine`, `db_session`, `client`, `test_user` and 6 more.

# Functions and classes

### `test_engine` — function · line 35

```
def test_engine()
```

Create test database engine.

### `db_session` — function · line 44

```
def db_session(test_engine)
```

Create a database session for each test.

### `client` — function · line 56

```
def client()
```

Create a test client.

### `test_user` — function · line 62

```
def test_user(db_session: Session) -> User
```

Create a test user with 'user' role.

### `admin_user` — function · line 74

```
def admin_user(db_session: Session) -> User
```

Create a test user with 'admin' role.

### `user_token` — function · line 86

```
def user_token(test_user: User) -> str
```

Create an access token for the test user.

### `admin_token` — function · line 92

```
def admin_token(admin_user: User) -> str
```

Create an access token for the admin user.

### `TestProtectedEndpoints` — class · line 97

```
class TestProtectedEndpoints
```

Tests for protected endpoint access control.

#### `TestProtectedEndpoints.test_unauthenticated_request_returns_401` — method · line 100

```
def test_unauthenticated_request_returns_401(self, client: TestClient)
```

AC-3: Protected request without token returns 401.

#### `TestProtectedEndpoints.test_invalid_token_returns_401` — method · line 107

```
def test_invalid_token_returns_401(self, client: TestClient)
```

AC-3: Request with invalid token returns 401.

#### `TestProtectedEndpoints.test_valid_token_can_access_protected_route` — method · line 115

```
def test_valid_token_can_access_protected_route(self, client: TestClient, user_token: str)
```

Valid token allows access to protected routes.

#### `TestProtectedEndpoints.test_user_cannot_access_admin_endpoints` — method · line 139

```
def test_user_cannot_access_admin_endpoints(self, client: TestClient, user_token: str)
```

AC-3: Valid token with insufficient role returns 403.

#### `TestProtectedEndpoints.test_admin_can_access_admin_endpoints` — method · line 163

```
def test_admin_can_access_admin_endpoints(self, client: TestClient, admin_token: str)
```

Admin role can access admin endpoints.

### `TestOwnershipChecks` — class · line 189

```
class TestOwnershipChecks
```

Tests for resource ownership verification.

#### `TestOwnershipChecks.test_user_cannot_access_other_users_job` — method · line 192

```
def test_user_cannot_access_other_users_job(self, client: TestClient, db_session: Session, test_user: User, admin_user: User)
```

Users cannot access jobs they don't own.

#### `TestOwnershipChecks.test_user_can_access_own_job` — method · line 227

```
def test_user_can_access_own_job(self, client: TestClient, user_token: str)
```

Users can access their own jobs.

### `TestRoleBasedAccess` — class · line 261

```
class TestRoleBasedAccess
```

Tests for role-based access control.

#### `TestRoleBasedAccess.test_user_role_in_token` — method · line 264

```
def test_user_role_in_token(self, test_user: User)
```

Token contains correct user role.

#### `TestRoleBasedAccess.test_admin_role_in_token` — method · line 274

```
def test_admin_role_in_token(self, admin_user: User)
```

Token contains correct admin role.

#### `TestRoleBasedAccess.test_expired_token_rejected` — method · line 284

```
def test_expired_token_rejected(self, client: TestClient, test_user: User)
```

Expired tokens are rejected.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/services/auth.py](/files/backend/app/services/auth.py.md)

Libraries: `uuid`, `datetime`, `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
