---
type: Source File
title: backend/app/api/content.py
description: Provides a project content search endpoint that returns extracted content units with pagination.
resource: backend/app/api/content.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 112
symbols: 1
source_sha256: 8731fc9ded735f7d5d763149378d027f89b898faf43405516b44d6e7fd980faf
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Provides a project content search endpoint that returns extracted content units with pagination.

# Functions and classes

### `search_content` — API endpoint · line 29

```
def search_content(project_id: str, db: Session=Depends(get_db), query: str | None=Query(None), source_file_id: str | None=Query(None), topic: str | None=Query(None), content_type: str | None=Query(None), location: str | None=Query(None), date_from: str | None=Query(None), date_to: str | None=Query(None), extraction_status: str | None=Query(None), limit: int=Query(50, ge=1, le=200), offset: int=Query(0, ge=0)) -> dict[str, Any]
```

Accepts a project ID, optional query and content filters, and pagination values; it checks that the project exists, filters its content units by source file, extraction status, content type, dates, or text, and returns matching item data with the total count, limit, and offset; the topic and location parameters are accepted but not applied to the query.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `typing`, `fastapi`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
