import React, { useEffect, useState } from 'react';
import { Link, useLocation, useNavigate, useParams } from 'react-router-dom';
import { deleteProject, fetchProject } from '../services/api.js';
import FileUpload from '../components/FileUpload.jsx';
import TemplateReview from '../components/TemplateReview.jsx';
import ContentInventory from '../components/ContentInventory.jsx';
import ConflictReview from '../components/ConflictReview.jsx';
import OutlineEditor from '../components/OutlineEditor.jsx';
import LayoutMapping from '../components/LayoutMapping.jsx';
import GenerationStatus from '../components/GenerationStatus.jsx';
import SlidePreview from '../components/SlidePreview.jsx';
import OutputVersions from '../components/OutputVersions.jsx';

const sections = ['Files', 'Template', 'Content', 'Conflicts', 'Outline', 'Layouts', 'Generate', 'Previews', 'Outputs'];

export default function ProjectWorkspace() {
  const { projectId } = useParams();
  const [project, setProject] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [active, setActive] = useState('Files');
  const [message, setMessage] = useState('');
  const location = useLocation();
  const navigate = useNavigate();

  useEffect(() => {
    let alive = true;
    fetchProject(projectId).then((data) => {
      if (alive) setProject(data);
    }).catch((reason) => {
      if (alive) setError(reason.message || 'Project could not be loaded.');
    }).finally(() => {
      if (alive) setLoading(false);
    });
    return () => { alive = false; };
  }, [projectId]);

  async function handleDelete() {
    if (!window.confirm('Mark this project for deletion?')) return;
    setMessage('');
    try {
      const result = await deleteProject(projectId);
      setMessage(result && result.status ? `Project status: ${result.status}` : 'Deletion request accepted.');
      navigate('/');
    } catch (reason) {
      setMessage(reason.message || 'Project could not be deleted.');
    }
  }

  if (loading) return <section className="page"><h1 className="page-title">Project workspace</h1><p className="state-message" role="status">Loading project…</p></section>;
  if (error) return <section className="page"><h1 className="page-title">Project workspace</h1><p className="state-error" role="alert">{error}</p><Link className="text-link" to="/">Back to projects</Link></section>;
  if (!project) return <section className="page"><h1 className="page-title">Project workspace</h1><p className="state-error" role="alert">Project details are unavailable.</p></section>;

  return (
    <section className="page">
      <div className="page-heading"><div><p className="eyebrow">Project workspace</p><h1 className="page-title">Project workspace</h1><p className="page-intro">{project.name || 'Untitled project'} <span className="status-pill">{project.status || '—'}</span></p></div><div className="heading-actions"><Link className="quiet-link" to="/">All projects</Link><button className="button button-danger" type="button" onClick={handleDelete} data-testid="project-delete">Delete project</button></div></div>
      {location.state && location.state.created && <p className="state-success" role="status">Project created. Add the template and source files to begin.</p>}
      {project.last_error && <p className="state-error" role="alert">{project.last_error}</p>}
      {message && <p className="state-message" role="status">{message}</p>}
      <p className="workflow-summary">Current stage: <strong>{project.workflow_stage || '—'}</strong> <span>·</span> Updated {project.updated_at ? new Date(project.updated_at).toLocaleString() : '—'}</p>
      <nav className="section-tabs" aria-label="Project workflow">{sections.map((section) => <button className={active === section ? 'tab-active' : 'tab'} type="button" key={section} aria-current={active === section ? 'page' : undefined} onClick={() => setActive(section)} data-testid={`workflow-${section.toLowerCase()}`}>{section}</button>)}</nav>
      {active === 'Files' && <div className="content-grid"><FileUpload projectId={projectId} role="template" onUploaded={(asset) => setProject((previous) => ({ ...previous, files: [...(previous.files || []), asset] }))} /><FileUpload projectId={projectId} role="source" onUploaded={(assets) => setProject((previous) => ({ ...previous, files: [...(previous.files || []), ...assets] }))} /><section className="panel"><h2>Project files</h2>{(project.files || []).length === 0 ? <p className="muted">No files uploaded yet.</p> : <ul className="file-list">{project.files.map((file) => <li key={file.id}><span>{file.original_name || 'File'}</span><span className="status-pill">{file.processing_status || '—'}</span></li>)}</ul>}</section></div>}
      {active === 'Template' && <TemplateReview projectId={projectId} />}
      {active === 'Content' && <ContentInventory projectId={projectId} />}
      {active === 'Conflicts' && <ConflictReview projectId={projectId} />}
      {active === 'Outline' && <OutlineEditor projectId={projectId} />}
      {active === 'Layouts' && <LayoutMapping projectId={projectId} />}
      {active === 'Generate' && <GenerationStatus projectId={projectId} />}
      {active === 'Previews' && <SlidePreview projectId={projectId} />}
      {active === 'Outputs' && <OutputVersions projectId={projectId} outputs={project.outputs || []} />}
    </section>
  );
}
