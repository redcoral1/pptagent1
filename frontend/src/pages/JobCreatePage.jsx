import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { createJob, uploadSource } from "../services/api";

const INITIAL_FORM = {
  objective: "",
  audience: "",
  topic: "",
  intended_use: "",
  slide_count: "",
  duration_minutes: "",
  tone: "",
  language: "English",
  aspect_ratio: "16:9",
  output_format: "pptx",
  custom_width_inches: "",
  custom_height_inches: ""
};

function validateBrief(formData) {
  const errors = {};
  const requiredFields = [
    ["objective", "Enter the presentation objective."],
    ["audience", "Enter the intended audience."],
    ["topic", "Enter the presentation topic."],
    ["intended_use", "Enter how this presentation will be used."],
    ["tone", "Enter a tone for the presentation."],
    ["language", "Enter the presentation language."]
  ];

  requiredFields.forEach(([field, message]) => {
    if (!String(formData[field] ?? "").trim()) errors[field] = message;
  });

  if (String(formData.objective).length > 4000) errors.objective = "Use 4,000 characters or fewer.";
  if (String(formData.audience).length > 2000) errors.audience = "Use 2,000 characters or fewer.";
  if (String(formData.topic).length > 4000) errors.topic = "Use 4,000 characters or fewer.";
  if (String(formData.intended_use).length > 2000) errors.intended_use = "Use 2,000 characters or fewer.";
  if (String(formData.tone).length > 200) errors.tone = "Use 200 characters or fewer.";
  if (String(formData.language).length < 2 || String(formData.language).length > 50) {
    errors.language = "Language must be between 2 and 50 characters.";
  }

  const slideCount = formData.slide_count === "" ? null : Number(formData.slide_count);
  const duration = formData.duration_minutes === "" ? null : Number(formData.duration_minutes);
  if (slideCount === null && duration === null) {
    errors.slide_count = "Enter a slide count or presentation duration.";
  } else if (slideCount !== null && (!Number.isInteger(slideCount) || slideCount < 1 || slideCount > 200)) {
    errors.slide_count = "Enter a whole number from 1 to 200.";
  }
  if (duration !== null && (!Number.isFinite(duration) || duration < 1 || duration > 240)) {
    errors.duration_minutes = "Enter a duration from 1 to 240 minutes.";
  }

  ["custom_width_inches", "custom_height_inches"].forEach((field) => {
    const value = formData[field];
    if (value !== "" && (!Number.isFinite(Number(value)) || Number(value) < 1 || Number(value) > 60)) {
      errors[field] = "Enter a value from 1 to 60 inches.";
    }
  });

  if (!["16:9", "4:3", "custom"].includes(formData.aspect_ratio)) {
    errors.aspect_ratio = "Choose a supported slide size.";
  }
  if (!["pptx", "pdf"].includes(formData.output_format)) {
    errors.output_format = "Choose PPTX or PDF.";
  }

  return errors;
}

