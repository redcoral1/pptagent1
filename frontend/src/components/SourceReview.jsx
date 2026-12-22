import { useState } from "react";
import { reviewSource, uploadSource } from "../services/api";

const DECISIONS = [
  { value: "accepted", label: "Accept" },
  { value: "rejected", label: "Reject" },
  { value: "needs_clarification", label: "Needs clarification" }
];

function displayValue(value, fallback = "Not provided") {
  if (value === null || value === undefined || value === "") return fallback;
  if (typeof value === "string" || typeof value === "number" || typeof value === "boolean") {
    return String(value);
  }
  return fallback;
}

function getFacts(asset) {
  const facts = asset?.extracted_content?.facts;
  return Array.isArray(facts) ? facts : [];
}

function factIdentifier(fact) {
  return typeof fact?.fact_id === "string" ? fact.fact_id : "";
}

function FactCard({ fact, index, decision, onDecisionChange }) {
  const label = displayValue(fact?.claim ?? fact?.name ?? fact?.label, `Extracted fact ${index + 1}`);
  const value = displayValue(fact?.source_value ?? fact?.value);
  const unit = displayValue(fact?.unit, "");
  const provenance = displayValue(fact?.provenance ?? fact?.source_reference ?? fact?.citation);
  const period = displayValue(fact?.period, "");
  const isConflict = Boolean(fact?.conflict ?? fact?.has_conflict);

  return (
    <article className="source-fact" data-testid="source-fact-row">
      <div className="source-fact-heading">
        <h3>{label}</h3>
        {isConflict ? (
          <span className="status-label status-warning" data-testid="source-fact-conflict">Conflicting claim</span>
        ) : null}
      </div>
      <dl className="source-fact-details">
        <div>
          <dt>Source value</dt>
          <dd>{value}{unit ? ` ${unit}` : ""}</dd>
        </div>
        {period ? (
          <div>
            <dt>Period</dt>
            <dd>{period}</dd>
          </div>
        ) : null}
        <div>
          <dt>Provenance</dt>
          <dd>{provenance}</dd>
        </div>
      </dl>
      {factIdentifier(fact) ? (
        <label className="form-field source-decision-field">
          <span>Review decision</span>
          <select
            className="text-input"
            value={decision || ""}
            onChange={(event) => onDecisionChange(factIdentifier(fact), event.target.value)}
            data-testid="source-fact-decision"
            aria-label={`Review decision for ${label}`}
          >
            <option value="">Choose a decision</option>
            {DECISIONS.map((option) => (
              <option key={option.value} value={option.value}>{option.label}</option>
            ))}
          </select>
        </label>
      ) : (
        <p className="state-message" data-testid="source-fact-review-unavailable">
          This extracted fact has no review identifier, so it cannot be submitted for review.
        </p>
      )}
    </article>
  );
}

