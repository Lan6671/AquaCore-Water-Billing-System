import axios from "axios";

const TOKEN_KEY = "aquacore_access_token";
const USER_KEY = "aquacore_user";

const ALLOWED_ORIGINS = new Set([
  "http://127.0.0.1:8000",
  "http://localhost:8000",
  "https://aquacore-water-billing-system.onrender.com",
]);

const WRITE_METHODS = new Set([
  "POST",
  "PUT",
  "PATCH",
  "DELETE",
]);

function getRequestUrl(config) {
  const base = config?.baseURL || window.location.origin;
  return new URL(config?.url || "", base);
}

function getCurrentRole() {
  try {
    const storedUser = localStorage.getItem(USER_KEY);

    if (!storedUser) return "";

    const user = JSON.parse(storedUser);

    return String(user?.role_code || "").toUpperCase();
  } catch {
    return "";
  }
}

// =====================================================
// GLOBAL REQUEST SECURITY
// =====================================================

axios.interceptors.request.use((config) => {
  const url = getRequestUrl(config);
  const token = sessionStorage.getItem(TOKEN_KEY);

  const method = String(
    config.method || "GET"
  ).toUpperCase();

  const role = getCurrentRole();

  const isBackendRequest =
    ALLOWED_ORIGINS.has(url.origin);

  // DEMO: Block all backend write requests.
  if (
    isBackendRequest &&
    role === "DEMO" &&
    WRITE_METHODS.has(method)
  ) {
    return Promise.reject(
      new Error(
        "DEMO account is read-only. Changes are not permitted."
      )
    );
  }

  // Attach JWT only to approved backend origins.
  if (token && isBackendRequest) {
    config.headers.set(
      "Authorization",
      `Bearer ${token}`
    );
  }

  return config;
});

// =====================================================
// GLOBAL RESPONSE SECURITY
// =====================================================

axios.interceptors.response.use(
  (response) => response,

  (error) => {
    if (
      error.response?.status === 401 &&
      error.config
    ) {
      const url = getRequestUrl(error.config);

      const token =
        sessionStorage.getItem(TOKEN_KEY);

      const sentAuthorization =
        error.config.headers?.get?.(
          "Authorization"
        );

      const isAuthenticatedRequest =
        token &&
        sentAuthorization === `Bearer ${token}`;

      if (
        ALLOWED_ORIGINS.has(url.origin) &&
        url.pathname !== "/auth/login" &&
        isAuthenticatedRequest
      ) {
        sessionStorage.removeItem(TOKEN_KEY);
        localStorage.removeItem(USER_KEY);

        if (
          window.location.pathname !== "/login"
        ) {
          window.location.replace("/login");
        }
      }
    }

    return Promise.reject(error);
  }
);