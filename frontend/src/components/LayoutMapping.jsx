import React, { useEffect, useState } from 'react';
import { fetchMappings, fetchTemplateProfile, saveMappings } from '../services/api.js';

export default function LayoutMapping({ projectId }) {
  const [mappings, setMappings] = useState([]);
  const [layouts, setLayouts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState('');
  const [notice, setNotice] = useState('');

  async function load() {
    setLoading(true); setError('');
    try {
      const responses = await Promise.all([fetchMappings(projectId), fetchTemplateProfile(projectId)]);
      setMappings(Array.isArray(responses[0] && responses[0].items) ? responses[0].items : []);
      setLayouts(Array.isArray(responses[1] && responses[1].layouts) ? responses[1].layouts : []);
    } catch (reason) { setError(reason.message || 'Layout mapping data could not be loaded.'); }
    finally { setLoading(false); }
  }
  useEffect(() => { load(); }, [projectId]);

  function handleLayoutChange(event) {
    const { name, value, type, checked } = event.target;
    setMappings((previous) => previous.map((item) => item.plan_item_id === name ? { ...item, layout_id: type === 'checkbox' ? checked : value } : item));
  }

  async function save() {
    setSaving(true); setError(''); setNotice('');
    try {
      const result = await saveMappings(projectId, mappings.map((item) => ({ plan_item_id: item.plan_item_id, layout_id: item.layout_id, pattern_id: item.pattern_id || null })));
      setMappings(Array.isArray(result && result.items) ? result.items : []);
      setNotice('Layout choices saved.');
    } catch (reason) { setError(reason.message || 'Layout choices could not be saved.'); }
    finally { setSaving(false); }
  }

  return <section className="panel"><div className="panel-heading"><div><h2>Slide layout mapping</h2><p className="muted">Choose an available template layout for each planned slide.</p></div><button className="button button-primary" type="button" onClick={save} disabled={saving || loading || mappings.length === 0} data-testid="mapping-save">{saving ? 'Saving…' : 'Save mappings'}</button></div>
    {loading && <p className="state-message" role="status">Loading mappings…</p>}{error && <p className="state-error" role="alert">{error}</p>}{notice && <p className="state-success" role="status">{notice}</p>}
    {!loading && mappings.length === 0 && <p className="empty-inline">No planned slide mappings are available yet. Create an outline and analyze a template first.</p>}
    {!loading && mappings.length > 0 && <div className="mapping-list">{mappings.map((mapping) => <label className="mapping-row" key={mapping.id || mapping.plan_item_id}><span>Planned slide <code>{mapping.plan_item_id}</code></span><select className="control" name={mapping.plan_item_id} value={mapping.layout_id || ''} onChange={handleLayoutChange}><option value="" disabled>Select a layout</option>{layouts.map((layout) => <option key={layout.id} value={layout.id}>{layout.layout_name || `Layout ${layout.layout_index}`}</option>)}</select><span className="muted">{mapping.warning || mapping.rationale || ''}</span></label>)}</div>}
  </section>;
}
