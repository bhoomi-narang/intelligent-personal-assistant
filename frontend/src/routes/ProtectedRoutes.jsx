import { Navigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

/**
 * ProtectedRoute.jsx
 *
 * Wraps any route/page that requires authentication.
 *
 * Usage (in App.jsx):
 *   <Route
 *     path="/"
 *     element={
 *       <ProtectedRoute>
 *         <Home />
 *       </ProtectedRoute>
 *     }
 *   />   
 *
 * Behavior:
 * - While AuthContext is still checking localStorage (loading === true),
 *   render a lightweight loading state — avoids a flash-redirect to
 *   /login on a page refresh where the token actually exists.
 * - Once loading is done: if authenticated, render the protected children;
 *   otherwise redirect to /login.
 */
const ProtectedRoute = ({ children }) => {
  const { isAuthenticated, loading } = useAuth();

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <p className="text-gray-500 text-sm">Checking authentication...</p>
      </div>
    );
  }

  if (!isAuthenticated) {
    return <Navigate to="/login" replace />;
  }

  return children;
};

export default ProtectedRoute;