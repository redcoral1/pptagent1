---
type: Source File
title: backend/app/models/user.py
description: Defines SQLAlchemy models for user accounts, refresh-token sessions, and password-reset tokens.
resource: backend/app/models/user.py
tags:
- python
- database-models
role: Database models
language: python
lines: 79
symbols: 3
source_sha256: 301a3805e323854b62a732cfa85a831e1232738742b8872d362299a4cd6c1175
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Defines SQLAlchemy models for user accounts, refresh-token sessions, and password-reset tokens.

# Functions and classes

### `User` — class · line 27

```
class User(Base)
```

Maps a user account row with a UUID, email, password hash, role, and creation and update timestamps to the `presentai_users` table.

### `RefreshToken` — class · line 49

```
class RefreshToken(Base)
```

Maps a refresh-token session row with its user ID, token hash, expiry, revocation time, and creation time to the `presentai_refresh_tokens` table.

### `PasswordResetToken` — class · line 65

```
class PasswordResetToken(Base)
```

Maps a password-reset token row with its user ID, token hash, expiry, use time, and creation time to the `presentai_password_reset_tokens` table.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `uuid`, `datetime`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`

# Related

- [Architecture overview](/architecture.md)
