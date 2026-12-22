import { useCallback, useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { generateStoryline, getJob, retryJobStage, submitClarifications } from "../services/api";
import ArtifactExport from "../components/ArtifactExport";
import QAFindings from "../components/QAFindings";

function questionText(question) {
  if (typeof question === "string") return question;
  if (question && typeof question === "object") {
    const text = question.question ?? question.text ?? question.prompt;
    if (typeof text === "string" && text.trim()) return text;
  }
  return "Clarification question";
}

function readableDate(value) {
  if (typeof value !== "string" || !value) return "—";
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? "—" : date.toLocaleString();
}

export default function JobProgressPage() {
  const { jobId } = useParams();
  const navigate = useNavigate();
  const [job, setJob] = useState(null);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState("");
  const [answers, setAnswers] = useState({});
  const [proceed, setProceed] = useState(false);
  const [actionError, setActionError] = useState("");
  const [actionMessage, setActionMessage] = useState("");
  const [busyAction, setBusyAction] = useState("");

  const loadJob = useCallback(async () => {
    if (!jobId) {
      setJob(null);
      setLoadError("A presentation identifier is required to view progress.");
      setLoading(false);
      return;
    }

    setLoading(true);
    setLoadError("");
    try {
      const result = await getJob(jobId);
      setJob(result ?? null);
      if (!result) setLoadError("The presentation details were not returned.");
    } catch (error) {
      setLoadError(error?.message || "Presentation progress could not be loaded.");
    } finally {
      setLoading(false);
    }
  }, [jobId]);

  useEffect(() => {
    loadJob();
  }, [loadJob]);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setAnswers((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
    setActionError("");
    setActionMessage("");
  };

  const handleClarificationSubmit = async (event) => {
    event.preventDefault();
    if (!jobId || busyAction) return;

    const questions = Array.isArray(job?.clarification_questions) ? job.clarification_questions : [];
    const answerEntries = questions.map((question, index) => [
      questionText(question),
      String(answers[String(index)] ?? "").trim()
    ]).filter(([, answer]) => answer.length > 0);

    if (answerEntries.length === 0 && !proceed) {
      setActionError("Answer at least one question or choose to proceed without further clarification.");
      setActionMessage("");
      return;
    }

    setBusyAction("clarifications");
    setActionError("");
    setActionMessage("");
    try {
      const updatedJob = await submitClarifications(jobId, Object.fromEntries(answerEntries), proceed);
      if (updatedJob) setJob(updatedJob);
      setActionMessage("Your clarification response was saved.");
    } catch (error) {
      setActionError(error?.message || "Your clarification response could not be saved.");
    } finally {
      setBusyAction("");
    }
  };

  const handleRetry = async () => {
    if (!jobId || !job?.current_stage || busyAction) return;
    setBusyAction("retry");
    setActionError("");
    setActionMessage("");
    try {
      const updatedJob = await retryJobStage(jobId, job.current_stage);
      if (updatedJob) setJob(updatedJob);
      setActionMessage("Retry accepted. Presentation progress has been updated.");
    } catch (error) {
      setActionError(error?.message || "The presentation stage could not be retried.");
    } finally {
      setBusyAction("");
    }
  };

  const handleGenerateStoryline = async () => {
    if (!jobId || busyAction) return;
    setBusyAction("storyline");
    setActionError("");
    setActionMessage("");
    try {
      const updatedJob = await generateStoryline(jobId);
      if (updatedJob) setJob(updatedJob);
      setActionMessage("Storyline generation was accepted.");
    } catch (error) {
      setActionError(error?.message || "Storyline generation could not be started.");
    } finally {
      setBusyAction("");
    }
  };

  const questions = Array.isArray(job?.clarification_questions) ? job.clarification_questions : [];
  const status = typeof job?.status === "string" && job.status ? job.status : "Status unavailable";
  const currentStage = typeof job?.current_stage === "string" && job.current_stage ? job.current_stage : "Stage unavailable";
  const isFailed = status.toLowerCase() === "failed";

  return (
    <main className="page-shell" data-testid="job-progress-page">
      <header className="page-header">
        <div>
          <p className="eyebrow">Presentation workspace</p>
          <h1 className="page-title">Presentation progress</h1>
          <p className="page-intro">Track the current stage, respond to clarifications, and continue reviewing your presentation.</p>
        </div>
        <button
          className="button button-secondary"
          type="button"
          onClick={loadJob}
          disabled={loading || !jobId}
          data-testid="job-progress-refresh"
        >
          {loading ? "Refreshing…" : "Refresh status"}
        </button>
      </header>

      {loading ? (
        <p className="state-message" role="status" aria-busy="true" data-testid="job-progress-loading">Loading presentation progress…</p>
      ) : loadError ? (
        <section className="state-panel" aria-label="Presentation progress unavailable">
          <p className="state-message state-error" role="alert" data-testid="job-progress-error">{loadError}</p>
          <button className="button button-secondary" type="button" onClick={loadJob} data-testid="job-progress-retry-load">Try again</button>
        </section>
      ) : job ? (
        <>
          <section className="progress-summary" aria-labelledby="progress-summary-title" data-testid="job-progress-summary">
            <div className="section-heading">
              <div>
                <h2 id="progress-summary-title">Job status</h2>
                <p className="section-description">Your saved brief and the latest processing stage.</p>
              </div>
              <span className={`status-label status-${status.toLowerCase().replaceAll("_", "-")}`} data-testid="job-progress-status">{status}</span>
            </div>
            <dl className="job-created-details">
              <div>
                <dt>Presentation ID</dt>
                <dd data-testid="job-progress-id">{job.id ?? "—"}</dd>
              </div>
              <div>
                <dt>Current stage</dt>
                <dd data-testid="job-progress-stage">{currentStage}</dd>
              </div>
              <div>
                <dt>Created</dt>
                <dd>{readableDate(job.created_at)}</dd>
              </div>
              <div>
                <dt>Last updated</dt>
                <dd>{readableDate(job.updated_at)}</dd>
              </div>
            </dl>
            {job.brief && typeof job.brief === "object" ? (
              <div className="progress-brief" data-testid="job-progress-brief">
                <h3>Brief</h3>
                <dl className="source-asset-details">
                  <div><dt>Objective</dt><dd>{job.brief.objective ?? "—"}</dd></div>
                  <div><dt>Topic</dt><dd>{job.brief.topic ?? "—"}</dd></div>
                  <div><dt>Audience</dt><dd>{job.brief.audience ?? "—"}</dd></div>
                  <div><dt>Intended use</dt><dd>{job.brief.intended_use ?? "—"}</dd></div>
                </dl>
              </div>
            ) : null}
            <div className="progress-actions">
              {isFailed ? (
                <button
                  className="button button-primary"
                  type="button"
                  onClick={handleRetry}
                  disabled={Boolean(busyAction) || !job.current_stage}
                  data-testid="job-progress-retry-stage"
                >
                  {busyAction === "retry" ? "Retrying stage…" : "Retry failed stage"}
                </button>
              ) : null}
              <button
                className="button button-secondary"
                type="button"
                onClick={handleGenerateStoryline}
                disabled={Boolean(busyAction)}
                data-testid="job-progress-generate-storyline"
              >
                {busyAction === "storyline" ? "Starting…" : "Generate storyline"}
              </button>
              <button
                className="button button-secondary"
                type="button"
                onClick={() => navigate(`/jobs/${encodeURIComponent(jobId)}/storyline`)}
                data-testid="job-progress-open-storyline"
              >
                Review slide plan
              </button>
            </div>
          </section>

          {questions.length > 0 ? (
            <section className="form-section" aria-labelledby="clarifications-title" data-testid="job-clarifications">
              <div className="section-heading">
                <div>
                  <h2 id="clarifications-title">Clarifications needed</h2>
                  <p className="section-description">Answer what you can, or explicitly proceed without additional answers.</p>
                </div>
              </div>
              <form onSubmit={handleClarificationSubmit} data-testid="clarifications-form">
                <div className="form-grid">
                  {questions.map((question, index) => (
                    <label className="form-field form-field-wide" key={`${index}-${questionText(question)}`}>
                      <span>{questionText(question)}</span>
                      <textarea
                        className="text-input"
                        name={String(index)}
                        value={answers[String(index)] ?? ""}
                        onChange={handleChange}
                        maxLength={4000}
                        disabled={Boolean(busyAction)}
                        data-testid="clarification-answer"
                      />
                    </label>
                  ))}
                </div>
                <label className="form-field form-field-checkbox">
                  <input
                    className="checkbox-input"
                    type="checkbox"
                    checked={proceed}
                    onChange={(event) => {
                      setProceed(event.target.checked);
                      setActionError("");
                      setActionMessage("");
                    }}
                    disabled={Boolean(busyAction)}
                    data-testid="clarifications-proceed"
                  />
                  <span>Proceed without answering every question</span>
                </label>
                <button
                  className="button button-primary"
                  type="submit"
                  disabled={Boolean(busyAction)}
                  data-testid="clarifications-submit"
                >
                  {busyAction === "clarifications" ? "Saving response…" : "Submit clarification"}
                </button>
              </form>
            </section>
          ) : null}

          {actionError ? <p className="state-message state-error" role="alert" data-testid="job-progress-action-error">{actionError}</p> : null}
          {actionMessage ? <p className="state-message state-success" role="status" data-testid="job-progress-action-success">{actionMessage}</p> : null}

          <QAFindings jobId={jobId} />
          <ArtifactExport jobId={jobId} />
        </>
      ) : (
        <p className="state-message" data-testid="job-progress-empty">Presentation details are not available.</p>
      )}
    </main>
  );
}
