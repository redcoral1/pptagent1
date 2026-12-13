import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { createProject } from '../services/api.js';

const initialForm = {
  name: '', description: '', purpose: '', audience: '', slide_count_min: '10', slide_count_max: '15',
  tone: 'professional', language: 'English', presentation_type: 'Business presentation',
  must_include_topics: '', exclusions: '', appendix_preference: 'optional'
};

export default function ProjectSetup() {
  const [formData, setFormData] = useState(initialForm);
  const [error, setError] = useState('');
  const [fieldError, setFieldError] = useState('');
  const [submitting, setSubmitting] = useState(false);
  const navigate = useNavigate();

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
       ...prev,
       [name]: type === "checkbox" ? checked : value,
    }));
  };

  async function handleSubmit(event) {
    event.preventDefault();
    setError('');
    setFieldError('');
    const min = Number(formData.slide_count_min);
    const max = Number(formData.slide_count_max);
    if (!formData.name.trim()) {
      setFieldError('Enter a project name.');
      return;
    }
    if (!formData.purpose.trim() || !formData.audience.trim() || !formData.presentation_type.trim()) {
      setFieldError('Purpose, audience, and presentation type are required.');
      return;
    }
    if (!Number.isInteger(min) || !Number.isInteger(max) || min < 1 || max < 1 || min > 100 || max > 100 || max < min) {
      setFieldError('Slide counts must be whole numbers from 1 to 100, and the maximum must be at least the minimum.');
      return;
    }
    setSubmitting(true);
    try {
      const created = await createProject({
        name: formData.name.trim(),
        description: formData.description.trim() || null,
        settings: {
          purpose: formData.purpose.trim(), audience: formData.audience.trim(),
          slide_count_min: min, slide_count_max: max, tone: formData.tone.trim(), language: formData.language.trim(),
          presentation_type: formData.presentation_type.trim(),
          must_include_topics: formData.must_include_topics.split(',').map((item) => item.trim()).filter(Boolean),
          exclusions: formData.exclusions.split(',').map((item) => item.trim()).filter(Boolean),
          appendix_preference: formData.appendix_preference
        }
      });
      if (!created || !created.id) throw new Error('The server did not return a project ID.');
      navigate(`/projects/${created.id}`, { state: { created: true } });
    } catch (reason) {
      setError(reason.message || 'Project could not be created. Please try again.');
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <section className="page narrow-page">
      <div className="page-heading"><div><p className="eyebrow">Project setup</p><h1 className="page-title">New project</h1><p className="page-intro">Set the brief and output direction before adding source files.</p></div><Link className="quiet-link" to="/">Back to projects</Link></div>
      {fieldError && <p className="field-error" role="alert">{fieldError}</p>}
      {error && <p className="state-error" role="alert">{error}</p>}
      <form className="form-card" onSubmit={handleSubmit} noValidate data-testid="project-setup-form">
        <div className="form-section"><h2>Project brief</h2>
          <label className="field"><span>Project name <b aria-hidden="true">*</b></span><input className="control" data-testid="project-name" name="name" value={formData.name} onChange={handleChange} maxLength="255" required /></label>
          <label className="field"><span>Description <small>Optional</small></span><textarea className="control" name="description" value={formData.description} onChange={handleChange} maxLength="10000" rows="3" /></label>
          <label className="field"><span>Purpose <b aria-hidden="true">*</b></span><textarea className="control" name="purpose" value={formData.purpose} onChange={handleChange} maxLength="2000" required /></label>
          <label className="field"><span>Audience <b aria-hidden="true">*</b></span><textarea className="control" name="audience" value={formData.audience} onChange={handleChange} maxLength="2000" required /></label>
        </div>
        <div className="form-section"><h2>Presentation settings</h2>
          <div className="field-grid"><label className="field"><span>Minimum slides</span><input className="control" type="number" name="slide_count_min" min="1" max="100" value={formData.slide_count_min} onChange={handleChange} data-testid="slide-count-min" /></label><label className="field"><span>Maximum slides</span><input className="control" type="number" name="slide_count_max" min="1" max="100" value={formData.slide_count_max} onChange={handleChange} data-testid="slide-count-max" /></label></div>
          <p className="field-hint">Default target: 10–15 slides, excluding an optional appendix.</p>
          <div className="field-grid"><label className="field"><span>Tone</span><input className="control" name="tone" value={formData.tone} onChange={handleChange} maxLength="100" /></label><label className="field"><span>Language</span><input className="control" name="language" value={formData.language} onChange={handleChange} maxLength="50" /></label></div>
          <label className="field"><span>Presentation type <b aria-hidden="true">*</b></span><input className="control" name="presentation_type" value={formData.presentation_type} onChange={handleChange} maxLength="100" required /></label>
          <label className="field"><span>Must-include topics <small>Separate with commas</small></span><textarea className="control" name="must_include_topics" value={formData.must_include_topics} onChange={handleChange} rows="2" /></label>
          <label className="field"><span>Exclusions <small>Separate with commas</small></span><textarea className="control" name="exclusions" value={formData.exclusions} onChange={handleChange} rows="2" /></label>
          <label className="field"><span>Appendix</span><select className="control" name="appendix_preference" value={formData.appendix_preference} onChange={handleChange}><option value="optional">Optional</option><option value="include">Include</option><option value="exclude">Exclude</option></select></label>
        </div>
        <div className="form-actions"><button className="button button-primary" type="submit" disabled={submitting} data-testid="project-submit">{submitting ? 'Creating…' : 'Create project'}</button></div>
      </form>
    </section>
  );
}
