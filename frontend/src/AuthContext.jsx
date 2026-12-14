import React, { createContext, useContext, useEffect, useState } from 'react';
import { api } from './api';

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [cartCount, setCartCount] = useState(0);

  const refreshCartCount = async () => {
    const token = localStorage.getItem('shopsphere_token');
    if (!token) {
      setCartCount(0);
      return;
    }
    try {
      const cart = await api.getCart();
      setCartCount(cart.item_count || 0);
    } catch {
      setCartCount(0);
    }
  };

  useEffect(() => {
    const token = localStorage.getItem('shopsphere_token');
    if (!token) {
      setLoading(false);
      return;
    }
    api
      .me()
      .then((u) => {
        setUser(u);
        refreshCartCount();
      })
      .catch(() => {
        localStorage.removeItem('shopsphere_token');
        setUser(null);
      })
      .finally(() => setLoading(false));
  }, []);

  const login = async (email, password) => {
    const data = await api.login({ email, password });
    localStorage.setItem('shopsphere_token', data.access_token);
    setUser(data.user);
    await refreshCartCount();
    return data.user;
  };

  const register = async (email, full_name, password) => {
    return api.register({ email, full_name, password });
  };

  const logout = () => {
    localStorage.removeItem('shopsphere_token');
    setUser(null);
    setCartCount(0);
  };

  return (
    <AuthContext.Provider value={{ user, loading, cartCount, refreshCartCount, login, register, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  return useContext(AuthContext);
}
