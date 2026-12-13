import React, { useEffect, useState } from 'react';
import { fetchConflicts, saveConflictResolutions } from '../services/api.js';

export default function ConflictReview({ projectId }) {
  const [items, setItems] = useState([]);
  const [choices, setChoices] = useState({});
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState('');
  const [notice, setNotice] = useState('');

  async function load() {
    setLoading(true);
    setError('');
    try {
      const response = await fetchConflicts(projectId);
      setItems(Array.isArray(response && response.items) ? response.items : []);
    } catch (reason) { setError(reason.message || 'Conflicts could not be loaded.'); }
    finally { setLoading(false); }
  }
  useEffect(() => { load(); }, [projectId]);

  function handleResolutionChange(event) {
    const { name, value, type, checked } = event.target;
    setChoices((previous) => ({ ...previous, [name]: type === 'checkbox' ? checked : value }));
  }

  async function saveResolutions(event) {
    event.preventDefault();
    const unresolved = items.filter((item) => item.status !== 'resolved');
    if (!unresolved.length) return;
    setSaving(true);
    setError('');
    setNotice('');
    try {
      const resolutions = unresolved.map((item) => ({ conflict_id: item.id, resolution_type: choices[item.id] || 'precedence_rule', precedence_rule: 'Reviewed by user' }));
      const response = await saveConflictResolutions(projectId, resolutions);
      setItems((previous) => previous.map((item) => (response.items || []).find((updated) => updated.id === item.id) || item));
      setNotice('Conflict resolutions saved.');
    } catch (reason) { setError(reason.message || 'Resolutions could not be saved.'); }
    finally { setSaving(false); }
  }

  return <section className="panel"><div className="panel-heading"><div><h2>Source conflicts</h2><p className="muted">Review differences with their provenance. Conflicts are never resolved silently.</p></div></div>
    {loading && <p className="state-message" role="status">Loading conflicts…</p>}{error && <p className="state-error" role="alert">{error}</p>}{notice && <p className="state-success" role="status">{notice}</p>}
    {!loading && items.length === 0 && !error && <p className="empty-inline">No conflicts are currently recorded.</p>}
    {!loading && items.length > 0 && <form onSubmit={saveResolutions}><div className="conflict-list">{items.map((item) => <article className="conflict-row" key={item.id}><div><div className="item-title">{item.metric || 'Unlabelled metric'} <span className={`severity severity-${item.severity || 'low'}`}>{item.severity || '—'}</span></div><p className="muted">Status: {item.status || '—'} · Evidence units: {(item.content_unit_ids || []).length}</p><p>{Object.values(item.comparison_context || {}).filter((value) => value != null).join(' · ') || 'Comparison context not provided.'}</p></div>{item.status !== 'resolved' && <label className="field compact-field"><span>Resolution approach</span><select className="control" name={item.id} value={choices[item.id] || 'precedence_rule'} onChange={handleResolutionChange}><option value="select_evidence">Select evidence</option><option value="corrected_value">Corrected value</option><option value="precedence_rule">Precedence rule</option></select></label>}</article>)}</div><button className="button button-primary" type="submit" disabled={saving || items.every((item) => item.status === 'resolved')} data-testid="conflict-save">{saving ? 'Saving…' : 'Save resolutions'}</button></form>}
  </section>;
}
