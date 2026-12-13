---
type: Source File
title: backend/app/storage.py
description: 'Python module: `get_storage_path`, `compute_sha256`, `compute_sha256_stream`, `save_file` and 6 more.'
resource: backend/app/storage.py
tags:
- python
- python-module
role: Python module
language: python
lines: 157
symbols: 10
source_sha256: ce3077e5adf763a15df012a2a27080027ab7b09c4a8cef3812a535842f2a74de
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-13T14:13:34Z'
status: stable
---

# Purpose

Python module: `get_storage_path`, `compute_sha256`, `compute_sha256_stream`, `save_file` and 6 more.

# Functions and classes

### `get_storage_path` — function · line 13

```
def get_storage_path() -> Path
```

Get the base storage path, creating it if necessary.

### `compute_sha256` — function · line 20

```
def compute_sha256(file_content: bytes) -> str
```

Compute SHA256 hash of file content.

### `compute_sha256_stream` — function · line 25

```
def compute_sha256_stream(file_stream: BinaryIO) -> str
```

Compute SHA256 hash from a file stream.

### `save_file` — function · line 34

```
def save_file(project_id: str, file_id: str, file_content: bytes, extension: str) -> str
```

Save a file to the storage location.

### `get_file_path` — function · line 62

```
def get_file_path(storage_path: str) -> Path
```

Get the full filesystem path for a stored file.

### `file_exists` — function · line 76

```
def file_exists(storage_path: str) -> bool
```

Check if a file exists at the given storage path.

### `read_file` — function · line 82

```
def read_file(storage_path: str) -> bytes
```

Read file content from storage.

### `delete_file` — function · line 103

```
def delete_file(storage_path: str) -> bool
```

Delete a file from storage.

### `delete_project_files` — function · line 121

```
def delete_project_files(project_id: str) -> int
```

Delete all files for a project.

### `get_file_size` — function · line 143

```
def get_file_size(storage_path: str) -> int
```

Get the size of a file in bytes.

# Dependencies

Project files this file uses:

- [backend/app/config.py](/files/backend/app/config.py.md)

Libraries: `hashlib`, `logging`, `os`, `shutil`, `pathlib`, `typing`

# Related

- [Architecture overview](/architecture.md)
