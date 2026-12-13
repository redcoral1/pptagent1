import React, { useEffect, useState } from 'react';
import { fetchTemplateProfile, startTemplateAnalysis } from '../services/api.js';

export default function TemplateReview({ projectId }) {
  const [profile, setProfile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [notice, setNotice] = useState('');

  async function loadProfile() {
    setLoading(true);
    setError('');
    try { setProfile(await fetchTemplateProfile(projectId)); }
    catch (reason) { setError(reason.message || 'Template profile is not available yet.'); }
    finally { setLoading(false); }
  }
  useEffect(() => { loadProfile(); }, [projectId]);

  async function analyze() {
    setError('');
    setNotice('');
    try {
      const result = await startTemplateAnalysis(projectId);
      setNotice(result.message || 'Template analysis started.');
      await loadProfile();
    } catch (reason) { setError(reason.message || 'Template analysis could not start.'); }
  }

  return <section className="panel"><div className="panel-heading"><div><h2>Template profile</h2><p className="muted">Review detected layouts, patterns, and design constraints.</p></div><button className="button button-primary" type="button" onClick={analyze} disabled={loading} data-testid="template-analyze">{loading ? 'Loading…' : 'Analyze template'}</button></div>
    {error && <p className="state-error" role="alert">{error}</p>}{notice && <p className="state-success" role="status">{notice}</p>}
    {loading && <p className="state-message" role="status">Loading template profile…</p>}
    {!loading && profile && <div className="review-grid"><div><h3>Analysis status</h3><p><span className="status-pill">{profile.analysis_status || '—'}</span></p><p>Slide dimensions: {profile.slide_width ?? '—'} × {profile.slide_height ?? '—'}</p></div><div><h3>Layouts</h3>{(profile.layouts || []).length ? <ul className="plain-list">{profile.layouts.map((layout) => <li key={layout.id}>{layout.layout_name || 'Unnamed layout'} <span className="muted">· {layout.placeholders?.length ?? 0} placeholders</span></li>)}</ul> : <p className="muted">No layouts are available yet.</p>}</div><div><h3>Patterns</h3>{(profile.patterns || []).length ? <ul className="plain-list">{profile.patterns.map((pattern) => <li key={pattern.id}><strong>{pattern.pattern_name || 'Pattern'}</strong><span className="muted"> — {pattern.communication_purpose || 'Purpose not provided'}</span></li>)}</ul> : <p className="muted">No patterns are available yet.</p>}</div></div>}
    {!loading && !profile && !error && <p className="muted">Upload a template, then start its analysis.</p>}
  </section>;
}
