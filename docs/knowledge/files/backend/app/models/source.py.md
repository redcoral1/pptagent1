---
type: Source File
title: backend/app/models/source.py
description: This file defines database models for uploaded source assets, analyzed theme profiles, source provenance references, and presentation facts.
resource: backend/app/models/source.py
tags:
- python
- database-models
role: Database models
language: python
lines: 126
symbols: 4
source_sha256: 49a8daa529ac65ae6014c5a7265d91e3f0f3daf9b7011d581c18741ca1a66327
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-22T06:40:54Z'
status: stable
---

# Purpose

This file defines database models for uploaded source assets, analyzed theme profiles, source provenance references, and presentation facts.

# Functions and classes

### `SourceAsset` — class · line 29

```
class SourceAsset(Base)
```

Models an uploaded source file or template, including its owning job, uploader, file data and hash, validation results, and extracted content.

### `ThemeProfile` — class · line 59

```
class ThemeProfile(Base)
```

Models a versioned presentation design profile associated with a job and optionally with the source asset used to analyze it.

### `SourceReference` — class · line 81

```
class SourceReference(Base)
```

Models a provenance link to a location in a source asset, including its location type and value, optional excerpt, and metadata.

### `Fact` — class · line 102

```
class Fact(Base)
```

Models a job-related claim and value with its kind, confidence, warning, conflict group, source-reference IDs, and review status.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `uuid`, `datetime`, `sqlalchemy.dialects.postgresql`

# Related

- [Architecture overview](/architecture.md)
