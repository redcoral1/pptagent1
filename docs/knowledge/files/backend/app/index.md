# backend/app/

* [api/](/files/backend/app/api/index.md) - 9 file(s)
* [__init__.py](/files/backend/app/__init__.py.md) - Package init.
* [agentic_db_schema.py](/files/backend/app/agentic_db_schema.py.md) - Python module (agentic_db_schema.py).
* [config.py](/files/backend/app/config.py.md) - Configuration: `Settings`.
* [database.py](/files/backend/app/database.py.md) - Configures the SQLAlchemy database engine, session factory, ORM base, and database-session dependency.
* [main.py](/files/backend/app/main.py.md) - This file configures the FastAPI application, prepares database tables and schema updates, exposes health checks, and serves the frontend static application.
* [models.py](/files/backend/app/models.py.md) - Defines SQLAlchemy database models for projects, uploaded files, template analysis, content, slide planning, generation, quality findings, outputs, and audit…
* [schemas.py](/files/backend/app/schemas.py.md) - This file defines request and response schemas for workflow runs and API errors, including lenient conversion of database values in response fields.
* [secretsmanager.py](/files/backend/app/secretsmanager.py.md) - Python module: `_sanitize_db_url`, `get_secret`, `get_bedrock_model_id`, `get_aws_region` and 1 more.
* [storage.py](/files/backend/app/storage.py.md) - Python module: `get_storage_path`, `compute_sha256`, `compute_sha256_stream`, `save_file` and 6 more.
