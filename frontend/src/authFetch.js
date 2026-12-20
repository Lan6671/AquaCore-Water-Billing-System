const TOKEN_KEY = "aquacore_access_token";
const USER_KEY = "aquacore_user";

const ALLOWED_API_ORIGINS = new Set([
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

export async function authFetch(input, options = {}) {
  const requestUrl =
    input instanceof Request ? input.url : String(input);

  const url = new URL(requestUrl, window.location.origin);

  const headers = new Headers(
    options.headers ??
      (input instanceof Request ? input.headers : undefined)
  );

  const method = (
    options.method ??
    (input instanceof Request ? input.method : "GET")
  ).toUpperCase();

  const token = sessionStorage.getItem(TOKEN_KEY);
  const isAllowedAPI = ALLOWED_API_ORIGINS.has(url.origin);

  // =====================================================
  // DEMO READ-ONLY PROTECTION
  // =====================================================

  let currentUser = null;

  try {
    const storedUser = localStorage.getItem(USER_KEY);

    if (storedUser) {
      currentUser = JSON.parse(storedUser);
    }
  } catch {
    currentUser = null;
  }

  const isDemo = currentUser?.role_code === "DEMO";

  if (
    isDemo &&
    isAllowedAPI &&
    WRITE_METHODS.has(method)
  ) {
    throw new Error(
      "DEMO account is read-only. Data modifications are disabled."
    );
  }

  // =====================================================
  // AUTHENTICATION
  // =====================================================

  if (token && isAllowedAPI) {
    headers.set("Authorization", `Bearer ${token}`);
  }

  const response = await fetch(input, {
    ...options,
    headers,
  });

  // =====================================================
  // SESSION EXPIRATION HANDLING
  // =====================================================

  if (
    response.status === 401 &&
    isAllowedAPI &&
    url.pathname !== "/auth/login" &&
    token &&
    sessionStorage.getItem(TOKEN_KEY) === token
  ) {
    sessionStorage.removeItem(TOKEN_KEY);
    localStorage.removeItem(USER_KEY);

    window.location.replace("/login");
  }

  return response;
}