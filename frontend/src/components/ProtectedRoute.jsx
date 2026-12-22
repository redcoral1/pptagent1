import { Navigate, Outlet, useLocation } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function ProtectedRoute({ requiredRole }) {
  const { user, isLoading } = useAuth();
  const location = useLocation();

  if (isLoading) {
    return (
      <main className="page-shell" aria-busy="true">
        <p className="state-message" role="status" data-testid="auth-loading">
          Checking your session…
        </p>
      </main>
    );
  }

  if (!user) {
    return <Navigate to="/login" replace state={{ from: location }} />;
  }

  if (requiredRole && user.role !== requiredRole) {
    return (
      <main className="page-shell">
        <section className="state-panel" aria-labelledby="access-denied-title" data-testid="access-denied">
          <h1 id="access-denied-title" className="page-title">Access denied</h1>
          <p className="state-message" role="alert">
            Your account does not have permission to view this page.
          </p>
        </section>
      </main>
    );
  }

  return <Outlet />;
}
