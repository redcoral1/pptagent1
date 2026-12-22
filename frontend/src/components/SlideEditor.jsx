import { useEffect, useState } from "react";
import { getStoryline, setSlideLock, updateStoryline } from "../services/api";

function getSlides(storyline) {
  const slides = storyline?.content?.slides;
  return Array.isArray(slides) ? slides : [];
}

function createSlideId() {
  if (typeof crypto !== "undefined" && typeof crypto.randomUUID === "function") {
    return crypto.randomUUID();
  }
  return "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx".replace(/[xy]/g, (character) => {
    const random = Math.floor(Math.random() * 16);
    const value = character === "x" ? random : (random & 3) | 8;
    return value.toString(16);
  });
}

function supportingFields(slide) {
  const items = Array.isArray(slide?.supporting_content) ? slide.supporting_content : [];
  const first = items.find((item) => item && typeof item === "object") || {};
  const text = items
    .map((item) => {
      if (typeof item === "string") return item;
      if (!item || typeof item !== "object") return "";
      return item.text ?? item.content ?? item.value ?? "";
    })
    .filter((value) => typeof value === "string" && value.length > 0)
    .join("\n");

  return {
    text,
    evidence: typeof first.evidence === "string" ? first.evidence : "",
    proposed_visual: typeof first.proposed_visual === "string" ? first.proposed_visual : ""
  };
}

function createSupportingContent(slide, field, value) {
  const current = Array.isArray(slide?.supporting_content) ? slide.supporting_content : [];
  const fields = supportingFields(slide);
  fields[field] = value;
  const textItems = fields.text
    .split("\n")
    .map((item) => item.trim())
    .filter(Boolean);
  const hasAdditionalDetails = Boolean(fields.evidence.trim() || fields.proposed_visual.trim());

  if (textItems.length === 0 && !hasAdditionalDetails) return [];

  const existingObject = current.find((item) => item && typeof item === "object") || {};
  if (textItems.length === 0) {
    return [{
      ...existingObject,
      evidence: fields.evidence,
      proposed_visual: fields.proposed_visual
    }];
  }

  return textItems.map((text, index) => ({
    ...(index === 0 ? existingObject : {}),
    text,
    evidence: index === 0 ? fields.evidence : "",
    proposed_visual: index === 0 ? fields.proposed_visual : ""
  }));
}

