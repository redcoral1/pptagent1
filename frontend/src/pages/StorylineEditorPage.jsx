import { useCallback, useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import SlideEditor from "../components/SlideEditor";
import { generateStoryline, getJob, getStoryline } from "../services/api";

function readable(value, fallback = "—") {
  return typeof value === "string" && value.trim() ? value : fallback;
}

export default function StorylineEditorPage() {
  const { jobId } = useParams();
  const [job, setJob] = useState(null);
  const [storyline, setStoryline] = useState(null);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState("");
  const [generating, setGenerating] = useState(false);
  const [actionError, setActionError] = useState("");
  const [actionMessage, setActionMessage] = useState("");

  const loadWorkspace = useCallback(async () => {
    if (!jobId) {
      setJob(null);
      setStoryline(null);
      setLoadError("A presentation identifier is required to edit its slide plan.");
      setLoading(false);
      return;
    }

    setLoading(true);
    setLoadError("");
    try {
      const jobResult = await getJob(jobId);
      setJob(jobResult ?? null);
      if (!jobResult) {
        setStoryline(null);
        setLoadError("Presentation details were not returned.");
        return;
      }

      try {
        const storylineResult = await getStoryline(jobId);
        setStoryline(storylineResult ?? null);
      } catch (error) {
        if (error?.status === 404) {
          setStoryline(null);
        } else {
          throw error;
        }
      }
    } catch (error) {
      setLoadError(error?.message || "The presentation slide plan could not be loaded.");
    } finally {
      setLoading(false);
    }
  }, [jobId]);

  useEffect(() => {
    loadWorkspace();
  }, [loadWorkspace]);

  const handleGenerate = async () => {
    if (!jobId || generating) return;
    setGenerating(true);
    setActionError("");
    setActionMessage("");
    try {
      const updatedJob = await generateStoryline(jobId);
      if (updatedJob) setJob(updatedJob);
      const result = await getStoryline(jobId);
      setStoryline(result ?? null);
      setActionMessage("Storyline generated. Review and edit the slide plan below.");
    } catch (error) {
      setActionError(error?.message || "Storyline generation could not be completed.");
    } finally {
      setGenerating(false);
    }
  };

  const handleSaved = (savedStoryline) => {
    if (savedStoryline) setStoryline(savedStoryline);
  };

  return (
    <main className="page-shell" data-testid="storyline-editor-page">
      {loading ? (
        <>
          <header className="page-header">
            <div>
              <p className="eyebrow">Presentation workspace</p>
              <h1 className="page-title">Storyline editor</h1>
            </div>
          </header>
          <p className="state-message" role="status" aria-busy="true" data-testid="storyline-loading">Loading presentation and slide plan…</p>
        </>
      ) : loadError ? (
        <>
          <header className="page-header">
            <div>
              <p className="eyebrow">Presentation workspace</p>
              <h1 className="page-title">Storyline editor</h1>
            </div>
          </header>
          <section className="state-panel" aria-label="Slide plan unavailable">
            <p className="state-message state-error" role="alert" data-testid="storyline-load-error">{loadError}</p>
            <button className="button button-secondary" type="button" onClick={loadWorkspace} data-testid="storyline-retry-load">Try again</button>
          </section>
        </>
      ) : (
        <>
          <header className="page-header">
            <div>
              <p className="eyebrow">Presentation workspace</p>
              <h1 className="page-title">Storyline editor</h1>
              <p className="page-intro">Shape a clear narrative before rendering. Each slide should have one primary message and retain its supporting evidence.</p>
            </div>
          </header>

          <section className="review-summary" aria-labelledby="storyline-job-title" data-testid="storyline-job-summary">
            <div className="section-heading">
              <div>
                <h2 id="storyline-job-title">{readable(job?.brief?.topic, "Presentation slide plan")}</h2>
                <p className="section-description">Presentation {readable(job?.id)} · {readable(job?.status, "Status unavailable")}</p>
              </div>
              <Link className="text-link" to={`/jobs/${encodeURIComponent(jobId)}`}>View progress</Link>
            </div>
            {storyline ? (
              <p className="storyline-thesis" data-testid="storyline-thesis">
                <strong>Thesis</strong> {readable(storyline?.content?.thesis, "No thesis has been provided yet.")}
              </p>
            ) : (
              <div className="state-panel" data-testid="storyline-not-generated">
                <p className="state-message">There is no saved storyline for this presentation yet.</p>
                <button
                  className="button button-primary"
                  type="button"
                  onClick={handleGenerate}
                  disabled={generating}
                  data-testid="storyline-generate"
                >
                  {generating ? "Generating storyline…" : "Generate storyline"}
                </button>
              </div>
            )}
          </section>

          {actionError ? <p className="state-message state-error" role="alert" data-testid="storyline-action-error">{actionError}</p> : null}
          {actionMessage ? <p className="state-message state-success" role="status" data-testid="storyline-action-success">{actionMessage}</p> : null}

          {storyline ? <SlideEditor jobId={jobId} storyline={storyline} onSaved={handleSaved} /> : null}
        </>
      )}
    </main>
  );
}
