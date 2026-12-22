import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { analyzeTemplate, getJob, uploadSource } from "../services/api";
import SourceReview from "../components/SourceReview";
import TemplatePreview from "../components/TemplatePreview";

function readable(value, fallback = "—") {
  return typeof value === "string" && value.trim() ? value : fallback;
}

export default function JobReviewPage() {
  const { jobId } = useParams();
  const [job, setJob] = useState(null);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState("");
  const [templateFile, setTemplateFile] = useState(null);
  const [templateProfile, setTemplateProfile] = useState(null);
  const [templateLoading, setTemplateLoading] = useState(false);
  const [templateError, setTemplateError] = useState("");
  const [templateMessage, setTemplateMessage] = useState("");

  useEffect(() => {
    let active = true;

    async function loadJob() {
      setLoading(true);
      setLoadError("");
      if (!jobId) {
        setJob(null);
        setLoadError("A presentation identifier is required to review this job.");
        setLoading(false);
        return;
      }
      try {
        const result = await getJob(jobId);
        if (active) {
          setJob(result ?? null);
          if (!result) setLoadError("Presentation details were not returned.");
        }
      } catch (error) {
        if (active) setLoadError(error?.message || "Presentation details could not be loaded.");
      } finally {
        if (active) setLoading(false);
      }
    }

    loadJob();
    return () => {
      active = false;
    };
  }, [jobId]);

  const handleTemplateFileChange = (event) => {
    setTemplateFile(event.target.files?.[0] ?? null);
    setTemplateError("");
    setTemplateMessage("");
    setTemplateProfile(null);
  };

  const handleTemplateAnalyze = async (event) => {
    event.preventDefault();
    setTemplateError("");
    setTemplateMessage("");
    if (!jobId || !templateFile) {
      setTemplateError("Choose a template file before analyzing it.");
      return;
    }

    setTemplateLoading(true);
    try {
      const asset = await uploadSource(jobId, templateFile, "template");
      if (!asset?.id) {
        setTemplateError("The template upload response did not include an asset identifier.");
        return;
      }
      const profile = await analyzeTemplate(jobId, asset.id);
      setTemplateProfile(profile ?? null);
      setTemplateMessage("Template analyzed. Review the detected profile below.");
    } catch (error) {
      setTemplateError(error?.message || "The template could not be uploaded or analyzed.");
    } finally {
      setTemplateLoading(false);
    }
  };

  return (
    <main className="page-shell" data-testid="job-review-page">
      <header className="page-header">
        <div>
          <p className="eyebrow">Presentation workspace</p>
          <h1 className="page-title">Review presentation</h1>
          <p className="page-intro">Check the saved brief, source material, and template profile before moving into slide planning.</p>
        </div>
      </header>

      {loading ? (
        <p className="state-message" role="status" aria-busy="true" data-testid="job-review-loading">Loading presentation…</p>
      ) : loadError ? (
        <section className="state-panel" aria-label="Presentation unavailable">
          <p className="state-message state-error" role="alert" data-testid="job-review-error">{loadError}</p>
        </section>
      ) : job ? (
        <>
          <section className="review-summary" aria-labelledby="review-summary-title" data-testid="job-review-summary">
            <div className="section-heading">
              <div>
                <h2 id="review-summary-title">Saved presentation brief</h2>
                <p className="section-description">Confirm the request and current processing state.</p>
              </div>
              <span className="status-label" data-testid="job-review-status">{readable(job.status, "Status unavailable")}</span>
            </div>
            <dl className="job-created-details">
              <div><dt>Presentation ID</dt><dd data-testid="job-review-id">{readable(job.id)}</dd></div>
              <div><dt>Current stage</dt><dd data-testid="job-review-stage">{readable(job.current_stage, "Stage unavailable")}</dd></div>
            </dl>
            <dl className="source-asset-details">
              <div><dt>Objective</dt><dd>{readable(job.brief?.objective)}</dd></div>
              <div><dt>Topic</dt><dd>{readable(job.brief?.topic)}</dd></div>
              <div><dt>Audience</dt><dd>{readable(job.brief?.audience)}</dd></div>
              <div><dt>Intended use</dt><dd>{readable(job.brief?.intended_use)}</dd></div>
              <div><dt>Slide count</dt><dd>{job.brief?.slide_count == null ? "—" : String(job.brief.slide_count)}</dd></div>
              <div><dt>Duration</dt><dd>{job.brief?.duration_minutes == null ? "—" : `${job.brief.duration_minutes} minutes`}</dd></div>
              <div><dt>Tone</dt><dd>{readable(job.brief?.tone)}</dd></div>
              <div><dt>Language</dt><dd>{readable(job.brief?.language)}</dd></div>
              <div><dt>Slide size</dt><dd>{readable(job.brief?.aspect_ratio)}</dd></div>
              <div><dt>Output</dt><dd>{readable(job.brief?.output_format).toUpperCase()}</dd></div>
            </dl>
            <nav className="review-navigation" aria-label="Presentation workflow">
              <Link className="text-link" to={`/jobs/${encodeURIComponent(jobId)}`}>View progress</Link>
              <Link className="text-link" to={`/jobs/${encodeURIComponent(jobId)}/storyline`}>Plan slides</Link>
            </nav>
          </section>

          <SourceReview jobId={jobId} />

          <section className="template-workflow" aria-labelledby="template-upload-title" data-testid="template-workflow">
            <div className="section-heading">
              <div>
                <h2 id="template-upload-title">Analyze a presentation template</h2>
                <p className="section-description">Upload a template to create a detected profile for review.</p>
              </div>
            </div>
            <form className="template-upload-form" onSubmit={handleTemplateAnalyze} data-testid="template-upload-form">
              <label className="form-field">
                <span>Template file</span>
                <input className="text-input" type="file" onChange={handleTemplateFileChange} disabled={templateLoading} data-testid="template-file" />
              </label>
              <button className="button button-primary" type="submit" disabled={templateLoading || !templateFile} data-testid="template-analyze">
                {templateLoading ? "Uploading and analyzing…" : "Analyze template"}
              </button>
            </form>
            {templateError ? <p className="state-message state-error" role="alert" data-testid="template-workflow-error">{templateError}</p> : null}
            {templateMessage ? <p className="state-message state-success" role="status" data-testid="template-workflow-success">{templateMessage}</p> : null}
            <TemplatePreview profile={templateProfile} loading={templateLoading} error={templateError} />
          </section>
        </>
      ) : (
        <p className="state-message" data-testid="job-review-empty">Presentation details are not available.</p>
      )}
    </main>
  );
}
