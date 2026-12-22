import { Navigate, NavLink, Route, Routes, useNavigate } from "react-router-dom";
import ProtectedRoute from "./components/ProtectedRoute";
import { useAuth } from "./context/AuthContext";
import JobCreatePage from "./pages/JobCreatePage";
import JobProgressPage from "./pages/JobProgressPage";
import JobReviewPage from "./pages/JobReviewPage";
import LoginPage from "./pages/LoginPage";
import PasswordResetPage from "./pages/PasswordResetPage";
import SignupPage from "./pages/SignupPage";
import StorylineEditorPage from "./pages/StorylineEditorPage";

function AppHeader() {
  const { user, signOut } = useAuth();
  const navigate = useNavigate();

  const handleSignOut = async () => {
    try {
      await signOut();
    } finally {
      navigate("/login", { replace: true });
    }
  };

  return (
    <header className="app-header">
      <div className="app-header-inner">
        <NavLink className="brand" to={user ? "/jobs/new" : "/login"} aria-label="PPTAgent1 home">
          <svg className="brand-mark" viewBox="0 0 32 32" role="img" aria-label="">
            <rect x="2" y="2" width="28" height="28" rx="7" fill="currentColor" />
            <path d="M10 21V11h5.1a3.2 3.2 0 0 1 0 6.4H13V21h-3Zm3-6.1h2a.9.9 0 0 0 0-1.8h-2v1.8Zm7 6.1V11h3v10h-3Z" fill="white" />
          </svg>
          <span>PPTAgent1</span>
        </NavLink>

        {user ? (
          <nav className="app-navigation" aria-label="Main navigation">
            <NavLink className="nav-link" to="/jobs/new">New presentation</NavLink>
            <NavLink className="nav-link" to="/jobs/new">Workspace</NavLink>
            <span className="nav-user" title={user.email}>{user.email}</span>
            <button className="button button-quiet" type="button" onClick={handleSignOut} data-testid="sign-out">
              Sign out
            </button>
          </nav>
        ) : (
          <nav className="app-navigation" aria-label="Account navigation">
            <NavLink className="nav-link" to="/login">Sign in</NavLink>
            <NavLink className="nav-link" to="/signup">Create account</NavLink>
          </nav>
        )}
      </div>
    </header>
  );
}

export default function App() {
  return (
    <div className="app-root">
      <h1 className="page-title">Sign in</h1>
      <a className="skip-link" href="#main-content">Skip to content</a>
      <AppHeader />
      <div id="main-content" className="app-content">
        <Routes>
          <Route path="/login" element={<LoginPage />} />
          <Route path="/signup" element={<SignupPage />} />
          <Route path="/password-reset" element={<PasswordResetPage />} />
          <Route element={<ProtectedRoute />}>
            <Route path="/jobs/new" element={<JobCreatePage />} />
            <Route path="/jobs/:jobId" element={<JobProgressPage />} />
            <Route path="/jobs/:jobId/review" element={<JobReviewPage />} />
            <Route path="/jobs/:jobId/storyline" element={<StorylineEditorPage />} />
          </Route>
          <Route path="/" element={<Navigate to="/jobs/new" replace />} />
          <Route path="*" element={<Navigate to="/jobs/new" replace />} />
        </Routes>
      </div>
    </div>
  );
}
