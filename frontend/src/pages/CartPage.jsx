import React, { useEffect, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { api } from '../api';
import { useAuth } from '../AuthContext';

export default function CartPage() {
  const { refreshCartCount } = useAuth();
  const navigate = useNavigate();
  const [cart, setCart] = useState(null);
  const [error, setError] = useState('');

  const loadCart = async () => {
    try {
      const data = await api.getCart();
      setCart(data);
      await refreshCartCount();
    } catch (err) {
      setError(err.message);
    }
  };

  useEffect(() => {
    loadCart();
  }, []);

  const handleUpdateQty = async (itemId, newQty) => {
    setError('');
    try {
      const data = await api.updateCartItem(itemId, newQty);
      setCart(data);
      await refreshCartCount();
    } catch (err) {
      setError(err.message);
    }
  };

  const handleRemove = async (itemId) => {
    setError('');
    try {
      const data = await api.removeCartItem(itemId);
      setCart(data);
      await refreshCartCount();
    } catch (err) {
      setError(err.message);
    }
  };

  if (!cart) return <div className="container">Loading cart...</div>;

  return (
    <div className="container">
      <h1 style={{ marginBottom: '1.25rem' }}>Shopping Cart</h1>
      {error && <div className="alert alert-error" data-testid="cart-error">{error}</div>}

      {cart.items.length === 0 ? (
        <div className="card" data-testid="empty-cart">
          <p style={{ marginBottom: '1rem', color: 'var(--muted)' }}>Your shopping cart is empty.</p>
          <Link to="/" className="btn btn-primary">Browse Products</Link>
        </div>
      ) : (
        <div className="card">
          <table className="table">
            <thead>
              <tr>
                <th>Product</th>
                <th>Unit Price</th>
                <th>Quantity</th>
                <th>Subtotal</th>
                <th>Action</th>
              </tr>
            </thead>
            <tbody>
              {cart.items.map((item) => (
                <tr key={item.id} data-testid={`cart-item-${item.id}`}>
                  <td>{item.product_name}</td>
                  <td>${Number(item.unit_price).toFixed(2)}</td>
                  <td>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                      <button
                        className="btn btn-outline"
                        data-testid={`qty-dec-${item.id}`}
                        disabled={item.quantity <= 1}
                        onClick={() => handleUpdateQty(item.id, item.quantity - 1)}
                      >
                        -
                      </button>
                      <span data-testid={`qty-val-${item.id}`}>{item.quantity}</span>
                      <button
                        className="btn btn-outline"
                        data-testid={`qty-inc-${item.id}`}
                        disabled={item.quantity >= item.available_stock}
                        onClick={() => handleUpdateQty(item.id, item.quantity + 1)}
                      >
                        +
                      </button>
                    </div>
                  </td>
                  <td>${Number(item.subtotal).toFixed(2)}</td>
                  <td>
                    <button
                      className="btn btn-danger"
                      data-testid={`remove-item-${item.id}`}
                      onClick={() => handleRemove(item.id)}
                    >
                      Remove
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>

          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: '1.5rem' }}>
            <div>
              <strong>Total: <span data-testid="cart-total">${Number(cart.total).toFixed(2)}</span></strong>
            </div>
            <button className="btn btn-primary" data-testid="proceed-checkout" onClick={() => navigate('/checkout')}>
              Proceed to Checkout
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