function SlideCard({ slide, index, count, busy, onFieldChange, onMove, onRemove, onLock }) {
  const [formData, setFormData] = useState(() => ({
    purpose: slide?.purpose ?? "",
    headline: slide?.headline ?? "",
    takeaway: slide?.takeaway ?? "",
    ...supportingFields(slide)
  }));

  useEffect(() => {
    setFormData({
      purpose: slide?.purpose ?? "",
      headline: slide?.headline ?? "",
      takeaway: slide?.takeaway ?? "",
      ...supportingFields(slide)
    });
  }, [slide]);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
    onFieldChange(slide?.id, name, type === "checkbox" ? checked : value);
  };

  const isLocked = Boolean(slide?.is_locked);
  const slideLabel = `Slide ${index + 1}`;

  return (
    <article className="slide-editor-card" data-testid="slide-editor-row" aria-labelledby={`slide-title-${slide?.id ?? index}`}>
      <div className="slide-editor-card-heading">
        <div>
          <p className="slide-position">{slideLabel} of {count}</p>
          <h3 id={`slide-title-${slide?.id ?? index}`} className="slide-headline-preview">
            {formData.headline.trim() || "Untitled slide"}
          </h3>
        </div>
        <span className={`status-label ${isLocked ? "status-locked" : "status-draft"}`} data-testid="slide-lock-status">
          {isLocked ? "Locked" : "Editable"}
        </span>
      </div>

      <div className="slide-editor-fields">
        <label className="form-field">
          <span>Purpose</span>
          <textarea
            className="text-input"
            name="purpose"
            value={formData.purpose}
            onChange={handleChange}
            maxLength={2000}
            disabled={busy || isLocked}
            data-testid="slide-purpose"
            aria-label={`${slideLabel} purpose`}
          />
        </label>
        <label className="form-field">
          <span>Primary message</span>
          <input
            className="text-input"
            name="headline"
            value={formData.headline}
            onChange={handleChange}
            maxLength={500}
            disabled={busy || isLocked}
            data-testid="slide-headline"
            aria-label={`${slideLabel} primary message`}
          />
        </label>
        <label className="form-field">
          <span>Takeaway</span>
          <textarea
            className="text-input"
            name="takeaway"
            value={formData.takeaway}
            onChange={handleChange}
            maxLength={2000}
            disabled={busy || isLocked}
            data-testid="slide-takeaway"
            aria-label={`${slideLabel} takeaway`}
          />
        </label>
        <label className="form-field">
          <span>Supporting content <span className="field-hint">One item per line</span></span>
          <textarea
            className="text-input"
            name="text"
            value={formData.text}
            onChange={handleChange}
            disabled={busy || isLocked}
            data-testid="slide-supporting-content"
            aria-label={`${slideLabel} supporting content`}
          />
        </label>
        <label className="form-field">
          <span>Evidence and provenance</span>
          <textarea
            className="text-input"
            name="evidence"
            value={formData.evidence}
            onChange={handleChange}
            disabled={busy || isLocked}
            data-testid="slide-evidence"
            aria-label={`${slideLabel} evidence and provenance`}
          />
        </label>
        <label className="form-field">
          <span>Proposed visual</span>
          <input
            className="text-input"
            name="proposed_visual"
            value={formData.proposed_visual}
            onChange={handleChange}
            disabled={busy || isLocked}
            data-testid="slide-proposed-visual"
            aria-label={`${slideLabel} proposed visual`}
          />
        </label>
      </div>

      <div className="slide-editor-actions" aria-label={`${slideLabel} actions`}>
        <button
          className="button button-secondary"
          type="button"
          onClick={() => onMove(index, -1)}
          disabled={busy || index === 0 || isLocked}
          data-testid="slide-move-up"
          aria-label={`Move ${slideLabel} up`}
        >
          Move up
        </button>
        <button
          className="button button-secondary"
          type="button"
          onClick={() => onMove(index, 1)}
          disabled={busy || index === count - 1 || isLocked}
          data-testid="slide-move-down"
          aria-label={`Move ${slideLabel} down`}
        >
          Move down
        </button>
        <button
          className="button button-secondary"
          type="button"
          onClick={() => onLock(slide)}
          disabled={busy || !slide?.id}
          data-testid="slide-lock-toggle"
          aria-label={`${isLocked ? "Unlock" : "Lock"} ${slideLabel}`}
        >
          {isLocked ? "Unlock slide" : "Lock slide"}
        </button>
        <button
          className="button button-secondary"
          type="button"
          onClick={() => onRemove(slide?.id)}
          disabled={busy || isLocked}
          data-testid="slide-remove"
          aria-label={`Remove ${slideLabel}`}
        >
          Remove
        </button>
      </div>
    </article>
  );
}

