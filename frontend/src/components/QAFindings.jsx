import React from "react";

export default function QAFindings({ findings = [] }) {
  const safeFindings = Array.isArray(findings) ? findings : [];

  return (
    <section className="card" aria-labelledby="qa-findings-title" data-testid="qa-findings">
      <h2 id="qa-findings-title">Quality findings</h2>
      {safeFindings.length === 0 ? (
        <p className="state-message">No quality findings are available.</p>
      ) : (
        <ul className="finding-list">
          {safeFindings.map((finding, index) => (
            <li className="finding-item" key={finding.id ?? `${finding.severity ?? "finding"}-${index}`} data-testid="qa-finding">
              <strong>{finding.severity ?? "Finding"}</strong>
              <p>{finding.evidence ?? "Evidence not provided."}</p>
              <p><span className="field-label">Suggested action:</span> {finding.suggested_fix ?? "No suggested action provided."}</p>
              {finding.status ? <p><span className="field-label">Status:</span> {finding.status}</p> : null}
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}
