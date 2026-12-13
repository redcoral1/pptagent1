import React, { useEffect, useState } from 'react';
import { fetchContent } from '../services/api.js';

export default function ContentInventory({ projectId }) {
  const [query, setQuery] = useState('');
  const [result, setResult] = useState({ items: [], total: 0 });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  async function search(searchText = query) {
    setLoading(true);
    setError('');
    try { setResult(await fetchContent(projectId, { query: searchText, limit: 50, offset: 0 })); }
    catch (reason) { setError(reason.message || 'Content could not be loaded.'); }
    finally { setLoading(false); }
  }
  useEffect(() => { search(''); }, [projectId]);

  function submitSearch(event) { event.preventDefault(); search(query); }
  const rows = Array.isArray(result && result.items) ? result.items : [];
  return <section className="panel"><div className="panel-heading"><div><h2>Extracted content</h2><p className="muted">Search content units and inspect their source locations.</p></div></div>
    <form className="search-form" onSubmit={submitSearch}><label className="visually-hidden" htmlFor="content-search">Search content</label><input id="content-search" className="control" value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search extracted content" data-testid="content-search" /><button className="button button-secondary" type="submit" disabled={loading} data-testid="content-search-submit">Search</button></form>
    {loading && <p className="state-message" role="status">Loading content…</p>}{error && <p className="state-error" role="alert">{error}</p>}
    {!loading && !error && rows.length === 0 && <p className="empty-inline">No matching content has been extracted.</p>}
    {!loading && rows.length > 0 && <div className="table-wrap"><table className="data-table"><thead><tr><th>Source type</th><th>Extracted text</th><th>Topics</th><th>Location</th><th>Evidence status</th></tr></thead><tbody>{rows.map((item) => <tr key={item.id} data-testid="content-row"><td>{item.source_type || '—'}</td><td>{item.extracted_text || Object.values(item.structured_value || {}).join(', ') || '—'}</td><td>{(item.topic_names || []).join(', ') || '—'}</td><td>{Object.values(item.location || {}).filter((value) => value != null).join(' · ') || '—'}</td><td>{item.evidence_status || '—'}</td></tr>)}</tbody></table></div>}
    <p className="field-hint">{Number.isFinite(result.total) ? `${result.total} matching item${result.total === 1 ? '' : 's'}` : ''}</p>
  </section>;
}
