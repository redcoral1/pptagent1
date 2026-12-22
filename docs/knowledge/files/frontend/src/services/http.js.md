---
type: Source File
title: frontend/src/services/http.js
description: This file provides a shared fetch-based HTTP client that applies the `/api` base path, serializes JSON requests, and reports readable errors.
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
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

This file provides a shared fetch-based HTTP client that applies the `/api` base path, serializes JSON requests, and reports readable errors.

# Functions and classes

### `toQuery` — function · line 9

```
function toQuery(params)
```

This function converts nonempty query parameters into a URL query string, repeating keys for array values.

### `withBase` — function · line 21

```
function withBase(path)
```

This function adds `/api` to a relative path unless the path is already API-based or absolute HTTP(S).

### `messageFrom` — function · line 29

```
function messageFrom(data, status)
```

This function extracts a readable error message from response data, including formatted validation details, with a status-based fallback.

### `readBody` — function · line 46

```
async function readBody(response)
```

This function returns `null` for status 204 or an empty body, parses response text as JSON when possible, and otherwise returns text or parsed JSON.

### `request` — function · line 67

```
export async function request(path, options = {})
```

This function sends a fetch request with the API base, query parameters, JSON or form-data body, and supplied options, then returns parsed response data or throws an error containing the status and response data.

# Related

- [Architecture overview](/architecture.md)
