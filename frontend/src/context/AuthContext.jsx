import {
  createContext,
  useContext,
  useState,
  useEffect,
  useCallback,
} from "react";
import { useNavigate } from "react-router-dom";
import * as authApi from "../services/authApi";

/**
 * AuthContext.jsx
 *
 * Single source of truth for authentication state across the app.
 *
 * Scope (deliberately minimal, matching current backend):
 * - token: the raw JWT string (or null)
 * - isAuthenticated: derived boolean, true when a token exists
 * - username: optional, persisted client-side only for greeting purposes
 *   (the backend has no /me endpoint, so this is NOT verified against
 *   the server — it is purely a UI convenience set at login/signup time)
 * - loading: true only during the initial mount, while we check
 *   localStorage for an existing token. Prevents a flash-redirect to
 *   /login on page refresh before we've had a chance to read storage.
 *
 * No user object, no refresh tokens, no /me calls — intentionally,
 * per current backend contract.
 */

const AuthContext = createContext(undefined);

const TOKEN_KEY = "access_token";
const USERNAME_KEY = "username";

export const AuthProvider = ({ children }) => {
  const [token, setToken] = useState(null);
  const [username, setUsername] = useState(null);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  // Restore auth state from localStorage on initial mount.
  useEffect(() => {
    const storedToken = localStorage.getItem(TOKEN_KEY);
    const storedUsername = localStorage.getItem(USERNAME_KEY);

    if (storedToken) {
      setToken(storedToken);
    }
    if (storedUsername) {
      setUsername(storedUsername);
    }
    setLoading(false);
  }, []);

  const logout = useCallback(() => {
    localStorage.removeItem(TOKEN_KEY);
    localStorage.removeItem(USERNAME_KEY);
    setToken(null);
    setUsername(null);
    navigate("/login", { replace: true });
  }, [navigate]);

  // Listen for the global "auth:logout" event dispatched by api.js
  // whenever any request receives a 401. This is how api.js (which has
  // no access to this context) triggers a logout.
  useEffect(() => {
    const handleForcedLogout = () => logout();
    window.addEventListener("auth:logout", handleForcedLogout);
    return () => window.removeEventListener("auth:logout", handleForcedLogout);
  }, [logout]);

  const login = useCallback(async ({ email, password }) => {
    const data = await authApi.login({ email, password });
    // Backend returns only { access_token, token_type } — no user object.
    localStorage.setItem(TOKEN_KEY, data.access_token);
    localStorage.setItem(USERNAME_KEY, data.user.username);
    setToken(data.access_token);
    setUsername(data.user.username);
    return data;
  }, []);

  const signup = useCallback(async ({ username: uname, email, password }) => {
    // Backend does NOT log the user in on signup — this just registers them.
    // Caller (Signup page) is responsible for redirecting to /login afterward.
    return authApi.signup({ username: uname, email, password });
  }, []);

  const value = {
    token,
    username,
    isAuthenticated: Boolean(token),
    loading,
    login,
    signup,
    logout,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error("useAuth must be used within an AuthProvider");
  }
  return context;
};
