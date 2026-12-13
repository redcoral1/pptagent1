const API_BASE = '/api';

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, options);
  const contentType = response.headers && response.headers.get ? response.headers.get('content-type') : '';
  let payload = null;
  if (contentType && contentType.includes('application/json')) {
    payload = await response.json();
  } else if (response.status !== 204) {
    const text = await response.text();
    payload = text ? { message: text } : null;
  }
  if (!response.ok) {
    const detail = payload && (payload.message || payload.detail || payload.error);
    throw new Error(detail || `Request failed (${response.status})`);
  }
  return payload;
}

function jsonOptions(method, body) {
  return { method, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) };
}

export const fetchProjects = () => request('/projects');
export const createProject = (payload) => request('/projects', jsonOptions('POST', payload));
export const fetchProject = (projectId) => request(`/projects/${encodeURIComponent(projectId)}`);
export const deleteProject = (projectId) => request(`/projects/${encodeURIComponent(projectId)}`, { method: 'DELETE' });

export function uploadTemplate(projectId, file) {
  const body = new FormData();
  body.append('file', file);
  return request(`/projects/${encodeURIComponent(projectId)}/template`, { method: 'POST', body });
}

export function uploadSources(projectId, files) {
  const body = new FormData();
  files.forEach((file) => body.append('files', file));
  return request(`/projects/${encodeURIComponent(projectId)}/sources`, { method: 'POST', body });
}

export const startTemplateAnalysis = (projectId) => request(`/projects/${encodeURIComponent(projectId)}/template-analysis`, { method: 'POST' });
export const fetchTemplateProfile = (projectId) => request(`/projects/${encodeURIComponent(projectId)}/template-analysis`);
export const startExtraction = (projectId) => request(`/projects/${encodeURIComponent(projectId)}/extraction`, { method: 'POST' });
export const fetchContent = (projectId, filters = {}) => {
  const query = new URLSearchParams();
  Object.entries(filters).forEach(([key, value]) => {
    if (value !== '' && value !== undefined && value !== null) query.set(key, String(value));
  });
  const suffix = query.toString();
  return request(`/projects/${encodeURIComponent(projectId)}/content${suffix ? `?${suffix}` : ''}`);
};
export const startClassification = (projectId) => request(`/projects/${encodeURIComponent(projectId)}/classification`, { method: 'POST' });
export const fetchConflicts = (projectId) => request(`/projects/${encodeURIComponent(projectId)}/conflicts`);
export const saveConflictResolutions = (projectId, resolutions) => request(`/projects/${encodeURIComponent(projectId)}/conflicts`, jsonOptions('PUT', { resolutions }));
export const createPlan = (projectId) => request(`/projects/${encodeURIComponent(projectId)}/plan`, { method: 'POST' });
export const savePlan = (projectId, items, approved) => request(`/projects/${encodeURIComponent(projectId)}/plan`, jsonOptions('PUT', { items, approved }));
export const fetchMappings = (projectId) => request(`/projects/${encodeURIComponent(projectId)}/mappings`);
export const saveMappings = (projectId, items) => request(`/projects/${encodeURIComponent(projectId)}/mappings`, jsonOptions('PUT', { items }));
export const startGeneration = (projectId) => request(`/projects/${encodeURIComponent(projectId)}/generate`, { method: 'POST' });
export const fetchRuns = (projectId) => request(`/projects/${encodeURIComponent(projectId)}/runs`);
export const fetchRun = (projectId, runId) => request(`/projects/${encodeURIComponent(projectId)}/runs/${encodeURIComponent(runId)}`);
export const fetchSlides = (projectId, runId) => request(`/projects/${encodeURIComponent(projectId)}/runs/${encodeURIComponent(runId)}/slides`);
export const regenerateSlide = (projectId, slideId, payload) => request(`/projects/${encodeURIComponent(projectId)}/slides/${encodeURIComponent(slideId)}/regenerate`, jsonOptions('POST', payload));

export async function downloadOutput(projectId, outputId) {
  const response = await fetch(`${API_BASE}/projects/${encodeURIComponent(projectId)}/outputs/${encodeURIComponent(outputId)}/download`);
  if (!response.ok) {
    let message = `Download failed (${response.status})`;
    try {
      const payload = await response.json();
      message = payload.message || payload.detail || message;
    } catch (_error) {
      // Keep the useful status-based error when the server did not return JSON.
    }
    throw new Error(message);
  }
  return response.blob();
}
