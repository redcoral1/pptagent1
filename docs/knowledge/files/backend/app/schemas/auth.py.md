---
type: Source File
title: backend/app/schemas/auth.py
description: Defines Pydantic request and response schemas for user signup, login, access-token refresh, and password reset.
resource: backend/app/schemas/auth.py
tags:
- python
- request-response-schemas
role: Request/response schemas
language: python
lines: 144
symbols: 13
source_sha256: c580bc2ed6b81744c59fbd8a79e29654493c35a72354ce74b7f7923bd1fc1c59
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Defines Pydantic request and response schemas for user signup, login, access-token refresh, and password reset.

# Functions and classes

### `_agentic_lenient_value` — function · line 13

```
def _agentic_lenient_value(cls, name, value)
```

Converts selected database values to a form compatible with a response model field, taking the model class, field name, and value and returning the adjusted or original value.

### `UserCreate` — class · line 60

```
class UserCreate(BaseModel)
```

Validates an email address and password supplied in a signup request.

### `UserResponse` — class · line 68

```
class UserResponse(BaseModel)
```

Defines the user response fields returned without a password, including the user ID, email, role, and creation time.

#### `UserResponse._agentic_lenient` — method · line 80

```
def _agentic_lenient(cls, value, info)
```

Adapts each incoming user response field value through _agentic_lenient_value before Pydantic validates it.

### `LoginRequest` — class · line 84

```
class LoginRequest(BaseModel)
```

Validates the email address and password supplied in a login request.

### `LoginResponse` — class · line 92

```
class LoginResponse(BaseModel)
```

Defines a successful login response containing an optional access token, token type, and user response.

#### `LoginResponse._agentic_lenient` — method · line 102

```
def _agentic_lenient(cls, value, info)
```

Adapts each incoming login response field value through _agentic_lenient_value before Pydantic validates it.

### `AccessTokenResponse` — class · line 106

```
class AccessTokenResponse(BaseModel)
```

Defines the access-token response returned when refreshing a token.

#### `AccessTokenResponse._agentic_lenient` — method · line 115

```
def _agentic_lenient(cls, value, info)
```

Adapts each incoming access-token response field value through _agentic_lenient_value before Pydantic validates it.

### `PasswordResetRequest` — class · line 119

```
class PasswordResetRequest(BaseModel)
```

Validates the email address submitted to request a password reset.

### `PasswordResetConfirm` — class · line 126

```
class PasswordResetConfirm(BaseModel)
```

Validates a password-reset token and the new password submitted to confirm a reset.

### `MessageResponse` — class · line 134

```
class MessageResponse(BaseModel)
```

Defines a generic response containing an optional message.

#### `MessageResponse._agentic_lenient` — method · line 142

```
def _agentic_lenient(cls, value, info)
```

Adapts each incoming message response field value through _agentic_lenient_value before Pydantic validates it.

# Dependencies

Libraries: `pydantic`, `datetime`, `typing`, `uuid`

# Related

- [Architecture overview](/architecture.md)
