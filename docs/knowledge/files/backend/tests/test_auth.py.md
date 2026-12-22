---
type: Source File
title: backend/tests/test_auth.py
description: 'Tests: `test_engine`, `db_session`, `client`, `test_user` and 6 more.'
resource: backend/tests/test_auth.py
tags:
- python
- tests
role: Tests
language: python
lines: 427
symbols: 34
source_sha256: 77a7b718f84ee09283792ea4f7d484f219e1429da0708180cf78626660d20890
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Tests: `test_engine`, `db_session`, `client`, `test_user` and 6 more.

# Functions and classes

### `test_engine` — function · line 48

```
def test_engine()
```

Create test database engine.

### `db_session` — function · line 57

```
def db_session(test_engine)
```

Create a database session for each test.

### `client` — function · line 69

```
def client()
```

Create a test client.

### `test_user` — function · line 75

```
def test_user(db_session: Session) -> User
```

Create a test user.

### `TestPasswordHashing` — class · line 86

```
class TestPasswordHashing
```

Tests for password hashing - AC-1.

#### `TestPasswordHashing.test_password_is_hashed_not_stored_plaintext` — method · line 89

```
def test_password_is_hashed_not_stored_plaintext(self, db_session: Session)
```

AC-1: Signup stores a password hash and never stores plaintext.

#### `TestPasswordHashing.test_verify_password_works` — method · line 104

```
def test_verify_password_works(self, db_session: Session)
```

Password verification works correctly.

#### `TestPasswordHashing.test_user_response_never_contains_password` — method · line 112

```
def test_user_response_never_contains_password(self, client: TestClient)
```

AC-1: User response never returns the submitted password.

### `TestSignup` — class · line 130

```
class TestSignup
```

Tests for user signup.

#### `TestSignup.test_signup_creates_user` — method · line 133

```
def test_signup_creates_user(self, client: TestClient)
```

Signup creates a new user.

#### `TestSignup.test_signup_rejects_duplicate_email` — method · line 149

```
def test_signup_rejects_duplicate_email(self, client: TestClient, test_user: User)
```

Signup rejects duplicate email with 409.

#### `TestSignup.test_signup_validates_email_format` — method · line 161

```
def test_signup_validates_email_format(self, client: TestClient)
```

Signup validates email format.

#### `TestSignup.test_signup_validates_password_length` — method · line 173

```
def test_signup_validates_password_length(self, client: TestClient)
```

Signup validates minimum password length.

### `TestLogin` — class · line 186

```
class TestLogin
```

Tests for user login - AC-2.

#### `TestLogin.test_login_returns_access_token` — method · line 189

```
def test_login_returns_access_token(self, client: TestClient, test_user: User)
```

AC-2: Valid login returns a short-lived access token.

#### `TestLogin.test_login_sets_refresh_token_cookie` — method · line 206

```
def test_login_sets_refresh_token_cookie(self, client: TestClient, test_user: User)
```

AC-2: Login sets refresh token in httpOnly cookie.

#### `TestLogin.test_login_rejects_invalid_credentials` — method · line 220

```
def test_login_rejects_invalid_credentials(self, client: TestClient, test_user: User)
```

AC-2: Invalid credentials are rejected.

#### `TestLogin.test_login_rejects_nonexistent_user` — method · line 232

```
def test_login_rejects_nonexistent_user(self, client: TestClient)
```

Login rejects nonexistent user.

### `TestRefreshToken` — class · line 245

```
class TestRefreshToken
```

Tests for refresh token handling - AC-4, AC-5.

#### `TestRefreshToken.test_refresh_token_hash_stored` — method · line 248

```
def test_refresh_token_hash_stored(self, db_session: Session, test_user: User)
```

AC-4: Database contains only SHA-256 hash of refresh token.

#### `TestRefreshToken.test_refresh_token_rotation` — method · line 265

```
def test_refresh_token_rotation(self, db_session: Session, test_user: User)
```

AC-4: Successful refresh rotates the token.

#### `TestRefreshToken.test_rotated_token_cannot_be_reused` — method · line 285

```
def test_rotated_token_cannot_be_reused(self, db_session: Session, test_user: User)
```

AC-4: Prior token is invalidated after rotation.

#### `TestRefreshToken.test_logout_revokes_token` — method · line 296

```
def test_logout_revokes_token(self, db_session: Session, test_user: User)
```

AC-5: Logout revokes the current refresh token.

#### `TestRefreshToken.test_revoked_token_rejected` — method · line 309

```
def test_revoked_token_rejected(self, db_session: Session, test_user: User)
```

AC-5: Subsequent attempt to use revoked token is rejected.

### `TestPasswordReset` — class · line 321

```
class TestPasswordReset
```

Tests for password reset - AC-6, AC-7.

#### `TestPasswordReset.test_reset_request_same_response_existing_user` — method · line 324

```
def test_reset_request_same_response_existing_user(self, client: TestClient, test_user: User)
```

AC-6: Password reset for existing account returns 202.

#### `TestPasswordReset.test_reset_request_same_response_nonexistent_user` — method · line 335

```
def test_reset_request_same_response_nonexistent_user(self, client: TestClient)
```

AC-6: Password reset for nonexistent account returns same response.

#### `TestPasswordReset.test_reset_token_hash_stored` — method · line 348

```
def test_reset_token_hash_stored(self, db_session: Session, test_user: User)
```

AC-7: Only token hash is stored.

#### `TestPasswordReset.test_reset_token_single_use` — method · line 364

```
def test_reset_token_single_use(self, db_session: Session, test_user: User)
```

AC-7: Reset token cannot be used twice.

#### `TestPasswordReset.test_expired_reset_token_rejected` — method · line 379

```
def test_expired_reset_token_rejected(self, db_session: Session, test_user: User)
```

AC-7: Expired reset token cannot be used.

### `TestJWTToken` — class · line 401

```
class TestJWTToken
```

Tests for JWT access token handling.

#### `TestJWTToken.test_access_token_contains_user_id_and_role` — method · line 404

```
def test_access_token_contains_user_id_and_role(self, test_user: User)
```

Access token contains correct claims.

#### `TestJWTToken.test_access_token_expires` — method · line 414

```
def test_access_token_expires(self, test_user: User)
```

Access token has expiration.

#### `TestJWTToken.test_invalid_token_returns_none` — method · line 423

```
def test_invalid_token_returns_none(self)
```

Invalid token returns None.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/services/auth.py](/files/backend/app/services/auth.py.md)

Libraries: `uuid`, `datetime`, `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
