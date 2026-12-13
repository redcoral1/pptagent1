import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { fetchProjects } from '../services/api.js';

function displayDate(value) {
  if (!value) return '—';
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? '—' : date.toLocaleString();
}

export default function ProjectList() {
  const [projects, setProjects] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    let active = true;
    fetchProjects()
      .then((result) => {
        if (active) setProjects(Array.isArray(result && result.items) ? result.items : []);
      })
      .catch((reason) => {
        if (active) setError(reason.message || 'Projects could not be loaded.');
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => { active = false; };
  }, []);

  return (
    <section className="page">
      <div className="page-heading">
        <div><p className="eyebrow">Presentation workspace</p><h1 className="page-title">Projects</h1></div>
        <Link className="button button-primary" to="/projects/new" data-testid="project-create">Create project</Link>
      </div>
      {loading && <p className="state-message" role="status">Loading projects…</p>}
      {!loading && error && <div className="state-error" role="alert"><span>{error}</span><button className="button button-secondary" onClick={() => window.location.reload()}>Retry</button></div>}
      {!loading && !error && projects.length === 0 && <div className="empty-state"><h2>No projects yet</h2><p>Create a project to set its brief, upload source material, and build a presentation.</p><Link className="text-link" to="/projects/new">Start a project</Link></div>}
      {!loading && !error && projects.length > 0 && (
        <div className="table-wrap">
          <table className="data-table" data-testid="project-table">
            <thead><tr><th scope="col">Project</th><th scope="col">Workflow stage</th><th scope="col">Status</th><th scope="col">Last updated</th></tr></thead>
            <tbody>{projects.map((project) => (
              <tr key={project.id} data-testid="project-row">
                <td><Link className="table-link" to={`/projects/${project.id}`}>{project.name || 'Untitled project'}</Link></td>
                <td>{project.workflow_stage || '—'}</td><td><span className="status-pill">{project.status || '—'}</span></td><td>{displayDate(project.updated_at)}</td>
              </tr>
            ))}</tbody>
          </table>
        </div>
      )}
    </section>
  );
}