export default function JobCreatePage() {
  const navigate = useNavigate();
  const [formData, setFormData] = useState(INITIAL_FORM);
  const [sourceFiles, setSourceFiles] = useState([]);
  const [templateFile, setTemplateFile] = useState(null);
  const [errors, setErrors] = useState({});
  const [submitError, setSubmitError] = useState("");
  const [uploadMessages, setUploadMessages] = useState([]);
  const [createdJob, setCreatedJob] = useState(null);
  const [submitting, setSubmitting] = useState(false);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
    setErrors((prev) => {
      const { [name]: _omitted, ...rest } = prev;
      return rest;
    });
    setSubmitError("");
    setCreatedJob(null);
  };

  const handleSourceFilesChange = (event) => {
    setSourceFiles(Array.from(event.target.files ?? []));
    setSubmitError("");
    setCreatedJob(null);
  };

  const handleTemplateChange = (event) => {
    setTemplateFile(event.target.files?.[0] ?? null);
    setSubmitError("");
    setCreatedJob(null);
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setSubmitError("");
    setUploadMessages([]);
    setCreatedJob(null);

    const validationErrors = validateBrief(formData);
    setErrors(validationErrors);
    if (Object.keys(validationErrors).length > 0) return;

    const brief = {
      objective: formData.objective.trim(),
      audience: formData.audience.trim(),
      topic: formData.topic.trim(),
      intended_use: formData.intended_use.trim(),
      slide_count: formData.slide_count === "" ? null : Number(formData.slide_count),
      duration_minutes: formData.duration_minutes === "" ? null : Number(formData.duration_minutes),
      tone: formData.tone.trim(),
      language: formData.language.trim(),
      aspect_ratio: formData.aspect_ratio,
      output_format: formData.output_format,
      custom_width_inches: formData.custom_width_inches === "" ? null : Number(formData.custom_width_inches),
      custom_height_inches: formData.custom_height_inches === "" ? null : Number(formData.custom_height_inches)
    };

    setSubmitting(true);
    try {
      const job = await createJob(brief);
      setCreatedJob(job ?? null);
      if (!job?.id) {
        setSubmitError("The job was created, but the response did not include a presentation identifier.");
        return;
      }

      const filesToUpload = [
        ...sourceFiles.map((file) => ({ file, kind: "source" })),
        ...(templateFile ? [{ file: templateFile, kind: "template" }] : [])
      ];
      const failedUploads = [];

      for (const item of filesToUpload) {
        try {
          await uploadSource(job.id, item.file, item.kind);
        } catch (uploadError) {
          failedUploads.push(`${item.file.name}: ${uploadError?.message || "Upload failed."}`);
        }
      }

      setUploadMessages(failedUploads);
    } catch (error) {
      setSubmitError(error?.message || "The presentation could not be created. Please try again.");
    } finally {
      setSubmitting(false);
    }
  };

  const handleOpenJob = () => {
    if (createdJob?.id) navigate(`/jobs/${encodeURIComponent(createdJob.id)}`);
  };

  return (
    <main className="page-shell">
      <header className="page-header">
        <div>
          <p className="eyebrow">New presentation</p>
          <h1 className="page-title">Create presentation</h1>
          <p className="page-intro">Describe the outcome you need. The brief and any selected files will be attached to your presentation job.</p>
        </div>
      </header>

      {createdJob?.id ? (
        <section className="state-panel state-panel-success" aria-labelledby="job-created-title" data-testid="job-created">
          <div className="section-heading">
            <div>
              <h2 id="job-created-title">Presentation created</h2>
              <p className="section-description">Your brief is saved and the job is ready to continue.</p>
            </div>
            <span className="status-label" data-testid="created-job-status">{createdJob.status ?? "Status unavailable"}</span>
          </div>
          <dl className="job-created-details">
            <div>
              <dt>Presentation ID</dt>
              <dd data-testid="created-job-id">{createdJob.id}</dd>
            </div>
            <div>
              <dt>Current stage</dt>
              <dd>{createdJob.current_stage ?? "—"}</dd>
            </div>
          </dl>
          {uploadMessages.length > 0 ? (
            <div className="upload-outcome" role="alert" data-testid="optional-upload-errors">
              <p>Presentation created, but these optional files could not be uploaded:</p>
              <ul>{uploadMessages.map((message, index) => <li key={`${index}-${message}`}>{message}</li>)}</ul>
            </div>
          ) : null}
          <button className="button button-primary" type="button" onClick={handleOpenJob} data-testid="open-created-job">
            Open presentation
          </button>
        </section>
      ) : null}

      <form className="job-create-form" onSubmit={handleSubmit} noValidate data-testid="job-create-form">
        <section className="form-section" aria-labelledby="brief-details-title">
          <div className="section-heading">
            <div>
              <h2 id="brief-details-title">Presentation brief</h2>
              <p className="section-description">Be specific about the audience, purpose, and message. Required fields are marked.</p>
            </div>
          </div>

          <div className="form-grid">
            <label className="form-field form-field-wide">
              <span>Objective <span className="required-mark">Required</span></span>
              <textarea className="text-input" name="objective" value={formData.objective} onChange={handleChange} maxLength={4000} required aria-invalid={Boolean(errors.objective)} aria-describedby={errors.objective ? "objective-error" : undefined} data-testid="brief-objective" />
              {errors.objective ? <span className="field-error" id="objective-error" role="alert">{errors.objective}</span> : null}
            </label>
            <label className="form-field">
              <span>Audience <span className="required-mark">Required</span></span>
              <textarea className="text-input" name="audience" value={formData.audience} onChange={handleChange} maxLength={2000} required aria-invalid={Boolean(errors.audience)} aria-describedby={errors.audience ? "audience-error" : undefined} data-testid="brief-audience" />
              {errors.audience ? <span className="field-error" id="audience-error" role="alert">{errors.audience}</span> : null}
            </label>
            <label className="form-field">
              <span>Topic <span className="required-mark">Required</span></span>
              <textarea className="text-input" name="topic" value={formData.topic} onChange={handleChange} maxLength={4000} required aria-invalid={Boolean(errors.topic)} aria-describedby={errors.topic ? "topic-error" : undefined} data-testid="brief-topic" />
              {errors.topic ? <span className="field-error" id="topic-error" role="alert">{errors.topic}</span> : null}
            </label>
            <label className="form-field form-field-wide">
              <span>Intended use <span className="required-mark">Required</span></span>
              <textarea className="text-input" name="intended_use" value={formData.intended_use} onChange={handleChange} maxLength={2000} required aria-invalid={Boolean(errors.intended_use)} aria-describedby={errors.intended_use ? "intended-use-error" : undefined} data-testid="brief-intended-use" />
              {errors.intended_use ? <span className="field-error" id="intended-use-error" role="alert">{errors.intended_use}</span> : null}
            </label>
          </div>
        </section>

        <section className="form-section" aria-labelledby="constraints-title">
          <div className="section-heading">
            <div>
              <h2 id="constraints-title">Presentation constraints</h2>
              <p className="section-description">Set at least a slide count or a presentation duration.</p>
            </div>
          </div>
          <div className="form-grid form-grid-compact">
            <label className="form-field">
              <span>Slide count</span>
              <input className="text-input" type="number" name="slide_count" value={formData.slide_count} onChange={handleChange} min="1" max="200" step="1" aria-invalid={Boolean(errors.slide_count)} aria-describedby={errors.slide_count ? "slide-count-error" : undefined} data-testid="brief-slide-count" />
              {errors.slide_count ? <span className="field-error" id="slide-count-error" role="alert">{errors.slide_count}</span> : null}
            </label>
            <label className="form-field">
              <span>Duration (minutes)</span>
              <input className="text-input" type="number" name="duration_minutes" value={formData.duration_minutes} onChange={handleChange} min="1" max="240" step="any" aria-invalid={Boolean(errors.duration_minutes)} aria-describedby={errors.duration_minutes ? "duration-error" : undefined} data-testid="brief-duration" />
              {errors.duration_minutes ? <span className="field-error" id="duration-error" role="alert">{errors.duration_minutes}</span> : null}
            </label>
            <label className="form-field">
              <span>Tone <span className="required-mark">Required</span></span>
              <input className="text-input" type="text" name="tone" value={formData.tone} onChange={handleChange} maxLength={200} required aria-invalid={Boolean(errors.tone)} aria-describedby={errors.tone ? "tone-error" : undefined} data-testid="brief-tone" />
              {errors.tone ? <span className="field-error" id="tone-error" role="alert">{errors.tone}</span> : null}
            </label>
            <label className="form-field">
              <span>Language <span className="required-mark">Required</span></span>
              <input className="text-input" type="text" name="language" value={formData.language} onChange={handleChange} minLength={2} maxLength={50} required aria-invalid={Boolean(errors.language)} aria-describedby={errors.language ? "language-error" : undefined} data-testid="brief-language" />
              {errors.language ? <span className="field-error" id="language-error" role="alert">{errors.language}</span> : null}
            </label>
            <label className="form-field">
              <span>Slide size</span>
              <select className="text-input" name="aspect_ratio" value={formData.aspect_ratio} onChange={handleChange} data-testid="brief-aspect-ratio">
                <option value="16:9">Widescreen · 16:9</option>
                <option value="4:3">Standard · 4:3</option>
                <option value="custom">Custom dimensions</option>
              </select>
              {errors.aspect_ratio ? <span className="field-error" role="alert">{errors.aspect_ratio}</span> : null}
            </label>
            <label className="form-field">
              <span>Output format</span>
              <select className="text-input" name="output_format" value={formData.output_format} onChange={handleChange} data-testid="brief-output-format">
                <option value="pptx">PowerPoint (PPTX)</option>
                <option value="pdf">PDF</option>
              </select>
              {errors.output_format ? <span className="field-error" role="alert">{errors.output_format}</span> : null}
            </label>
            {formData.aspect_ratio === "custom" ? (
              <>
                <label className="form-field">
                  <span>Custom width (inches)</span>
                  <input className="text-input" type="number" name="custom_width_inches" value={formData.custom_width_inches} onChange={handleChange} min="1" max="60" step="any" aria-invalid={Boolean(errors.custom_width_inches)} aria-describedby={errors.custom_width_inches ? "custom-width-error" : undefined} data-testid="brief-custom-width" />
                  {errors.custom_width_inches ? <span className="field-error" id="custom-width-error" role="alert">{errors.custom_width_inches}</span> : null}
                </label>
                <label className="form-field">
                  <span>Custom height (inches)</span>
                  <input className="text-input" type="number" name="custom_height_inches" value={formData.custom_height_inches} onChange={handleChange} min="1" max="60" step="any" aria-invalid={Boolean(errors.custom_height_inches)} aria-describedby={errors.custom_height_inches ? "custom-height-error" : undefined} data-testid="brief-custom-height" />
                  {errors.custom_height_inches ? <span className="field-error" id="custom-height-error" role="alert">{errors.custom_height_inches}</span> : null}
                </label>
              </>
            ) : null}
          </div>
        </section>

        <section className="form-section" aria-labelledby="optional-files-title">
          <div className="section-heading">
            <div>
              <h2 id="optional-files-title">Optional files</h2>
              <p className="section-description">Source material and a presentation template are uploaded to this job after it is created.</p>
            </div>
          </div>
          <div className="form-grid">
            <label className="form-field">
              <span>Source material</span>
              <input className="text-input" type="file" multiple onChange={handleSourceFilesChange} disabled={submitting} data-testid="brief-source-files" />
              <span className="field-hint">{sourceFiles.length ? `${sourceFiles.length} file(s) selected` : "No source files selected."}</span>
            </label>
            <label className="form-field">
              <span>Presentation template</span>
              <input className="text-input" type="file" onChange={handleTemplateChange} disabled={submitting} data-testid="brief-template-file" />
              <span className="field-hint">{templateFile?.name ?? "No template selected."}</span>
            </label>
          </div>
        </section>

        {submitError ? <p className="state-message state-error" role="alert" data-testid="job-create-error">{submitError}</p> : null}
        {Object.keys(errors).length > 0 ? <p className="state-message state-error" role="status" data-testid="job-create-validation-summary">Review the highlighted fields before creating your presentation.</p> : null}
        <div className="form-actions">
          <button className="button button-primary" type="submit" disabled={submitting} data-testid="job-create-submit">
            {submitting ? "Creating presentation…" : "Create presentation"}
          </button>
        </div>
      </form>
    </main>
  );
}
