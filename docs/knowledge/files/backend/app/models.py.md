---
type: Source File
title: backend/app/models.py
description: Defines SQLAlchemy database models for projects, uploaded files, template analysis, content, slide planning, generation, quality findings, outputs, and audit records.
resource: backend/app/models.py
tags:
- python
- database-models
role: Database models
language: python
lines: 415
symbols: 20
source_sha256: ee224ca8b78d88b65575bcaf8539c3aaad9c9996c52a2f52f162d0e81127b558
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Defines SQLAlchemy database models for projects, uploaded files, template analysis, content, slide planning, generation, quality findings, outputs, and audit records.

# Functions and classes

### `Project` — class · line 39

```
class Project(Base)
```

Maps a project record containing its name, description, workflow state, status, errors, and timestamps, with relationships to its settings, files, content, conflicts, plans, generation runs, and outputs.

### `ProjectSettings` — class · line 61

```
class ProjectSettings(Base)
```

Maps a project's generation settings, including purpose, audience, slide-count bounds, tone, language, presentation type, topic requirements, exclusions, and appendix preference.

### `FileAsset` — class · line 83

```
class FileAsset(Base)
```

Maps an uploaded template or source file, including its project, original name, media type, hash, size, storage path, processing status, warning, and page count.

### `TemplateProfile` — class · line 106

```
class TemplateProfile(Base)
```

Maps the analyzed template profile for a project, including its source file, slide dimensions, theme and master data, brand elements, constraints, and analysis status.

### `SlideMappingLayout` — class · line 128

```
class SlideMappingLayout(Base)
```

Maps a layout identified in a template profile, including its layout index and name, placeholders, reference slide, and confidence.

### `Pattern` — class · line 144

```
class Pattern(Base)
```

Maps a presentation pattern associated with a template profile, including its name, communication purpose, reference slide, layout association, and confidence.

### `ContentUnit` — class · line 162

```
class ContentUnit(Base)
```

Maps extracted project content, including its source file, text or structured value, location, date, extraction confidence and evidence status, and duplicate or omission information.

### `ExtractedAsset` — class · line 186

```
class ExtractedAsset(Base)
```

Maps an asset extracted from source material for use or reference in the presentation workflow.

### `Topic` — class · line 202

```
class Topic(Base)
```

Maps a topic that can be associated with project content units.

### `ContentUnitTopic` — class · line 214

```
class ContentUnitTopic(Base)
```

Maps the association between a content unit and a topic.

### `Conflict` — class · line 227

```
class Conflict(Base)
```

Maps a conflict recorded between project content or evidence.

### `SlidePlan` — class · line 245

```
class SlidePlan(Base)
```

Maps a project's plan for organizing presentation slides.

### `SlidePlanItem` — class · line 261

```
class SlidePlanItem(Base)
```

Maps an individual item within a slide plan.

### `SlideLayoutMapping` — class · line 282

```
class SlideLayoutMapping(Base)
```

Maps a planned slide to a template layout.

### `GenerationRun` — class · line 300

```
class GenerationRun(Base)
```

Maps a presentation-generation run for a project.

### `GeneratedSlide` — class · line 323

```
class GeneratedSlide(Base)
```

Maps a slide produced by a generation run.

### `SourceCitation` — class · line 341

```
class SourceCitation(Base)
```

Maps a citation connecting generated presentation content to its source.

### `QAFinding` — class · line 355

```
class QAFinding(Base)
```

Maps a quality-assurance finding for generated presentation content.

### `OutputArtifact` — class · line 372

```
class OutputArtifact(Base)
```

Maps a generated project output artifact, including its type, version, readiness, and storage location.

### `AuditEvent` — class · line 391

```
class AuditEvent(Base)
```

Maps an audit record for an event in the application workflow.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `uuid`, `datetime`, `typing`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