export default function SourceReview({ jobId }) {
  const [assetKind, setAssetKind] = useState("source");
  const [file, setFile] = useState(null);
  const [asset, setAsset] = useState(null);
  const [decisions, setDecisions] = useState({});
  const [uploading, setUploading] = useState(false);
  const [reviewing, setReviewing] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");

  const facts = getFacts(asset);
  const handleUpload = async (event) => {
    event.preventDefault();
    setError("");
    setMessage("");
    if (!jobId) {
      setError("A presentation job is required before uploading a file.");
      return;
    }
    if (!file) {
      setError("Choose a file to upload.");
      return;
    }

    setUploading(true);
    try {
      const result = await uploadSource(jobId, file, assetKind);
      setAsset(result ?? null);
      setDecisions({});
      setFile(null);
      event.currentTarget.reset();
      setMessage("File uploaded. Review its validation status and any extracted facts below.");
    } catch (uploadError) {
      setError(uploadError?.message || "The file could not be uploaded.");
    } finally {
      setUploading(false);
    }
  };

  const handleDecisionChange = (factId, decision) => {
    setDecisions((previous) => ({ ...previous, [factId]: decision }));
    setMessage("");
  };

  const handleReview = async (event) => {
    event.preventDefault();
    setError("");
    setMessage("");
    if (!jobId || !asset?.id) {
      setError("Upload a source file before submitting fact reviews.");
      return;
    }

    const factDecisions = facts
      .map((fact) => ({ fact_id: factIdentifier(fact), decision: decisions[factIdentifier(fact)] }))
      .filter((item) => item.fact_id && DECISIONS.some((option) => option.value === item.decision));

    if (factDecisions.length === 0) {
      setError("Choose a review decision for at least one identified fact.");
      return;
    }

    setReviewing(true);
    try {
      const result = await reviewSource(jobId, asset.id, factDecisions);
      setMessage(result?.message || `${result?.reviewed_count ?? factDecisions.length} fact review(s) recorded.`);
    } catch (reviewError) {
      setError(reviewError?.message || "Fact reviews could not be saved.");
    } finally {
      setReviewing(false);
    }
  };

  return (
    <section className="source-review-panel" aria-labelledby="source-review-title" data-testid="source-review">
      <div className="section-heading">
        <div>
          <h2 id="source-review-title">Sources and fact review</h2>
          <p className="section-description">Upload supporting material, check validation, and record decisions on extracted claims and their provenance.</p>
        </div>
      </div>

      <form className="source-upload-form" onSubmit={handleUpload} data-testid="source-upload-form">
        <label className="form-field">
          <span>File type</span>
          <select
            className="text-input"
            value={assetKind}
            onChange={(event) => setAssetKind(event.target.value)}
            disabled={uploading || !jobId}
            data-testid="source-asset-kind"
          >
            <option value="source">Source material</option>
            <option value="template">Presentation template</option>
          </select>
        </label>
        <label className="form-field">
          <span>Choose a file</span>
          <input
            className="text-input"
            type="file"
            onChange={(event) => setFile(event.target.files?.[0] ?? null)}
            disabled={uploading || !jobId}
            data-testid="source-file"
          />
        </label>
        <button
          className="button button-primary"
          type="submit"
          disabled={uploading || !jobId || !file}
          data-testid="source-upload"
        >
          {uploading ? "Uploading…" : "Upload file"}
        </button>
      </form>

      {!jobId ? (
        <p className="state-message" data-testid="source-job-required">Open a presentation job to upload and review sources.</p>
      ) : null}

      {error ? <p className="state-message state-error" role="alert" data-testid="source-review-error">{error}</p> : null}
      {message ? <p className="state-message state-success" role="status" data-testid="source-review-success">{message}</p> : null}

      {asset ? (
        <section className="source-asset-summary" aria-labelledby="source-asset-title" data-testid="source-asset-summary">
          <div className="section-heading">
            <div>
              <h3 id="source-asset-title">Uploaded file</h3>
              <p className="source-filename">{displayValue(asset.filename)}</p>
            </div>
            <span className={`status-label status-${displayValue(asset.validation_status, "unknown")}`} data-testid="source-validation-status">
              {displayValue(asset.validation_status, "Status unavailable")}
            </span>
          </div>
          <dl className="source-asset-details">
            <div><dt>Kind</dt><dd>{displayValue(asset.asset_kind)}</dd></div>
            <div><dt>File type</dt><dd>{displayValue(asset.media_type)}</dd></div>
            <div><dt>Size</dt><dd>{displayValue(asset.file_size_bytes, "—")} bytes</dd></div>
          </dl>
          {asset.validation_report?.errors && Array.isArray(asset.validation_report.errors) && asset.validation_report.errors.length > 0 ? (
            <ul className="source-validation-errors" aria-label="File validation findings" data-testid="source-validation-errors">
              {asset.validation_report.errors.map((item, index) => (
                <li key={`${index}-${displayValue(item, "validation")}`}>{displayValue(item, "Validation issue")}</li>
              ))}
            </ul>
          ) : null}

          {facts.length === 0 ? (
            <p className="state-message" data-testid="source-facts-empty">No extracted facts are available for review.</p>
          ) : (
            <form onSubmit={handleReview} data-testid="source-fact-review-form">
              <div className="source-fact-list" data-testid="source-fact-list">
                {facts.map((fact, index) => (
                  <FactCard
                    key={factIdentifier(fact) || `fact-${index}`}
                    fact={fact}
                    index={index}
                    decision={decisions[factIdentifier(fact)]}
                    onDecisionChange={handleDecisionChange}
                  />
                ))}
              </div>
              <button
                className="button button-primary"
                type="submit"
                disabled={reviewing || !facts.some((fact) => factIdentifier(fact))}
                data-testid="source-review-submit"
              >
                {reviewing ? "Saving decisions…" : "Save fact decisions"}
              </button>
            </form>
          )}
        </section>
      ) : (
        <p className="state-message" data-testid="source-review-empty">No source file has been uploaded for this job yet.</p>
      )}
    </section>
  );
}
