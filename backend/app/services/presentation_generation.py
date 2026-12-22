import json
import logging
import uuid
from typing import Any

# AGENTIC_SDLC_WIN_RUNTIME: restore the Windows runtime environment when tests launch Python with a minimal PATH.
import os as _agentic_os
import sys as _agentic_sys

if _agentic_sys.platform.startswith("win"):
    _agentic_root = _agentic_os.environ.get("SystemRoot") or _agentic_os.environ.get("WINDIR") or r"C:\Windows"
    _agentic_os.environ.setdefault("SystemRoot", _agentic_root)
    _agentic_os.environ.setdefault("WINDIR", _agentic_root)
    _agentic_path = _agentic_os.environ.get("PATH", "")
    _agentic_extra = []
    for _agentic_candidate in (_agentic_root, _agentic_os.path.join(_agentic_root, "System32")):
        if _agentic_candidate and _agentic_candidate not in _agentic_path:
            _agentic_extra.append(_agentic_candidate)
    if _agentic_extra:
        _agentic_os.environ["PATH"] = _agentic_path + (";" if _agentic_path else "") + ";".join(_agentic_extra)

from sqlalchemy.orm import Session

from app.models.presentation import PresentationJob
from app.models.storyline import ElementSpec, SlideSpec, Storyline
from app.services import integrations
from app.services.job_orchestrator import (
    create_artifact,
    create_element_spec,
    create_slide_specs,
    create_storyline,
    get_job_artifacts,
    update_job_status,
    update_storyline,
)
from app.models.artifact import PresentationArtifact

logger = logging.getLogger(__name__)


def generate_storyline(
    db: Session,
    job: PresentationJob,
) -> Storyline:
    """Generate a storyline for a presentation job.

    Uses Bedrock to generate the presentation narrative structure.
    """
    brief = job.brief
    checkpoint = job.checkpoint or {}

    # Build the prompt for storyline generation
    prompt = _build_storyline_prompt(brief, checkpoint)

    try:
        response_text = integrations.generate_text(
            prompt=prompt,
            max_tokens=4096,
            temperature=0.7,
        )

        storyline_data = _parse_storyline_response(response_text)

        storyline = create_storyline(db, job, storyline_data)

        # Create slide specs from the storyline
        slides_data = storyline_data.get("slides", [])
        if slides_data:
            create_slide_specs(db, storyline, slides_data)

        update_job_status(
            db,
            job,
            status="review_required",
            stage="storyline_review",
            checkpoint={**checkpoint, "storyline_generated": True},
        )

        return storyline

    except Exception as exc:
        logger.exception("Storyline generation failed for job %s", job.id)
        update_job_status(
            db,
            job,
            status="failed",
            stage="storyline_generation",
            checkpoint={**checkpoint, "error": str(exc)},
        )
        raise


def _build_storyline_prompt(
    brief: dict[str, Any],
    checkpoint: dict[str, Any],
) -> str:
    """Build the prompt for storyline generation."""
    objective = brief.get("objective", "")
    audience = brief.get("audience", "")
    topic = brief.get("topic", "")
    intended_use = brief.get("intended_use", "")
    tone = brief.get("tone", "professional")
    language = brief.get("language", "English")
    slide_count = brief.get("slide_count")
    duration_minutes = brief.get("duration_minutes")

    # Determine target slide count
    target_slides = slide_count or 10
    if duration_minutes and not slide_count:
        # Rough estimate: 2-3 minutes per slide
        target_slides = max(5, min(30, int(duration_minutes / 2.5)))

    prompt = f"""Generate a presentation storyline in JSON format with the following structure:

{{
  "thesis": "<main thesis statement>",
  "narrative_arc": "<description of narrative flow>",
  "sections": [
    {{"title": "<section title>", "purpose": "<section purpose>"}}
  ],
  "slides": [
    {{
      "purpose": "<slide purpose>",
      "headline": "<action-oriented headline>",
      "takeaway": "<key message>",
      "supporting_content": []
    }}
  ],
  "evidence_gaps": []
}}

Presentation brief:
- Objective: {objective}
- Audience: {audience}
- Topic: {topic}
- Intended Use: {intended_use}
- Tone: {tone}
- Language: {language}
- Target slides: {target_slides}

Requirements:
1. Create exactly {target_slides} slides
2. Each slide must have a clear purpose and headline
3. The narrative must flow logically
4. Include a compelling thesis
5. Return ONLY valid JSON, no markdown or explanation
"""

    return prompt


def _parse_storyline_response(response_text: str) -> dict[str, Any]:
    """Parse the storyline response from Bedrock."""
    try:
        # Try to extract JSON from the response
        text = response_text.strip()
        if text.startswith("```json"):
            text = text[7:]
        if text.startswith("```"):
            text = text[3:]
        if text.endswith("```"):
            text = text[:-3]
        text = text.strip()

        return json.loads(text)
    except json.JSONDecodeError as exc:
        logger.warning("Failed to parse storyline JSON: %s", exc)
        # Return a minimal valid structure
        return {
            "thesis": "Generated presentation",
            "sections": [],
            "slides": [
                {
                    "purpose": "Introduction",
                    "headline": "Welcome",
                    "takeaway": "Overview of the presentation",
                    "supporting_content": [],
                }
            ],
            "evidence_gaps": [],
        }


