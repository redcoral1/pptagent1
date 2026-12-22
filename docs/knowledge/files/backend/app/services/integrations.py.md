---
type: Source File
title: backend/app/services/integrations.py
description: Connects the application to AWS Bedrock for text generation and to configured SES or SMTP services for email delivery.
resource: backend/app/services/integrations.py
tags:
- python
- business-logic-service
role: Business logic (service)
language: python
lines: 224
symbols: 8
source_sha256: 4602e55a2e42ef491660042553ac14081378cf95dfb217c179f2cbadfdd38127
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

Connects the application to AWS Bedrock for text generation and to configured SES or SMTP services for email delivery.

# Functions and classes

### `get_bedrock_client` — function · line 13

```
def get_bedrock_client()
```

Reads the configured AWS region and returns a Bedrock Runtime client for it.

### `call_bedrock_converse` — function · line 19

```
def call_bedrock_converse(prompt: str, max_tokens: int=1024, temperature: float=0.7, model_id: str | None=None) -> dict[str, Any]
```

Uses a prompt, token limit, temperature, and optional model ID to call Bedrock Converse and return response text with the model ID, raising RuntimeError if the API call fails.

### `generate_text` — function · line 66

```
def generate_text(prompt: str, max_tokens: int=1024, temperature: float=0.7) -> str
```

Uses a prompt, token limit, and temperature to request Bedrock text generation and returns the response text.

### `check_bedrock_availability` — function · line 83

```
def check_bedrock_availability() -> bool
```

Checks for a configured Bedrock model and reachable foundation-model listing, returning True if the check succeeds and False otherwise.

### `get_mail_service_config` — function · line 99

```
def get_mail_service_config() -> dict[str, Any] | None
```

Reads mail-provider settings and returns their configuration, or None when no provider is configured.

### `send_email` — function · line 119

```
def send_email(to_address: str, subject: str, body: str, html_body: str | None=None) -> bool
```

Uses recipient, subject, plain-text body, and optional HTML body to send through the configured SES or SMTP provider, returning success status or raising RuntimeError if mail is unconfigured.

### `_send_via_ses` — function · line 145

```
def _send_via_ses(config: dict[str, Any], to_address: str, subject: str, body: str, html_body: str | None) -> bool
```

Uses mail configuration and message fields to send an email through AWS SES and returns whether sending succeeded.

### `_send_via_smtp` — function · line 181

```
def _send_via_smtp(config: dict[str, Any], to_address: str, subject: str, body: str, html_body: str | None) -> bool
```

Uses mail configuration and message fields to send an email through SMTP and returns whether sending succeeded.

# Dependencies

Project files this file uses:

- [backend/secretsmanager.py](/files/backend/secretsmanager.py.md)

Libraries: `logging`, `time`, `typing`, `boto3`, `botocore.exceptions`

# Related

- [Architecture overview](/architecture.md)
