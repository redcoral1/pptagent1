import { beforeEach, describe, expect, it, vi } from "vitest";
import { act, render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { logout, refreshAccessToken, setAccessToken } from "../services/api";
import { AuthProvider, useAuth } from "./AuthContext";

vi.mock("../services/api", () => ({
  logout: vi.fn(),
  refreshAccessToken: vi.fn(),
  setAccessToken: vi.fn()
}));

function dispatchEventInAct(event) {
  act(() => window.dispatchEvent(event));
}

function AuthStatus() {
  const { user, isLoading, signOut } = useAuth();

  return (
    <section>
      <p data-testid="auth-state">
        {isLoading ? "Checking session" : user?.email ?? "Signed out"}
      </p>
      <button type="button" onClick={signOut}>Sign out</button>
    </section>
  );
}

describe("AuthProvider", () => {
  beforeEach(async () => {
    vi.clearAllMocks();
    refreshAccessToken.mockResolvedValue({ access_token: "access-token" });
    logout.mockResolvedValue(null);
  });

  it("checks the session, accepts an authenticated user, and clears the session on sign out", async () => {
    const user = userEvent.setup();
    render(
      <AuthProvider>
        <AuthStatus />
      </AuthProvider>
    );

    expect(await screen.findByText("Signed out")).toBeInTheDocument();
    expect(refreshAccessToken).toHaveBeenCalledTimes(1);

    dispatchEventInAct(new CustomEvent("pptagent:authenticated", {
      detail: { user: { id: "user-1", email: "reader@example.com", role: "user" } }
    }));
    expect(await screen.findByText("reader@example.com")).toBeInTheDocument();

    await user.click(await screen.findByRole("button", { name: "Sign out" }));
    expect(logout).toHaveBeenCalledTimes(1);
    expect(await screen.findByText("Signed out")).toBeInTheDocument();
    expect(setAccessToken).toHaveBeenCalledWith(null);
  });

  it("clears the authenticated user when an unauthorized event is received", async () => {
    render(
      <AuthProvider>
        <AuthStatus />
      </AuthProvider>
    );

    expect(await screen.findByText("Signed out")).toBeInTheDocument();
    dispatchEventInAct(new CustomEvent("pptagent:authenticated", {
      detail: { user: { id: "user-2", email: "owner@example.com", role: "admin" } }
    }));
    expect(await screen.findByText("owner@example.com")).toBeInTheDocument();

    dispatchEventInAct(new Event("pptagent:unauthorized"));
    expect(await screen.findByText("Signed out")).toBeInTheDocument();
    expect(setAccessToken).toHaveBeenCalledWith(null);
  });
});