import { createContext, useContext, useEffect, useState } from "react";
import { authAPI } from "../services/api";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(() => {
    const saved = localStorage.getItem("ev_user");
    return saved ? JSON.parse(saved) : null;
  });
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    const token = localStorage.getItem("ev_token");
    if (token && !user) {
      setLoading(true);
      authAPI
        .me()
        .then((u) => {
          setUser(u);
          localStorage.setItem("ev_user", JSON.stringify(u));
        })
        .catch(() => {
          localStorage.removeItem("ev_token");
          localStorage.removeItem("ev_user");
          setUser(null);
        })
        .finally(() => setLoading(false));
    }
  }, []);

  const loginSuccess = (data) => {
    localStorage.setItem("ev_token", data.access_token);
    localStorage.setItem("ev_user", JSON.stringify(data.user));
    setUser(data.user);
  };

  const updateUser = (updated) => {
    localStorage.setItem("ev_user", JSON.stringify(updated));
    setUser(updated);
  };

  const logout = () => {
    localStorage.removeItem("ev_token");
    localStorage.removeItem("ev_user");
    setUser(null);
  };

  return (
    <AuthContext.Provider value={{ user, loading, loginSuccess, updateUser, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  return useContext(AuthContext);
}
