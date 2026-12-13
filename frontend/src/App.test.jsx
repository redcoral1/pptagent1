import React from 'react';
import { describe, expect, it, vi } from 'vitest';
import { fireEvent, render, screen } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import ProjectList from './pages/ProjectList.jsx';
import ProjectSetup from './pages/ProjectSetup.jsx';

function jsonResponse(body, status = 200) {
  return { ok: status >= 200 && status < 300, status, headers: { get: () => 'application/json' }, json: async () => body, text: async () => JSON.stringify(body) };
}

describe('PPTAgent1 project workflow', () => {
  it('renders the Projects heading and a fetched project row', async () => {
    vi.mocked(globalThis.fetch).mockResolvedValueOnce(jsonResponse({ items: [{ id: 'project-1', name: 'Quarterly outlook', workflow_stage: 'setup', status: 'active', updated_at: '2025-01-01T10:00:00Z' }], total: 1 }));
    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><ProjectList /></MemoryRouter>);
    expect(await screen.findByRole('heading', { name: 'Projects' })).toBeTruthy();
    expect(await screen.findByRole('link', { name: 'Quarterly outlook' })).toBeTruthy();
    expect(await screen.findByText('setup')).toBeTruthy();
  });

  it('shows a useful validation error and does not submit when the project name is missing', async () => {
    const fetchSpy = vi.mocked(globalThis.fetch);
    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><ProjectSetup /></MemoryRouter>);
    fireEvent.change(await screen.findByLabelText(/purpose/i), { target: { value: 'Explain quarterly performance' } });
    fireEvent.change(await screen.findByLabelText(/audience/i), { target: { value: 'Leadership team' } });
    fireEvent.click(await screen.findByRole('button', { name: 'Create project' }));
    expect(await screen.findByRole('alert')).toHaveTextContent('Enter a project name.');
    expect(fetchSpy).not.toHaveBeenCalled();
  });

  it('shows the empty-project state after an empty response', async () => {
    vi.mocked(globalThis.fetch).mockResolvedValueOnce(jsonResponse({ items: [], total: 0 }));
    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><ProjectList /></MemoryRouter>);
    expect(await screen.findByRole('heading', { name: 'Projects' })).toBeTruthy();
    expect(await screen.findByText('No projects yet')).toBeTruthy();
  });

  it('shows a server error state when the project list request fails', async () => {
    vi.mocked(globalThis.fetch).mockResolvedValueOnce(jsonResponse({ message: 'Service unavailable' }, 503));
    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><ProjectList /></MemoryRouter>);
    expect(await screen.findByRole('alert')).toHaveTextContent('Service unavailable');
  });
});
