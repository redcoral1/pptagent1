import React, { useState } from 'react';
import { downloadOutput } from '../services/api.js';

export default function OutputVersions({ projectId, outputs }) {
  const [error, setError] = useState('');
  const [downloading, setDownloading] = useState('');
  const [notice, setNotice] = useState('');

  async function download(output) {
    setDownloading(output.id); setError(''); setNotice('');
    try {
      const blob = await downloadOutput(projectId, output.id);
      const url = URL.createObjectURL(blob);
      const anchor = document.createElement('a');
      anchor.href = url;
      anchor.download = `${output.artifact_type || 'output'}_v${output.version_number ?? '1'}`;
      document.body.appendChild(anchor);
      anchor.click();
      anchor.remove();
      URL.revokeObjectURL(url);
      setNotice('Download started.');
    } catch (reason) { setError(reason.message || 'Output is not available for download.'); }
    finally { setDownloading(''); }
  }

  return <section className="panel"><div className="panel-heading"><div><h2>Output versions</h2><p className="muted">Only server-approved ready artifacts can be downloaded.</p></div></div>
    {error && <p className="state-error" role="alert">{error}</p>}{notice && <p className="state-success" role="status">{notice}</p>}
    {!outputs.length && <p className="empty-inline">No output artifacts are available yet.</p>}
    {outputs.length > 0 && <div className="table-wrap"><table className="data-table"><thead><tr><th>Artifact</th><th>Version</th><th>Readiness</th><th>Created</th><th>Action</th></tr></thead><tbody>{outputs.map((output) => <tr key={output.id} data-testid="output-row"><td>{output.artifact_type || 'Artifact'}</td><td>{output.version_number ?? '—'}</td><td><span className="status-pill">{output.readiness || '—'}</span></td><td>{output.created_at ? new Date(output.created_at).toLocaleString() : '—'}</td><td><button className="button button-secondary" type="button" onClick={() => download(output)} disabled={output.readiness !== 'ready' || Boolean(downloading)} aria-label={`Download ${output.artifact_type || 'artifact'} version ${output.version_number ?? ''}`} data-testid="output-download">{downloading === output.id ? 'Preparing…' : 'Download'}</button></td></tr>)}</tbody></table></div>}
  </section>;
}
