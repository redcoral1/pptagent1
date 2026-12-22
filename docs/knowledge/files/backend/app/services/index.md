# backend/app/services/

* [__init__.py](/files/backend/app/services/__init__.py.md) - Marks the backend services directory as a Python package.
* [auth.py](/files/backend/app/services/auth.py.md) - Implements password hashing, access and refresh token handling, user authentication, and password-reset operations.
* [file_processing.py](/files/backend/app/services/file_processing.py.md) - Detects and validates uploaded source and template files and manages their stored asset records and extracted content.
* [integrations.py](/files/backend/app/services/integrations.py.md) - Connects the application to AWS Bedrock for text generation and to configured SES or SMTP services for email delivery.
* [job_orchestrator.py](/files/backend/app/services/job_orchestrator.py.md) - Provides database operations for presentation jobs and their storylines, slides, elements, artifacts, quality checks, facts, themes, and audit events.
* [presentation_generation.py](/files/backend/app/services/presentation_generation.py.md) - Generates and regenerates presentation storylines and presentation content, and coordinates job status and generated records.
