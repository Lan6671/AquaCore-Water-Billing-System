import {
  createContext,
  useContext,
  useEffect,
  useState,
} from "react";

const AuthContext = createContext(null);

const STORAGE_KEY = "aquacore_user";
const TOKEN_KEY = "aquacore_access_token";

function clearStoredAuth() {
  localStorage.removeItem(STORAGE_KEY);
  sessionStorage.removeItem(TOKEN_KEY);
}

function isTokenExpired(token) {
  try {
    const payload = JSON.parse(
      atob(
        token.split(".")[1]
          .replace(/-/g, "+")
          .replace(/_/g, "/")
      )
    );

    if (typeof payload.exp !== "number") {
      return true;
    }

    return Date.now() >= payload.exp * 1000;
  } catch {
    return true;
  }
}

function getStoredUser() {
  try {
    const token = sessionStorage.getItem(TOKEN_KEY);
    const saved = localStorage.getItem(STORAGE_KEY);

    if (!token || !saved || isTokenExpired(token)) {
      clearStoredAuth();
      return null;
    }

    return JSON.parse(saved);
  } catch {
    clearStoredAuth();
    return null;
  }
}

export function AuthProvider({ children }) {
  const [user, setUser] = useState(getStoredUser);

  const logout = () => {
    clearStoredAuth();
    setUser(null);
  };

  const login = (userData) => {
    if (!userData.access_token) {
      throw new Error("Login response is missing access token.");
    }

    if (isTokenExpired(userData.access_token)) {
      throw new Error("Login token is invalid or expired.");
    }

    const authenticatedUser = {
      username: userData.username,
      role_id: userData.role_id,
      role_code: userData.role_code,
      role_name: userData.role_name,
    };

    sessionStorage.setItem(
      TOKEN_KEY,
      userData.access_token
    );

    localStorage.setItem(
      STORAGE_KEY,
      JSON.stringify(authenticatedUser)
    );

    setUser(authenticatedUser);
  };

  useEffect(() => {
    if (!user) return;

    const token = sessionStorage.getItem(TOKEN_KEY);

    if (!token || isTokenExpired(token)) {
      logout();
      return;
    }

    let payload;

    try {
      payload = JSON.parse(
        atob(
          token.split(".")[1]
            .replace(/-/g, "+")
            .replace(/_/g, "/")
        )
      );
    } catch {
      logout();
      return;
    }

    const remainingTime =
      payload.exp * 1000 - Date.now();

    if (remainingTime <= 0) {
      logout();
      return;
    }

    const timer = setTimeout(() => {
      logout();
    }, Math.min(remainingTime, 2147483647));

    return () => clearTimeout(timer);
  }, [user]);

  return (
    <AuthContext.Provider value={{ user, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);

  if (!context) {
    throw new Error(
      "useAuth must be used inside AuthProvider"
    );
  }

  return context;
}