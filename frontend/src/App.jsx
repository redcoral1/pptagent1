import React from 'react';
import { Link, Route, Routes } from 'react-router-dom';
import ProjectList from './pages/ProjectList.jsx';
import ProjectSetup from './pages/ProjectSetup.jsx';
import ProjectWorkspace from './pages/ProjectWorkspace.jsx';

function Brand() {
  return (
    <Link className="brand" to="/" aria-label="PPTAgent1 home">
      <svg className="brand-mark" viewBox="0 0 28 28" role="img" aria-label="">
        <rect x="2" y="2" width="24" height="24" rx="5" fill="currentColor" />
        <path d="M8 8h7a4 4 0 0 1 0 8h-3v4H8V8Zm4 5h3a1 1 0 0 0 0-2h-3v2Z" fill="#fff" />
      </svg>
      <span>PPTAgent1</span>
    </Link>
  );
}

export default function App() {
  return (
    <div className="app-shell">
      <header className="topbar">
        <Brand />
        <nav className="topnav" aria-label="Main navigation">
          <Link to="/" data-testid="projects-navigation">Projects</Link>
          <Link to="/projects/new" data-testid="new-project-navigation">New project</Link>
        </nav>
      </header>
      <main className="main-content">
        <Routes>
          <Route path="/" element={<ProjectList />} />
          <Route path="/projects/new" element={<ProjectSetup />} />
          <Route path="/projects/:projectId" element={<ProjectWorkspace />} />
          <Route path="*" element={<ProjectList />} />
        </Routes>
      </main>
    </div>
  );
}
