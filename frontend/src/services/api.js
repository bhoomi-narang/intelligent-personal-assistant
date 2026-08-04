import axios from "axios";

/**
 * Single Axios instance for the entire application.
 *
 * Responsibilities:
 * 1. Set the backend base URL once.
 * 2. Attach the JWT to every outgoing request automatically (request interceptor).
 * 3. Detect an expired/invalid token via a global 401 response (response interceptor)
 *    and notify the rest of the app (AuthContext) without importing it directly.
 *
 * IMPORTANT: This file intentionally does NOT import AuthContext.
 * Importing AuthContext here would create a circular dependency
 * (AuthContext -> api.js -> AuthContext). Instead, on a 401 we dispatch
 * a "auth:logout" CustomEvent on `window`. AuthContext subscribes to this
 * event and performs the actual logout + redirect. This keeps api.js
 * fully decoupled from React state.
 */

const BASE_URL = "http://127.0.0.1:8000";

const api = axios.create({
  baseURL: BASE_URL,
});

// --- Request interceptor: attach JWT if present ---
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("access_token");
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// --- Response interceptor: handle expired/invalid JWT globally ---
api.interceptors.response.use(
  (response) => response,
  (error) => {
    const status = error?.response?.status;

    if (status === 401) {
      // Notify AuthContext to clear auth state and redirect.
      // We do NOT redirect here directly, because this file has no
      // knowledge of routing/React — that responsibility belongs to AuthContext.
      window.dispatchEvent(new CustomEvent("auth:logout"));
    }

    return Promise.reject(error);
  }
);

export default api;