import React, { useState } from 'react';
import { uploadSources, uploadTemplate } from '../services/api.js';

export default function FileUpload({ projectId, role, onUploaded }) {
  const isTemplate = role === 'template';
  const [selectedFiles, setSelectedFiles] = useState([]);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const [notice, setNotice] = useState('');

  function handleFilesChange(event) {
    const incoming = Array.from(event.target.files || []);
    setError('');
    setNotice('');
    if (!incoming.length) {
      setSelectedFiles([]);
      setError('Choose a file before uploading.');
      return;
    }
    const supported = incoming.filter((file) => {
      const name = (file.name || '').toLowerCase();
      return isTemplate ? name.endsWith('.pptx') : name.endsWith('.pptx') || name.endsWith('.docx');
    });
    if (supported.length !== incoming.length) {
      setSelectedFiles([]);
      setError(isTemplate ? 'Template must be a .pptx file.' : 'Sources must be .pptx or .docx files.');
      return;
    }
    setSelectedFiles(supported);
  }

  async function handleUpload(event) {
    event.preventDefault();
    setError('');
    setNotice('');
    if (!selectedFiles.length) {
      setError('Choose a supported file before uploading.');
      return;
    }
    setBusy(true);
    try {
      const result = isTemplate ? await uploadTemplate(projectId, selectedFiles[0]) : await uploadSources(projectId, selectedFiles);
      const assets = isTemplate ? [result] : (Array.isArray(result && result.items) ? result.items : []);
      if (!assets.length) throw new Error('The server did not return uploaded file details.');
      onUploaded(assets.length === 1 && isTemplate ? assets[0] : assets);
      setNotice(`${assets.length} file${assets.length === 1 ? '' : 's'} uploaded. Processing status is shown below.`);
      setSelectedFiles([]);
      event.currentTarget.reset();
    } catch (reason) {
      setError(reason.message || 'Upload failed. Check the file and try again.');
    } finally {
      setBusy(false);
    }
  }

  return (
    <section className="panel upload-panel">
      <h2>{isTemplate ? 'PowerPoint template' : 'Source files'}</h2>
      <p className="muted">{isTemplate ? 'Upload one .pptx file. The template guides the deck structure and visual style.' : 'Upload one or more .pptx or .docx files containing source material.'}</p>
      <form onSubmit={handleUpload} data-testid={isTemplate ? 'template-upload-form' : 'sources-upload-form'}>
        <label className="field"><span>{isTemplate ? 'Template file' : 'Source files'}</span><input className="control file-control" type="file" accept={isTemplate ? '.pptx' : '.pptx,.docx'} multiple={!isTemplate} onChange={handleFilesChange} data-testid={isTemplate ? 'template-file' : 'source-files'} /></label>
        {selectedFiles.length > 0 && <ul className="selected-files">{selectedFiles.map((file) => <li key={`${file.name}-${file.size}`}>{file.name} <span>{Math.ceil(file.size / 1024)} KB</span></li>)}</ul>}
        {error && <p className="field-error" role="alert">{error}</p>}{notice && <p className="state-success" role="status">{notice}</p>}
        <button className="button button-primary" type="submit" disabled={busy || selectedFiles.length === 0} data-testid={isTemplate ? 'template-upload' : 'sources-upload'}>{busy ? 'Uploading…' : 'Upload files'}</button>
      </form>
      <p className="field-hint">File size, duplicate, integrity, and readability checks are confirmed by the server.</p>
    </section>
  );
}
