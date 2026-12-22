import { createContext, useCallback, useContext, useEffect, useMemo, useState } from "react";
import { logout as logoutRequest, refreshAccessToken, setAccessToken } from "../services/api";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [isLoading, setIsLoading] = useState(true);

  const clearSession = useCallback(() => {
    setAccessToken(null);
    setUser(null);
  }, []);

  const acceptAuthenticatedUser = useCallback((event) => {
    const authenticatedUser = event?.detail?.user;
    if (authenticatedUser && typeof authenticatedUser === "object") {
      setUser(authenticatedUser);
    }
  }, []);

  useEffect(() => {
    let active = true;
    const handleUnauthorized = () => {
      if (active) clearSession();
    };

    window.addEventListener("pptagent:authenticated", acceptAuthenticatedUser);
    window.addEventListener("pptagent:unauthorized", handleUnauthorized);

    refreshAccessToken()
      .then(() => {
        if (active) setUser(null);
      })
      .catch(() => {
        if (active) clearSession();
      })
      .finally(() => {
        if (active) setIsLoading(false);
      });

    return () => {
      active = false;
      window.removeEventListener("pptagent:authenticated", acceptAuthenticatedUser);
      window.removeEventListener("pptagent:unauthorized", handleUnauthorized);
    };
  }, [acceptAuthenticatedUser, clearSession]);

  const signOut = useCallback(async () => {
    try {
      await logoutRequest();
    } finally {
      clearSession();
    }
  }, [clearSession]);

  const value = useMemo(() => ({ user, isLoading, signOut, clearSession }), [user, isLoading, signOut, clearSession]);
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error("useAuth must be used within an AuthProvider.");
  }
  return context;
}
