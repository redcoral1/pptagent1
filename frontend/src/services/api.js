const API_ROOT = "/api";
let accessToken = null;

export class ApiError extends Error {
  constructor(message, status, details = null) {
    super(message);
    this.name = "ApiError";
    this.status = status;
    this.details = details;
  }
}

export function setAccessToken(token) {
  accessToken = typeof token === "string" && token.length > 0 ? token : null;
}

export function getAccessToken() {
  return accessToken;
}

function notifyUnauthorized() {
  if (typeof window !== "undefined") {
    window.dispatchEvent(new Event("pptagent:unauthorized"));
  }
}

async function parseResponse(response) {
  if (response.status === 204) return null;
  const contentType = response.headers.get("content-type") || "";
  if (contentType.includes("application/json")) {
    try {
      return await response.json();
    } catch {
      return null;
    }
  }
  return response.text();
}

function errorMessage(body, status) {
  if (body && typeof body === "object") {
    if (typeof body.message === "string") return body.message;
    if (typeof body.detail === "string") return body.detail;
    if (typeof body.error === "string") return body.error;
  }
  return `Request failed (${status})`;
}

async function refreshForRetry() {
  const response = await fetch("/auth/refresh", {
    method: "POST",
    credentials: "include"
  });
  const body = await parseResponse(response);
  if (!response.ok || !body || typeof body.access_token !== "string") {
    setAccessToken(null);
    notifyUnauthorized();
    throw new ApiError(errorMessage(body, response.status), response.status, body);
  }
  setAccessToken(body.access_token);
  return body.access_token;
}

async function request(path, options = {}, settings = {}) {
  const protectedRequest = settings.protectedRequest ?? path.startsWith(`${API_ROOT}/`);
  const mayRefresh = settings.mayRefresh !== false;
  const headers = new Headers(options.headers || {});
  const isFormData = typeof FormData !== "undefined" && options.body instanceof FormData;
  if (options.body != null && !isFormData && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }
  if (protectedRequest && accessToken) {
    headers.set("Authorization", `Bearer ${accessToken}`);
  }

  const response = await fetch(path, {
    ...options,
    headers,
    credentials: "include"
  });

  if (response.status === 401 && protectedRequest && mayRefresh) {
    try {
      const renewedToken = await refreshForRetry();
      const retryHeaders = new Headers(options.headers || {});
      if (options.body != null && !isFormData && !retryHeaders.has("Content-Type")) {
        retryHeaders.set("Content-Type", "application/json");
      }
      retryHeaders.set("Authorization", `Bearer ${renewedToken}`);
      const retryResponse = await fetch(path, {
        ...options,
        headers: retryHeaders,
        credentials: "include"
      });
      const retryBody = await parseResponse(retryResponse);
      if (retryResponse.status === 401) {
        setAccessToken(null);
        notifyUnauthorized();
      }
      if (!retryResponse.ok) {
        throw new ApiError(errorMessage(retryBody, retryResponse.status), retryResponse.status, retryBody);
      }
      return retryBody;
    } catch (error) {
      if (error instanceof ApiError) throw error;
      setAccessToken(null);
      notifyUnauthorized();
      throw error;
    }
  }

  const body = await parseResponse(response);
  if (response.status === 401 && protectedRequest) {
    setAccessToken(null);
    notifyUnauthorized();
  }
  if (!response.ok) {
    throw new ApiError(errorMessage(body, response.status), response.status, body);
  }
  return body;
}

function jsonBody(value) {
  return JSON.stringify(value);
}

export const signup = (data) => request("/auth/signup", { method: "POST", body: jsonBody(data) }, { protectedRequest: false });
export const login = (data) => request("/auth/login", { method: "POST", body: jsonBody(data) }, { protectedRequest: false });
export const refreshAccessToken = () => refreshForRetry();
export const logout = () => request("/auth/logout", { method: "POST" }, { protectedRequest: false });
export const requestPasswordReset = (data) => request("/auth/password-reset/request", { method: "POST", body: jsonBody(data) }, { protectedRequest: false });
export const confirmPasswordReset = (data) => request("/auth/password-reset/confirm", { method: "POST", body: jsonBody(data) }, { protectedRequest: false });

