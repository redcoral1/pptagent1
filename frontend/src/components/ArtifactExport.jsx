import { useEffect, useState } from "react";
import { exportArtifact, getArtifactVersions } from "../services/api";

const FORMATS = ["pptx", "pdf"];

export default function ArtifactExport({ jobId }) {
  const [versions, setVersions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState("");
  const [exportingFormat, setExportingFormat] = useState("");
  const [exportError, setExportError] = useState("");
  const [exportMessage, setExportMessage] = useState("");

  useEffect(() => {
    let active = true;

    async function loadVersions() {
      setLoading(true);
      setLoadError("");
      try {
        const response = await getArtifactVersions(jobId);
        if (active) {
          setVersions(Array.isArray(response?.items) ? response.items : []);
        }
      } catch (error) {
        if (active) {
          setLoadError(error?.message || "Could not load presentation versions.");
        }
      } finally {
        if (active) setLoading(false);
      }
    }

    if (jobId) {
      loadVersions();
    } else {
      setVersions([]);
      setLoadError("A presentation job is required to view exports.");
      setLoading(false);
    }

    return () => {
      active = false;
    };
  }, [jobId]);

  const approvedFormats = FORMATS.filter((format) =>
    versions.some((version) => version?.format === format && version?.approval_status === "approved")
  );

  const handleExport = async (format) => {
    setExportingFormat(format);
    setExportError("");
    setExportMessage("");

    try {
      const result = await exportArtifact(jobId, format);
      const objectUrl = URL.createObjectURL(result.blob);
      const link = document.createElement("a");
      link.href = objectUrl;
      link.download = `presentation.${format}`;
      link.setAttribute("data-testid", "artifact-download-link");
      document.body.appendChild(link);
      link.click();
      link.remove();
      URL.revokeObjectURL(objectUrl);
      setExportMessage(`${format.toUpperCase()} download started.`);
    } catch (error) {
      setExportError(error?.message || "The presentation could not be exported.");
    } finally {
      setExportingFormat("");
    }
  };

  return (
    <section className="export-panel" aria-labelledby="artifact-export-title" data-testid="artifact-export">
      <div className="section-heading">
        <div>
          <h2 id="artifact-export-title">Presentation exports</h2>
          <p className="section-description">Download an approved presentation version.</p>
        </div>
      </div>

      {loading ? (
        <p className="state-message" role="status" data-testid="artifact-export-loading">Loading versions…</p>
      ) : loadError ? (
        <p className="state-message state-error" role="alert" data-testid="artifact-export-error">{loadError}</p>
      ) : versions.length === 0 ? (
        <p className="state-message" data-testid="artifact-export-empty">No presentation versions are available yet.</p>
      ) : (
        <>
          <ul className="artifact-version-list" aria-label="Presentation versions" data-testid="artifact-version-list">
            {versions.map((version) => (
              <li className="artifact-version-row" key={version?.id ?? `${version?.format}-${version?.version}`} data-testid="artifact-version-row">
                <div className="artifact-version-details">
                  <strong>Version {version?.version ?? "—"}</strong>
                  <span>{typeof version?.format === "string" ? version.format.toUpperCase() : "Format unavailable"}</span>
                  <span className="artifact-version-summary">{version?.change_summary || "No change summary provided."}</span>
                </div>
                <span className={`status-label status-${version?.approval_status || "unknown"}`}>
                  {version?.approval_status || "Status unavailable"}
                </span>
              </li>
            ))}
          </ul>

          {approvedFormats.length > 0 ? (
            <div className="export-actions" aria-label="Download approved presentation">
              {approvedFormats.map((format) => (
                <button
                  className="button button-primary"
                  type="button"
                  key={format}
                  data-testid={`artifact-export-${format}`}
                  onClick={() => handleExport(format)}
                  disabled={Boolean(exportingFormat)}
                  aria-label={`Download approved ${format.toUpperCase()} presentation`}
                >
                  {exportingFormat === format ? "Preparing download…" : `Download ${format.toUpperCase()}`}
                </button>
              ))}
            </div>
          ) : (
            <p className="state-message" data-testid="artifact-export-not-approved">
              No approved PPTX or PDF version is available to download.
            </p>
          )}
        </>
      )}

      {exportError ? <p className="state-message state-error" role="alert" data-testid="artifact-export-download-error">{exportError}</p> : null}
      {exportMessage ? <p className="state-message state-success" role="status" data-testid="artifact-export-success">{exportMessage}</p> : null}
    </section>
  );
}
