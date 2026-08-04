import api from "./api";

/**
 * authApi.js
 *
 * Isolates the exact request/response shape the backend expects for
 * authentication endpoints. If the backend contract ever changes,
 * only this file needs to change — nothing else in the app should
 * know or care about these details.
 *
 * Backend contract (confirmed):
 * - POST /auth/login   -> expects application/x-www-form-urlencoded
 *                          fields: username (email), password
 *                          returns: { access_token, token_type }
 * - POST /auth/signup  -> expects JSON { username, email, password }
 *                          returns: success response only (no token)
 */

/**
 * Logs a user in.
 * @param {{ email: string, password: string }} credentials
 * @returns {Promise<{ access_token: string, token_type: string }>}
 */
export const login = async ({ email, password }) => {
  const formData = new URLSearchParams();
  // Backend's OAuth2PasswordRequestForm expects the field name "username",
  // even though we are passing the user's email into it.
  formData.append("username", email);
  formData.append("password", password);

  const response = await api.post("/auth/login", formData, {
    headers: {
      "Content-Type": "application/x-www-form-urlencoded",
    },
  });

  return response.data; // { access_token, token_type }
};

/**
 * Registers a new user. Does NOT log the user in automatically —
 * caller (Signup page) is responsible for redirecting to /login after success.
 * @param {{ username: string, email: string, password: string }} payload
 */
export const signup = async ({ username, email, password }) => {
  const response = await api.post("/auth/signup", {
    username,
    email,
    password,
  });

  return response.data; // success response, shape defined by backend
};