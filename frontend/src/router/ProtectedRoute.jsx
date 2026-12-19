import {
  Navigate,
  Outlet,
  useLocation,
} from "react-router-dom";

import { useAuth } from "../context/AuthContext";

export default function ProtectedRoute({
  allowedRoles = [],
}) {
  const { user } = useAuth();
  const location = useLocation();

  // Require authentication
  if (!user) {
    return (
      <Navigate
        to="/login"
        state={{ from: location }}
        replace
      />
    );
  }

  // Administrator has full frontend route access
  if (user.role_code === "ADMIN") {
    return <Outlet />;
  }

  // Enforce permissions for other roles
  if (
    allowedRoles.length > 0 &&
    !allowedRoles.includes(user.role_code)
  ) {
    return (
      <Navigate
        to="/dashboard"
        replace
      />
    );
  }

  return <Outlet />;
}