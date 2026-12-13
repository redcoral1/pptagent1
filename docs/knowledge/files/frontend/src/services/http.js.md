---
type: Source File
title: frontend/src/services/http.js
description: This file provides the shared HTTP client that adds the `/api` base, serializes requests, parses responses, and reports errors.
resource: frontend/src/services/http.js
tags:
- javascript
- api-client
role: API client
language: javascript
lines: 101
symbols: 5
source_sha256: e2375ca5cd03edbeabc9b26e35687495370858f2c3e96af2c6b500c60865c160
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

This file provides the shared HTTP client that adds the `/api` base, serializes requests, parses responses, and reports errors.

# Functions and classes

### `toQuery` — function · line 9

```
function toQuery(params)
```

Converts a parameter object into a query string, omitting empty values and appending each array item under its key.

### `withBase` — function · line 21

```
function withBase(path)
```

Adds `/api` to a relative path unless it is already API-prefixed or an absolute HTTP(S) URL, and returns the resulting path.

### `messageFrom` — function · line 29

```
function messageFrom(data, status)
```

Extracts a readable error message from response data and an HTTP status, including formatting validation-error locations, and returns the message string.

### `readBody` — function · line 46

```
async function readBody(response)
```

Reads a response as JSON when possible, returns non-JSON text as text, and returns null for an empty or unparseable body.

### `request` — function · line 67

```
export async function request(path, options = {})
```

Fetches the path with the API base, query parameters, optional JSON or FormData body, headers, and signal; it throws an error with status and response data on failure and otherwise returns the parsed response body.

# Related

- [Architecture overview](/architecture.md)