export const createJob = (brief) => request(`${API_ROOT}/jobs`, { method: "POST", body: jsonBody(brief) });
export const getJob = (jobId) => request(`${API_ROOT}/jobs/${encodeURIComponent(jobId)}`, { method: "GET" });
export const uploadSource = (jobId, file, assetKind) => {
  const body = new FormData();
  body.append("file", file);
  body.append("asset_kind", assetKind);
  return request(`${API_ROOT}/jobs/${encodeURIComponent(jobId)}/sources`, { method: "POST", body });
};
export const reviewSource = (jobId, assetId, factDecisions) => request(`${API_ROOT}/jobs/${encodeURIComponent(jobId)}/sources/${encodeURIComponent(assetId)}/review`, { method: "POST", body: jsonBody({ fact_decisions: factDecisions }) });
export const analyzeTemplate = (jobId, assetId) => request(`${API_ROOT}/jobs/${encodeURIComponent(jobId)}/template/analyze`, { method: "POST", body: jsonBody({ asset_id: assetId }) });
export const submitClarifications = (jobId, answers, proceed) => request(`${API_ROOT}/jobs/${encodeURIComponent(jobId)}/clarifications`, { method: "POST", body: jsonBody({ answers, proceed }) });
export const generateStoryline = (jobId) => request(`${API_ROOT}/jobs/${encodeURIComponent(jobId)}/storyline/generate`, { method: "POST" });
export const getStoryline = (jobId) => request(`${API_ROOT}/jobs/${encodeURIComponent(jobId)}/storyline`, { method: "GET" });
export const updateStoryline = (jobId, storyline) => request(`${API_ROOT}/jobs/${encodeURIComponent(jobId)}/storyline`, { method: "PUT", body: jsonBody(storyline) });
export const setSlideLock = (jobId, slideId, isLocked) => request(`${API_ROOT}/jobs/${encodeURIComponent(jobId)}/slides/${encodeURIComponent(slideId)}/lock`, { method: "PATCH", body: jsonBody({ is_locked: isLocked }) });
export const updateSlideElement = (jobId, slideId, elementId, content, isLocked) => {
  const payload = { content };
  if (typeof isLocked === "boolean") payload.is_locked = isLocked;
  return request(`${API_ROOT}/jobs/${encodeURIComponent(jobId)}/slides/${encodeURIComponent(slideId)}/elements/${encodeURIComponent(elementId)}`, { method: "PATCH", body: jsonBody(payload) });
};
export const generatePresentation = (jobId) => request(`${API_ROOT}/jobs/${encodeURIComponent(jobId)}/generate`, { method: "POST", body: jsonBody({ scope: "deck" }) });
export const regeneratePresentation = (jobId, scope, targetIds, instruction) => request(`${API_ROOT}/jobs/${encodeURIComponent(jobId)}/regenerate`, { method: "POST", body: jsonBody({ scope, target_ids: targetIds, instruction }) });
export const retryJobStage = (jobId, stage) => request(`${API_ROOT}/jobs/${encodeURIComponent(jobId)}/retry`, { method: "POST", body: jsonBody({ stage }) });
export const getQualityFindings = (jobId) => request(`${API_ROOT}/jobs/${encodeURIComponent(jobId)}/qa`, { method: "GET" });
export const approveArtifact = (jobId, artifactId) => request(`${API_ROOT}/jobs/${encodeURIComponent(jobId)}/approve`, { method: "POST", body: jsonBody({ artifact_id: artifactId }) });
export const getArtifactVersions = (jobId) => request(`${API_ROOT}/jobs/${encodeURIComponent(jobId)}/versions`, { method: "GET" });

export async function exportArtifact(jobId, format) {
  const path = `${API_ROOT}/jobs/${encodeURIComponent(jobId)}/export?format=${encodeURIComponent(format)}`;
  const response = await fetch(path, {
    method: "GET",
    headers: accessToken ? { Authorization: `Bearer ${accessToken}` } : {},
    credentials: "include"
  });
  if (response.status === 401) {
    setAccessToken(null);
    notifyUnauthorized();
    throw new ApiError("Your session has expired. Please sign in again.", 401);
  }
  if (!response.ok) {
    const body = await parseResponse(response);
    throw new ApiError(errorMessage(body, response.status), response.status, body);
  }
  return { blob: await response.blob(), headers: response.headers };
}

export const registerComponentManifest = (data) => request(`${API_ROOT}/admin/components`, { method: "POST", body: jsonBody(data) });

export const api = {
  signup,
  login,
  refreshAccessToken,
  logout,
  requestPasswordReset,
  confirmPasswordReset,
  createJob,
  getJob,
  uploadSource,
  reviewSource,
  analyzeTemplate,
  submitClarifications,
  generateStoryline,
  getStoryline,
  updateStoryline,
  setSlideLock,
  updateSlideElement,
  generatePresentation,
  regeneratePresentation,
  retryJobStage,
  getQualityFindings,
  approveArtifact,
  getArtifactVersions,
  exportArtifact,
  registerComponentManifest
};