def regenerate_content(
    db: Session,
    job: PresentationJob,
    scope: str,
    target_ids: list[uuid.UUID],
    instruction: str,
) -> PresentationJob:
    """Regenerate content for specified targets.

    Args:
        scope: One of 'element', 'slide', 'section', 'deck'
        target_ids: IDs of items to regenerate
        instruction: User instruction for regeneration

    Returns:
        Updated job
    """
    checkpoint = job.checkpoint or {}

    try:
        if scope == "deck":
            # Regenerate entire storyline
            return _regenerate_deck(db, job, instruction)
        elif scope == "section":
            return _regenerate_section(db, job, target_ids, instruction)
        elif scope == "slide":
            return _regenerate_slides(db, job, target_ids, instruction)
        elif scope == "element":
            return _regenerate_elements(db, job, target_ids, instruction)
        else:
            raise ValueError(f"Unknown regeneration scope: {scope}")

    except Exception as exc:
        logger.exception("Regeneration failed for job %s", job.id)
        update_job_status(
            db,
            job,
            status="failed",
            checkpoint={**checkpoint, "regeneration_error": str(exc)},
        )
        raise


def _regenerate_deck(
    db: Session,
    job: PresentationJob,
    instruction: str,
) -> PresentationJob:
    """Regenerate the entire deck."""
    brief = job.brief
    checkpoint = job.checkpoint or {}

    prompt = f"""Regenerate the presentation storyline with this instruction: {instruction}

Original brief:
- Objective: {brief.get('objective', '')}
- Audience: {brief.get('audience', '')}
- Topic: {brief.get('topic', '')}

Return a complete storyline JSON with thesis, sections, and slides.
"""

    response_text = integrations.generate_text(prompt=prompt, max_tokens=4096)
    storyline_data = _parse_storyline_response(response_text)

    storyline = create_storyline(db, job, storyline_data)
    slides_data = storyline_data.get("slides", [])
    if slides_data:
        create_slide_specs(db, storyline, slides_data)

    return update_job_status(
        db,
        job,
        status="review_required",
        checkpoint={**checkpoint, "regenerated": True},
    )


def _regenerate_section(
    db: Session,
    job: PresentationJob,
    target_ids: list[uuid.UUID],
    instruction: str,
) -> PresentationJob:
    """Regenerate a section (placeholder - would need section model)."""
    # For now, treat as deck regeneration
    return _regenerate_deck(db, job, instruction)


def _regenerate_slides(
    db: Session,
    job: PresentationJob,
    target_ids: list[uuid.UUID],
    instruction: str,
) -> PresentationJob:
    """Regenerate specific slides."""
    for slide_id in target_ids:
        slide = db.query(SlideSpec).filter(SlideSpec.id == slide_id).first()
        if slide and not slide.is_locked:
            prompt = f"""Regenerate this slide with instruction: {instruction}

Current slide:
- Purpose: {slide.purpose}
- Headline: {slide.headline}
- Takeaway: {slide.takeaway}

Return JSON: {{"purpose": "...", "headline": "...", "takeaway": "...", "supporting_content": []}}
"""
            response_text = integrations.generate_text(prompt=prompt, max_tokens=1024)
            slide_data = _parse_storyline_response(response_text)

            slide.purpose = slide_data.get("purpose", slide.purpose)
            slide.headline = slide_data.get("headline", slide.headline)
            slide.takeaway = slide_data.get("takeaway", slide.takeaway)
            db.add(slide)

    db.commit()
    return job


def _regenerate_elements(
    db: Session,
    job: PresentationJob,
    target_ids: list[uuid.UUID],
    instruction: str,
) -> PresentationJob:
    """Regenerate specific elements."""
    for element_id in target_ids:
        element = db.query(ElementSpec).filter(ElementSpec.id == element_id).first()
        if element and not element.is_locked:
            prompt = f"""Regenerate this {element.element_kind} element with instruction: {instruction}

Current content: {json.dumps(element.content)}

Return JSON with updated content.
"""
            response_text = integrations.generate_text(prompt=prompt, max_tokens=1024)
            new_content = _parse_storyline_response(response_text)
            element.content = new_content
            db.add(element)

    db.commit()
    return job


def generate_presentation(
    db: Session,
    job: PresentationJob,
    scope: str = "deck",
) -> PresentationArtifact:
    """Generate the final presentation artifact.

    This is a placeholder that creates a minimal artifact.
    Actual PPTX generation would require python-pptx integration.
    """
    checkpoint = job.checkpoint or {}

    try:
        # Get existing artifacts to determine version
        artifacts = get_job_artifacts(db, job.id)
        version = len(artifacts) + 1

        # Get output format from brief
        output_format = job.brief.get("output_format", "pptx")

        # Placeholder: create empty file data
        # In production, this would use python-pptx to generate actual content
        file_data = b"PK"  # Minimal ZIP header for PPTX

        generation_manifest = {
            "model_id": integrations.get_bedrock_model_id(),
            "generated_at": str(job.updated_at),
            "scope": scope,
        }

        artifact = create_artifact(
            db,
            job,
            version=version,
            format=output_format,
            file_data=file_data,
            change_summary=f"Generated version {version}",
            generation_manifest=generation_manifest,
        )

        update_job_status(
            db,
            job,
            status="review_required",
            stage="qa_review",
            checkpoint={**checkpoint, "generated": True, "artifact_id": str(artifact.id)},
        )

        return artifact

    except Exception as exc:
        logger.exception("Presentation generation failed for job %s", job.id)
        update_job_status(
            db,
            job,
            status="failed",
            stage="export",
            checkpoint={**checkpoint, "generation_error": str(exc)},
        )
        raise


def retry_stage(
    db: Session,
    job: PresentationJob,
    stage: str,
) -> PresentationJob:
    """Retry a failed stage from its checkpoint."""
    checkpoint = job.checkpoint or {}

    if stage == "storyline_generation":
        generate_storyline(db, job)
    elif stage == "export":
        generate_presentation(db, job)
    else:
        logger.warning("Unknown stage for retry: %s", stage)
        update_job_status(db, job, status="queued", stage=stage)

    return job
