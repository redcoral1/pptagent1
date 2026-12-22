import { useState } from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import { login, setAccessToken } from "../services/api";

export default function LoginPage() {
  const navigate = useNavigate();
  const location = useLocation();
  const [formData, setFormData] = useState({ email: "", password: "" });
  const [errors, setErrors] = useState({});
  const [submitError, setSubmitError] = useState("");
  const [submitting, setSubmitting] = useState(false);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
    setErrors((prev) => {
      const { [name]: _omitted, ...rest } = prev;
      return rest;
    });
    setSubmitError("");
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setSubmitError("");
    const nextErrors = {};
    const email = formData.email.trim();
    if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || email.length > 320) {
      nextErrors.email = "Enter a valid email address.";
    }
    if (!formData.password || formData.password.length > 128) {
      nextErrors.password = "Enter your password (up to 128 characters).";
    }
    setErrors(nextErrors);
    if (Object.keys(nextErrors).length > 0) return;

    setSubmitting(true);
    try {
      const result = await login({ email, password: formData.password });
      if (!result || typeof result.access_token !== "string" || !result.user) {
        setSubmitError("The sign-in response was incomplete. Please try again.");
        return;
      }
      setAccessToken(result.access_token);
      if (typeof window !== "undefined") {
        window.dispatchEvent(new CustomEvent("pptagent:authenticated", { detail: { user: result.user } }));
      }
      const destination = location.state?.from?.pathname || "/jobs/new";
      navigate(destination, { replace: true, state: { authenticatedUser: result.user } });
    } catch (error) {
      setSubmitError(error?.message || "Sign in failed. Check your details and try again.");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <main className="auth-page" data-testid="login-page">
      <section className="auth-panel" aria-labelledby="login-title">
        <p className="eyebrow">PPTAgent1 workspace</p>
        <h1 className="page-title" id="login-title">Sign in</h1>
        <p className="page-intro">Access your presentations and continue where you left off.</p>
        <form className="auth-form" onSubmit={handleSubmit} noValidate data-testid="login-form">
          <label className="form-field">
            <span>Email</span>
            <input className="text-input" type="email" name="email" value={formData.email} onChange={handleChange} autoComplete="email" maxLength={320} required aria-invalid={Boolean(errors.email)} aria-describedby={errors.email ? "login-email-error" : undefined} data-testid="login-email" />
            {errors.email ? <span className="field-error" id="login-email-error" role="alert">{errors.email}</span> : null}
          </label>
          <label className="form-field">
            <span>Password</span>
            <input className="text-input" type="password" name="password" value={formData.password} onChange={handleChange} autoComplete="current-password" maxLength={128} required aria-invalid={Boolean(errors.password)} aria-describedby={errors.password ? "login-password-error" : undefined} data-testid="login-password" />
            {errors.password ? <span className="field-error" id="login-password-error" role="alert">{errors.password}</span> : null}
          </label>
          {submitError ? <p className="state-message state-error" role="alert" data-testid="login-error">{submitError}</p> : null}
          <button className="button button-primary" type="submit" disabled={submitting} data-testid="login-submit">
            {submitting ? "Signing in…" : "Sign in"}
          </button>
        </form>
        <nav className="auth-links" aria-label="Account help">
          <Link className="text-link" to="/password-reset">Forgot password?</Link>
          <span>New to PPTAgent1? <Link className="text-link" to="/signup">Create an account</Link></span>
        </nav>
      </section>
    </main>
  );
}