export default function SlideEditor({ jobId, storyline, onSaved }) {
  const [currentStoryline, setCurrentStoryline] = useState(storyline ?? null);
  const [slides, setSlides] = useState(() => getSlides(storyline));
  const [loading, setLoading] = useState(!storyline && Boolean(jobId));
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");

  useEffect(() => {
    if (storyline) {
      setCurrentStoryline(storyline);
      setSlides(getSlides(storyline));
      setLoading(false);
      setError("");
      return undefined;
    }

    if (!jobId) {
      setCurrentStoryline(null);
      setSlides([]);
      setLoading(false);
      setError("A presentation job is required to edit its storyline.");
      return undefined;
    }

    let active = true;
    setLoading(true);
    setError("");
    getStoryline(jobId)
      .then((result) => {
        if (active) {
          setCurrentStoryline(result ?? null);
          setSlides(getSlides(result));
        }
      })
      .catch((loadError) => {
        if (active) setError(loadError?.message || "The slide plan could not be loaded.");
      })
      .finally(() => {
        if (active) setLoading(false);
      });

    return () => {
      active = false;
    };
  }, [jobId, storyline]);

  const handleFieldChange = (slideId, field, value) => {
    setSlides((previous) => previous.map((slide) => {
      if (slide?.id !== slideId) return slide;
      if (field === "text" || field === "evidence" || field === "proposed_visual") {
        return { ...slide, supporting_content: createSupportingContent(slide, field, value) };
      }
      return { ...slide, [field]: value };
    }));
    setMessage("");
  };

  const handleAddSlide = () => {
    setSlides((previous) => [
      ...previous,
      {
        id: createSlideId(),
        purpose: "",
        headline: "",
        takeaway: "",
        supporting_content: [],
        is_locked: false
      }
    ]);
    setMessage("");
  };

  const handleRemoveSlide = (slideId) => {
    setSlides((previous) => previous.filter((slide) => slide?.id !== slideId));
    setMessage("");
  };

  const handleMoveSlide = (index, direction) => {
    setSlides((previous) => {
      const destination = index + direction;
      if (destination < 0 || destination >= previous.length) return previous;
      const reordered = [...previous];
      [reordered[index], reordered[destination]] = [reordered[destination], reordered[index]];
      return reordered;
    });
    setMessage("");
  };

  const handleLockSlide = async (slide) => {
    if (!jobId || !slide?.id || saving) return;
    setSaving(true);
    setError("");
    setMessage("");
    try {
      const result = await setSlideLock(jobId, slide.id, !Boolean(slide.is_locked));
      setSlides((previous) => previous.map((item) => item?.id === slide.id
        ? { ...item, is_locked: Boolean(result?.is_locked) }
        : item));
      setMessage(result?.is_locked ? "Slide locked." : "Slide unlocked.");
    } catch (lockError) {
      setError(lockError?.message || "The slide lock could not be updated.");
    } finally {
      setSaving(false);
    }
  };

  const handleSave = async (event) => {
    event.preventDefault();
    if (!jobId || saving) return;
    if (slides.length === 0) {
      setError("Add at least one slide before saving the plan.");
      setMessage("");
      return;
    }

    const invalidSlide = slides.find((slide) =>
      !String(slide?.purpose ?? "").trim() ||
      !String(slide?.headline ?? "").trim() ||
      !String(slide?.takeaway ?? "").trim()
    );
    if (invalidSlide) {
      setError("Every slide needs a purpose, primary message, and takeaway.");
      setMessage("");
      return;
    }

    const existingContent = currentStoryline?.content && typeof currentStoryline.content === "object"
      ? currentStoryline.content
      : {};
    const payload = {
      thesis: String(existingContent.thesis ?? "Presentation storyline"),
      sections: Array.isArray(existingContent.sections) ? existingContent.sections : [],
      slides: slides.map((slide) => ({
        id: slide.id,
        purpose: slide.purpose,
        headline: slide.headline,
        takeaway: slide.takeaway,
        supporting_content: Array.isArray(slide.supporting_content) ? slide.supporting_content : [],
        is_locked: Boolean(slide.is_locked)
      }))
    };

    setSaving(true);
    setError("");
    setMessage("");
    try {
      const result = await updateStoryline(jobId, payload);
      const saved = result ?? currentStoryline;
      setCurrentStoryline(saved);
      if (result?.content && Array.isArray(result.content.slides)) {
        setSlides(result.content.slides);
      }
      setMessage("Slide plan saved.");
      if (typeof onSaved === "function") onSaved(saved);
    } catch (saveError) {
      setError(saveError?.message || "The slide plan could not be saved.");
    } finally {
      setSaving(false);
    }
  };

  return (
    <section className="slide-editor-panel" aria-labelledby="slide-editor-title" data-testid="slide-editor">
      <div className="section-heading">
        <div>
          <h2 id="slide-editor-title">Plan and review slides</h2>
          <p className="section-description">Give each slide one clear message, with supporting content and its evidence kept visible.</p>
        </div>
      </div>

      {loading ? (
        <p className="state-message" role="status" data-testid="slide-editor-loading">Loading slide plan…</p>
      ) : error && !currentStoryline && slides.length === 0 ? (
        <p className="state-message state-error" role="alert" data-testid="slide-editor-load-error">{error}</p>
      ) : (
        <form onSubmit={handleSave} data-testid="slide-editor-form">
          {slides.length === 0 ? (
            <p className="state-message" data-testid="slide-editor-empty">No slides are planned yet. Add a slide to begin.</p>
          ) : (
            <div className="slide-editor-list" data-testid="slide-editor-list">
              {slides.map((slide, index) => (
                <SlideCard
                  key={slide?.id ?? `slide-${index}`}
                  slide={slide}
                  index={index}
                  count={slides.length}
                  busy={saving}
                  onFieldChange={handleFieldChange}
                  onMove={handleMoveSlide}
                  onRemove={handleRemoveSlide}
                  onLock={handleLockSlide}
                />
              ))}
            </div>
          )}

          {error ? <p className="state-message state-error" role="alert" data-testid="slide-editor-error">{error}</p> : null}
          {message ? <p className="state-message state-success" role="status" data-testid="slide-editor-success">{message}</p> : null}

          <div className="slide-editor-footer">
            <button
              className="button button-secondary"
              type="button"
              onClick={handleAddSlide}
              disabled={saving}
              data-testid="slide-add"
            >
              Add slide
            </button>
            <button
              className="button button-primary"
              type="submit"
              disabled={saving || loading || !jobId}
              data-testid="slide-save"
            >
              {saving ? "Saving…" : "Save slide plan"}
            </button>
          </div>
        </form>
      )}
    </section>
  );
}
