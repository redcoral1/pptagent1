import { useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { confirmPasswordReset, requestPasswordReset } from "../services/api";

export default function PasswordResetPage() {
  const [searchParams] = useSearchParams();
  const [formData, setFormData] = useState({ email: "", token: searchParams.get("token") || "", new_password: "" });
  const [errors, setErrors] = useState({});
  const [submitError, setSubmitError] = useState("");
  const [message, setMessage] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const isConfirmation = Boolean(searchParams.get("token"));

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
    setMessage("");
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setSubmitError("");
    setMessage("");
    const nextErrors = {};

    if (isConfirmation) {
      if (formData.token.length < 32 || formData.token.length > 512) {
        nextErrors.token = "The reset token must be between 32 and 512 characters.";
      }
      if (formData.new_password.length < 12 || formData.new_password.length > 128) {
        nextErrors.new_password = "Use a password between 12 and 128 characters.";
      }
    } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formData.email.trim()) || formData.email.trim().length > 320) {
      nextErrors.email = "Enter a valid email address.";
    }

    setErrors(nextErrors);
    if (Object.keys(nextErrors).length > 0) return;

    setSubmitting(true);
    try {
      const result = isConfirmation
        ? await confirmPasswordReset({ token: formData.token, new_password: formData.new_password })
        : await requestPasswordReset({ email: formData.email.trim() });
      setMessage(result?.message || (isConfirmation
        ? "Password reset completed. You can now sign in."
        : "If an account exists, a reset link has been sent."));
      if (isConfirmation) setFormData((previous) => ({ ...previous, new_password: "" }));
    } catch (error) {
      setSubmitError(error?.message || "Your password reset request could not be completed.");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <main className="auth-page" data-testid="password-reset-page">
      <section className="auth-panel" aria-labelledby="password-reset-title">
        <p className="eyebrow">Account recovery</p>
        <h1 className="page-title" id="password-reset-title">{isConfirmation ? "Set a new password" : "Reset your password"}</h1>
        <p className="page-intro">{isConfirmation ? "Choose a new password to regain access to your account." : "Request a reset link. The response is the same whether or not an account exists."}</p>
        <form className="auth-form" onSubmit={handleSubmit} noValidate data-testid="password-reset-form">
          {isConfirmation ? (
            <>
              <label className="form-field">
                <span>Reset token</span>
                <input className="text-input" type="text" name="token" value={formData.token} onChange={handleChange} minLength={32} maxLength={512} required aria-invalid={Boolean(errors.token)} aria-describedby={errors.token ? "reset-token-error" : undefined} data-testid="reset-token" />
                {errors.token ? <span className="field-error" id="reset-token-error" role="alert">{errors.token}</span> : null}
              </label>
              <label className="form-field">
                <span>New password</span>
                <input className="text-input" type="password" name="new_password" value={formData.new_password} onChange={handleChange} autoComplete="new-password" minLength={12} maxLength={128} required aria-invalid={Boolean(errors.new_password)} aria-describedby={errors.new_password ? "reset-password-error" : undefined} data-testid="reset-new-password" />
                {errors.new_password ? <span className="field-error" id="reset-password-error" role="alert">{errors.new_password}</span> : null}
              </label>
            </>
          ) : (
            <label className="form-field">
              <span>Email</span>
              <input className="text-input" type="email" name="email" value={formData.email} onChange={handleChange} autoComplete="email" maxLength={320} required aria-invalid={Boolean(errors.email)} aria-describedby={errors.email ? "reset-email-error" : undefined} data-testid="reset-email" />
              {errors.email ? <span className="field-error" id="reset-email-error" role="alert">{errors.email}</span> : null}
            </label>
          )}
          {submitError ? <p className="state-message state-error" role="alert" data-testid="password-reset-error">{submitError}</p> : null}
          {message ? <p className="state-message state-success" role="status" data-testid="password-reset-success">{message}</p> : null}
          <button className="button button-primary" type="submit" disabled={submitting} data-testid="password-reset-submit">
            {submitting ? "Submitting…" : isConfirmation ? "Update password" : "Send reset request"}
          </button>
        </form>
        <p className="auth-links"><Link className="text-link" to="/login">Return to sign in</Link></p>
      </section>
    </main>
  );
}
