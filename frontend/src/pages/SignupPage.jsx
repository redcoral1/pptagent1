import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { signup } from "../services/api";

export default function SignupPage() {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({ email: "", password: "", confirmPassword: "" });
  const [errors, setErrors] = useState({});
  const [submitError, setSubmitError] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [createdUser, setCreatedUser] = useState(null);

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
    setCreatedUser(null);
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setSubmitError("");
    setCreatedUser(null);
    const email = formData.email.trim();
    const nextErrors = {};

    if (!email || email.length > 320 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      nextErrors.email = "Enter a valid email address.";
    }
    if (formData.password.length < 12 || formData.password.length > 128) {
      nextErrors.password = "Use a password between 12 and 128 characters.";
    }
    if (formData.confirmPassword !== formData.password) {
      nextErrors.confirmPassword = "Passwords do not match.";
    }

    setErrors(nextErrors);
    if (Object.keys(nextErrors).length > 0) return;

    setSubmitting(true);
    try {
      const user = await signup({ email, password: formData.password });
      if (!user?.id || !user?.email) {
        setSubmitError("The account response was incomplete. Please try again.");
        return;
      }
      setCreatedUser(user);
      setFormData((previous) => ({ ...previous, password: "", confirmPassword: "" }));
    } catch (error) {
      setSubmitError(error?.message || "Your account could not be created. Please try again.");
    } finally {
      setSubmitting(false);
    }
  };

  const handleGoToLogin = () => navigate("/login", { replace: true });

  return (
    <main className="auth-page" data-testid="signup-page">
      <section className="auth-panel" aria-labelledby="signup-title">
        <p className="eyebrow">PPTAgent1 workspace</p>
        <h1 className="page-title" id="signup-title">Create an account</h1>
        <p className="page-intro">Sign up to create and manage your presentations.</p>

        {createdUser ? (
          <section className="state-panel state-panel-success" aria-label="Account created" data-testid="signup-success">
            <h2>Account created</h2>
            <p>Your account for {createdUser.email} is ready. Sign in to continue.</p>
            <button className="button button-primary" type="button" onClick={handleGoToLogin} data-testid="signup-login">
              Go to sign in
            </button>
          </section>
        ) : (
          <form className="auth-form" onSubmit={handleSubmit} noValidate data-testid="signup-form">
            <label className="form-field">
              <span>Email</span>
              <input
                className="text-input"
                type="email"
                name="email"
                value={formData.email}
                onChange={handleChange}
                autoComplete="email"
                maxLength={320}
                required
                aria-invalid={Boolean(errors.email)}
                aria-describedby={errors.email ? "signup-email-error" : undefined}
                data-testid="signup-email"
              />
              {errors.email ? <span className="field-error" id="signup-email-error" role="alert">{errors.email}</span> : null}
            </label>
            <label className="form-field">
              <span>Password <span className="field-hint">12–128 characters</span></span>
              <input
                className="text-input"
                type="password"
                name="password"
                value={formData.password}
                onChange={handleChange}
                autoComplete="new-password"
                minLength={12}
                maxLength={128}
                required
                aria-invalid={Boolean(errors.password)}
                aria-describedby={errors.password ? "signup-password-error" : undefined}
                data-testid="signup-password"
              />
              {errors.password ? <span className="field-error" id="signup-password-error" role="alert">{errors.password}</span> : null}
            </label>
            <label className="form-field">
              <span>Confirm password</span>
              <input
                className="text-input"
                type="password"
                name="confirmPassword"
                value={formData.confirmPassword}
                onChange={handleChange}
                autoComplete="new-password"
                maxLength={128}
                required
                aria-invalid={Boolean(errors.confirmPassword)}
                aria-describedby={errors.confirmPassword ? "signup-confirm-error" : undefined}
                data-testid="signup-confirm-password"
              />
              {errors.confirmPassword ? <span className="field-error" id="signup-confirm-error" role="alert">{errors.confirmPassword}</span> : null}
            </label>
            {submitError ? <p className="state-message state-error" role="alert" data-testid="signup-error">{submitError}</p> : null}
            <button className="button button-primary" type="submit" disabled={submitting} data-testid="signup-submit">
              {submitting ? "Creating account…" : "Create account"}
            </button>
          </form>
        )}

        <p className="auth-links">Already have an account? <Link className="text-link" to="/login">Sign in</Link></p>
      </section>
    </main>
  );
}
