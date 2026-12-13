import React, { useEffect, useState } from 'react';
import { fetchRuns, startClassification, startExtraction, startGeneration } from '../services/api.js';

export default function GenerationStatus({ projectId }) {
  const [runs, setRuns] = useState([]);
  const [loading, setLoading] = useState(true);
  const [busyAction, setBusyAction] = useState('');
  const [error, setError] = useState('');
  const [notice, setNotice] = useState('');

  async function refreshRuns() {
    setLoading(true); setError('');
    try {
      const result = await fetchRuns(projectId);
      setRuns(Array.isArray(result && result.items) ? result.items : []);
    } catch (reason) { setError(reason.message || 'Workflow runs could not be loaded.'); }
    finally { setLoading(false); }
  }
  useEffect(() => { refreshRuns(); }, [projectId]);

  async function runAction(action) {
    setBusyAction(action); setError(''); setNotice('');
    try {
      const actionCalls = { extraction: startExtraction, classification: startClassification, generation: startGeneration };
      const result = await actionCalls[action](projectId);
      setNotice(`${action[0].toUpperCase()}${action.slice(1)} accepted${result && result.status ? ` · ${result.status}` : ''}.`);
      await refreshRuns();
    } catch (reason) { setError(reason.message || `${action} could not start.`); }
    finally { setBusyAction(''); }
  }

  return <section className="panel"><div className="panel-heading"><div><h2>Workflow and generation</h2><p className="muted">Start processing stages and monitor retained generation runs.</p></div></div>
    {error && <p className="state-error" role="alert">{error}</p>}{notice && <p className="state-success" role="status">{notice}</p>}
    <div className="action-row"><button className="button button-secondary" type="button" onClick={() => runAction('extraction')} disabled={Boolean(busyAction)} data-testid="start-extraction">{busyAction === 'extraction' ? 'Starting…' : 'Start extraction'}</button><button className="button button-secondary" type="button" onClick={() => runAction('classification')} disabled={Boolean(busyAction)} data-testid="start-classification">{busyAction === 'classification' ? 'Starting…' : 'Classify content'}</button><button className="button button-primary" type="button" onClick={() => runAction('generation')} disabled={Boolean(busyAction)} data-testid="start-generation">{busyAction === 'generation' ? 'Starting…' : 'Generate presentation'}</button></div>
    <p className="field-hint">Generation requires an explicitly approved outline, resolved material conflicts, and required layout mappings.</p>
    {loading && <p className="state-message" role="status">Loading runs…</p>}{!loading && runs.length === 0 && <p className="empty-inline">No generation runs yet.</p>}
    {!loading && runs.length > 0 && <div className="table-wrap"><table className="data-table"><thead><tr><th>Run</th><th>Stage</th><th>Status</th><th>Attempts</th><th>Created</th></tr></thead><tbody>{runs.map((run) => <tr key={run.id} data-testid="run-row"><td>{run.id || '—'}</td><td>{run.stage || '—'}</td><td>{run.status || '—'}</td><td>{run.attempt_count ?? '—'}</td><td>{run.created_at ? new Date(run.created_at).toLocaleString() : '—'}</td></tr>)}</tbody></table></div>}
  </section>;
}
