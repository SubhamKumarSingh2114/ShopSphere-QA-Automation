import React from 'react';
import { BrowserRouter, Link, Route, Routes } from 'react-router-dom';
import { AuthProvider, useAuth } from './AuthContext';
import ProductsPage from './pages/ProductsPage';
import LoginPage from './pages/LoginPage';
import RegisterPage from './pages/RegisterPage';
import CartPage from './pages/CartPage';
import CheckoutPage from './pages/CheckoutPage';
import OrdersPage from './pages/OrdersPage';
import AdminPage from './pages/AdminPage';

function Navbar() {
  const { user, cartCount, logout } = useAuth();
  return (
    <nav className="navbar">
      <Link to="/" className="brand">ShopSphere</Link>
      <div className="nav-links">
        <Link to="/" className="nav-link">Products</Link>
        {user ? (
          <>
            <Link to="/cart" className="nav-link" data-testid="nav-cart">Cart ({cartCount})</Link>
            <Link to="/orders" className="nav-link" data-testid="nav-orders">Orders</Link>
            {user.role === 'admin' && (
              <Link to="/admin" className="nav-link" data-testid="nav-admin">Admin</Link>
            )}
            <span style={{ fontSize: '0.85rem', color: 'var(--muted)' }}>{user.full_name}</span>
            <button className="btn btn-outline" data-testid="nav-logout" onClick={logout}>Logout</button>
          </>
        ) : (
          <>
            <Link to="/login" className="nav-link" data-testid="nav-login">Login</Link>
            <Link to="/register" className="btn btn-primary" data-testid="nav-register">Register</Link>
          </>
        )}
      </div>
    </nav>
  );
}

export default function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Navbar />
        <Routes>
          <Route path="/" element={<ProductsPage />} />
          <Route path="/login" element={<LoginPage />} />
          <Route path="/register" element={<RegisterPage />} />
          <Route path="/cart" element={<CartPage />} />
          <Route path="/checkout" element={<CheckoutPage />} />
          <Route path="/orders" element={<OrdersPage />} />
          <Route path="/admin" element={<AdminPage />} />
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  );
}
