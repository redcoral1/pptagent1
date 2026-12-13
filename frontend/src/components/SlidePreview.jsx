import React, { useEffect, useState } from 'react';
import { fetchRuns, fetchSlides, regenerateSlide } from '../services/api.js';

export default function SlidePreview({ projectId }) {
  const [runs, setRuns] = useState([]);
  const [runId, setRunId] = useState('');
  const [slides, setSlides] = useState([]);
  const [instruction, setInstruction] = useState('');
  const [includeDependents, setIncludeDependents] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [notice, setNotice] = useState('');
  const [busyId, setBusyId] = useState('');

  async function loadRuns() {
    setLoading(true); setError('');
    try {
      const result = await fetchRuns(projectId);
      const availableRuns = Array.isArray(result && result.items) ? result.items : [];
      setRuns(availableRuns);
      if (availableRuns.length) setRunId(availableRuns[0].id || '');
    } catch (reason) { setError(reason.message || 'Runs could not be loaded.'); }
    finally { setLoading(false); }
  }
  useEffect(() => { loadRuns(); }, [projectId]);
  useEffect(() => {
    let active = true;
    if (!runId) { setSlides([]); return () => { active = false; }; }
    setLoading(true);
    fetchSlides(projectId, runId).then((result) => { if (active) setSlides(Array.isArray(result && result.items) ? result.items : []); })
      .catch((reason) => { if (active) setError(reason.message || 'Slides could not be loaded.'); })
      .finally(() => { if (active) setLoading(false); });
    return () => { active = false; };
  }, [projectId, runId]);

  async function regenerate(slideId) {
    setBusyId(slideId); setError(''); setNotice('');
    try {
      const result = await regenerateSlide(projectId, slideId, { update_dependent_slides: includeDependents, change_instruction: instruction.trim() || undefined });
      setNotice(`Regeneration accepted${result && result.id ? ` · run ${result.id}` : ''}.`);
      await loadRuns();
    } catch (reason) { setError(reason.message || 'Slide regeneration could not start.'); }
    finally { setBusyId(''); }
  }

  return <section className="panel"><div className="panel-heading"><div><h2>Slide previews</h2><p className="muted">Inspect generated slide records and request a selected-slide regeneration.</p></div></div>
    {error && <p className="state-error" role="alert">{error}</p>}{notice && <p className="state-success" role="status">{notice}</p>}
    {runs.length > 0 && <div className="preview-controls"><label className="field"><span>Generation run</span><select className="control" value={runId} onChange={(event) => setRunId(event.target.value)} data-testid="preview-run-select">{runs.map((run) => <option key={run.id} value={run.id}>{run.stage || 'Run'} · {run.status || '—'} · {run.id}</option>)}</select></label><label className="field"><span>Change instruction</span><input className="control" value={instruction} maxLength="4000" onChange={(event) => setInstruction(event.target.value)} data-testid="regeneration-instruction" /></label><label className="checkbox-field"><input type="checkbox" checked={includeDependents} onChange={(event) => setIncludeDependents(event.target.checked)} /> Update dependent slides</label></div>}
    {loading && <p className="state-message" role="status">Loading slide previews…</p>}{!loading && !runs.length && <p className="empty-inline">No generation runs are available to preview.</p>}{!loading && runs.length > 0 && slides.length === 0 && <p className="empty-inline">This run has no slide previews yet.</p>}
    {!loading && slides.length > 0 && <div className="slide-list">{slides.map((slide) => <article className="slide-card" key={slide.id} data-testid="slide-preview"><div><p className="eyebrow">Slide {slide.sequence ?? '—'}</p><h3>{slide.title || 'Untitled slide'}</h3><p className="muted">{slide.status || '—'}</p></div><button className="button button-secondary" type="button" onClick={() => regenerate(slide.id)} disabled={Boolean(busyId)} data-testid="slide-regenerate">{busyId === slide.id ? 'Starting…' : 'Regenerate slide'}</button></article>)}</div>}
  </section>;
}
