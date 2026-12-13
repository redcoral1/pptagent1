import React, { useState } from 'react';
import { createPlan, savePlan } from '../services/api.js';

function newItem(sequence) {
  return { id: crypto.randomUUID(), sequence, title: '', audience_takeaway: '', supporting_points: [], evidence_unit_ids: [], visual_type: 'text', proposed_pattern_id: null, speaker_notes: null, requires_user_input: true };
}

export default function OutlineEditor({ projectId }) {
  const [items, setItems] = useState([]);
  const [plan, setPlan] = useState(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const [notice, setNotice] = useState('');

  async function startDraft() {
    setBusy(true); setError(''); setNotice('');
    try { setPlan(await createPlan(projectId)); setItems([]); setNotice('Draft outline created. Add and edit slides below.'); }
    catch (reason) { setError(reason.message || 'A draft outline could not be created.'); }
    finally { setBusy(false); }
  }

  function handleItemChange(event) {
    const { name, value, type, checked } = event.target;
    const itemId = event.target.dataset.itemId;
    setItems((previous) => previous.map((item) => item.id === itemId ? { ...item, [name]: type === 'checkbox' ? checked : value } : item));
  }

  function addItem() { setItems((previous) => [...previous, newItem(previous.length + 1)]); }
  function removeItem(itemId) { setItems((previous) => previous.filter((item) => item.id !== itemId).map((item, index) => ({ ...item, sequence: index + 1 }))); }
  function moveItem(index, direction) {
    setItems((previous) => {
      const nextIndex = index + direction;
      if (nextIndex < 0 || nextIndex >= previous.length) return previous;
      const reordered = [...previous];
      [reordered[index], reordered[nextIndex]] = [reordered[nextIndex], reordered[index]];
      return reordered.map((item, itemIndex) => ({ ...item, sequence: itemIndex + 1 }));
    });
  }

  async function persist(approved) {
    setError(''); setNotice('');
    if (!plan) { setError('Create a draft outline before saving.'); return; }
    if (items.some((item) => !item.title.trim() || !item.audience_takeaway.trim())) { setError('Every slide needs a title and audience takeaway.'); return; }
    setBusy(true);
    try {
      const saved = await savePlan(projectId, items.map((item, index) => ({ ...item, sequence: index + 1, supporting_points: Array.isArray(item.supporting_points) ? item.supporting_points : item.supporting_points.split('\n').map((point) => point.trim()).filter(Boolean) })), approved);
      setPlan(saved);
      setItems(Array.isArray(saved.items) ? saved.items.map((item) => ({ ...item, supporting_points: Array.isArray(item.supporting_points) ? item.supporting_points.join('\n') : '' })) : items);
      setNotice(approved ? 'Outline saved and approved.' : 'Outline saved as a draft.');
    } catch (reason) { setError(reason.message || 'Outline could not be saved.'); }
    finally { setBusy(false); }
  }

  return <section className="panel"><div className="panel-heading"><div><h2>Slide outline</h2><p className="muted">Edit the story, order, and evidence requirements. Approval is an explicit step before generation.</p></div>{!plan && <button className="button button-primary" type="button" onClick={startDraft} disabled={busy} data-testid="outline-create">{busy ? 'Creating…' : 'Create draft outline'}</button>}</div>
    {error && <p className="state-error" role="alert">{error}</p>}{notice && <p className="state-success" role="status">{notice}</p>}
    {plan && <><p className="field-hint">Plan version {plan.version ?? '—'} · {plan.status || 'draft'}</p><div className="outline-list">{items.map((item, index) => <article className="outline-item" key={item.id} data-testid="outline-item"><div className="outline-item-heading"><strong>Slide {index + 1}</strong><div className="inline-actions"><button className="icon-button" type="button" aria-label={`Move slide ${index + 1} up`} onClick={() => moveItem(index, -1)} disabled={index === 0}>↑</button><button className="icon-button" type="button" aria-label={`Move slide ${index + 1} down`} onClick={() => moveItem(index, 1)} disabled={index === items.length - 1}>↓</button><button className="icon-button danger-text" type="button" aria-label={`Remove slide ${index + 1}`} onClick={() => removeItem(item.id)}>×</button></div></div>
      <label className="field"><span>Slide title</span><input className="control" name="title" data-item-id={item.id} value={item.title} onChange={handleItemChange} maxLength="255" /></label>
      <label className="field"><span>Audience takeaway</span><textarea className="control" name="audience_takeaway" data-item-id={item.id} value={item.audience_takeaway} onChange={handleItemChange} maxLength="4000" rows="2" /></label>
      <label className="field"><span>Supporting points <small>One per line</small></span><textarea className="control" name="supporting_points" data-item-id={item.id} value={Array.isArray(item.supporting_points) ? item.supporting_points.join('\n') : item.supporting_points} onChange={handleItemChange} rows="2" /></label>
      <div className="field-grid"><label className="field"><span>Visual type</span><input className="control" name="visual_type" data-item-id={item.id} value={item.visual_type || ''} onChange={handleItemChange} maxLength="100" /></label><label className="checkbox-field"><input type="checkbox" name="requires_user_input" data-item-id={item.id} checked={Boolean(item.requires_user_input)} onChange={handleItemChange} /> Requires user input / evidence</label></div>
    </article>)}</div><div className="outline-actions"><button className="button button-secondary" type="button" onClick={addItem} data-testid="outline-add">Add slide</button><button className="button button-secondary" type="button" onClick={() => persist(false)} disabled={busy} data-testid="outline-save">Save draft</button><button className="button button-primary" type="button" onClick={() => persist(true)} disabled={busy || items.length === 0} data-testid="outline-approve">{busy ? 'Saving…' : 'Save and approve'}</button></div></>}
    {!plan && <p className="muted">Create a draft outline to begin editing. Generated facts must be grounded in supplied project sources.</p>}
  </section>;
}
