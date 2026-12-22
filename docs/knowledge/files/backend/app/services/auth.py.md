---
type: Source File
title: backend/app/services/auth.py
description: Implements password hashing, access and refresh token handling, user authentication, and password-reset operations.
resource: backend/app/services/auth.py
tags:
- python
- business-logic-service
role: Business logic (service)
language: python
lines: 275
symbols: 20
source_sha256: 361cf4ef96137ed8f5b0e479dd3df4f16df934afab203378b42e83801fbc1ccb
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Implements password hashing, access and refresh token handling, user authentication, and password-reset operations.

# Functions and classes

### `get_jwt_secret` — function · line 43

```
def get_jwt_secret() -> str
```

Reads JWT_SECRET from the secrets manager and returns it, raising RuntimeError if it is not configured.

### `hash_password` — function · line 51

```
def hash_password(password: str) -> str
```

Uses the supplied plaintext password to create and return a bcrypt password hash.

### `verify_password` — function · line 56

```
def verify_password(plain_password: str, hashed_password: str) -> bool
```

Compares a supplied plaintext password with a stored hash and returns whether they match.

### `create_access_token` — function · line 61

```
def create_access_token(user_id: UUID, role: str, expires_delta: timedelta | None=None) -> str
```

Uses a user ID, role, and optional expiry duration to create and return a signed HS256 access token.

### `decode_access_token` — function · line 81

```
def decode_access_token(token: str) -> dict | None
```

Decodes a supplied JWT and returns its payload if it is a valid access token, or None if decoding fails or its type is not access.

### `generate_refresh_token` — function · line 93

```
def generate_refresh_token() -> str
```

Generates and returns a cryptographically secure random refresh-token string.

### `hash_token` — function · line 98

```
def hash_token(token: str) -> str
```

Hashes a supplied token string with SHA-256 and returns its hexadecimal digest.

### `create_refresh_token_record` — function · line 103

```
def create_refresh_token_record(db: Session, user_id: UUID) -> tuple[str, RefreshToken]
```

Uses a database session and user ID to store a refresh-token record and returns the raw token together with the database record.

### `validate_refresh_token` — function · line 121

```
def validate_refresh_token(db: Session, raw_token: str) -> RefreshToken | None
```

Uses a database session and raw token to return its matching, unrevoked, unexpired record, or None.

### `rotate_refresh_token` — function · line 134

```
def rotate_refresh_token(db: Session, old_token: RefreshToken) -> tuple[str, RefreshToken]
```

Revokes the supplied refresh-token record, creates a replacement for the same user, and returns the new raw token and record.

### `revoke_refresh_token` — function · line 146

```
def revoke_refresh_token(db: Session, raw_token: str) -> bool
```

Uses a database session and raw token to revoke its active matching record and returns whether a record was revoked.

### `revoke_all_user_tokens` — function · line 164

```
def revoke_all_user_tokens(db: Session, user_id: UUID) -> int
```

Uses a database session and user ID to revoke all of that user’s active refresh tokens and returns the number updated.

### `create_user` — function · line 174

```
def create_user(db: Session, email: str, password: str, role: str='user') -> User
```

Uses a database session, email, password, and optional role to store a user with normalized email and hashed password, then returns the refreshed user.

### `get_user_by_email` — function · line 190

```
def get_user_by_email(db: Session, email: str) -> User | None
```

Uses a database session and email to look up and return the matching user, or None if no user is found.

### `get_user_by_id` — function · line 196

```
def get_user_by_id(db: Session, user_id: UUID) -> User | None
```

Looks up and returns a user by ID using the supplied database session, or None if no user is found.

### `authenticate_user` — function · line 201

```
def authenticate_user(db: Session, email: str, password: str) -> User | None
```

Uses a database session and login credentials to authenticate a user and returns the authentication result.

### `generate_password_reset_token` — function · line 213

```
def generate_password_reset_token(db: Session, user_id: UUID) -> str
```

Generates and returns a password-reset token for the supplied user or reset context.

### `validate_password_reset_token` — function · line 230

```
def validate_password_reset_token(db: Session, raw_token: str) -> PasswordResetToken | None
```

Uses a database session and reset token to check its validity and return the matching reset record or result.

### `consume_password_reset_token` — function · line 243

```
def consume_password_reset_token(db: Session, token_record: PasswordResetToken, new_password: str) -> User
```

Uses a database session and reset token to consume the reset token and apply the supplied password-reset data.

### `request_password_reset` — function · line 264

```
def request_password_reset(db: Session, email: str) -> str | None
```

Uses a database session and email address to process a password-reset request.

# Dependencies

Project files this file uses:

- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/secretsmanager.py](/files/backend/secretsmanager.py.md)

Libraries: `hashlib`, `logging`, `secrets`, `datetime`, `typing`, `uuid`, `jose`, `passlib.context`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
