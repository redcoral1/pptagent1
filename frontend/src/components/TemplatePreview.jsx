function displayValue(value, fallback = "Not provided") {
  if (value === null || value === undefined || value === "") return fallback;
  if (["string", "number", "boolean"].includes(typeof value)) return String(value);
  return fallback;
}

function ProfileDetails({ title, values }) {
  if (!values || typeof values !== "object" || Array.isArray(values)) return null;
  const entries = Object.entries(values).filter(([, value]) =>
    value === null || ["string", "number", "boolean"].includes(typeof value)
  );
  if (entries.length === 0) return null;

  return (
    <div className="template-profile-group">
      <h3>{title}</h3>
      <dl className="template-profile-details">
        {entries.map(([label, value]) => (
          <div key={label}>
            <dt>{label.replaceAll("_", " ")}</dt>
            <dd>{displayValue(value)}</dd>
          </div>
        ))}
      </dl>
    </div>
  );
}

export default function TemplatePreview({ profile, loading = false, error = "" }) {
  return (
    <section className="template-preview" aria-labelledby="template-preview-title" data-testid="template-preview">
      <div className="section-heading">
        <div>
          <h2 id="template-preview-title">Template profile</h2>
          <p className="section-description">Review the detected design profile before using it for your presentation.</p>
        </div>
      </div>

      {loading ? (
        <p className="state-message" role="status" data-testid="template-preview-loading">Analyzing template…</p>
      ) : error ? (
        <p className="state-message state-error" role="alert" data-testid="template-preview-error">{error}</p>
      ) : !profile ? (
        <p className="state-message" data-testid="template-preview-empty">Upload and analyze a presentation template to see its profile.</p>
      ) : (
        <div className="template-profile" data-testid="template-profile">
          <dl className="template-profile-meta">
            <div><dt>Profile version</dt><dd>{displayValue(profile.profile_version)}</dd></div>
            <div><dt>Confirmation status</dt><dd>{displayValue(profile.confirmation_status)}</dd></div>
          </dl>
          <ProfileDetails title="Slide dimensions" values={profile.profile_data?.dimensions} />
          <ProfileDetails title="Typography" values={profile.profile_data?.fonts} />
          <ProfileDetails title="Theme colours" values={profile.profile_data?.colors} />
          <p className="state-message" data-testid="template-confirmation-unavailable">
            This API provides a detected profile but does not provide an operation to confirm or reject it.
          </p>
        </div>
      )}
    </section>
  );
}
