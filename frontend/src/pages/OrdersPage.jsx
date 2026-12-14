import React, { useEffect, useState } from 'react';
import { api } from '../api';

export default function OrdersPage() {
  const [orders, setOrders] = useState([]);
  const [error, setError] = useState('');

  const loadOrders = () => {
    api.getOrders().then(setOrders).catch((err) => setError(err.message));
  };

  useEffect(() => {
    loadOrders();
  }, []);

  const handleCancel = async (orderId) => {
    setError('');
    try {
      await api.cancelOrder(orderId);
      loadOrders();
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div className="container">
      <h1 style={{ marginBottom: '1.25rem' }}>My Orders</h1>
      {error && <div className="alert alert-error">{error}</div>}
      {orders.length === 0 ? (
        <div className="card">No orders placed yet.</div>
      ) : (
        <div className="grid" data-testid="orders-list">
          {orders.map((o) => (
            <div key={o.id} className="card" data-testid={`order-card-${o.id}`}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.75rem' }}>
                <div>
                  <strong>{o.order_number}</strong>
                  <span style={{ marginLeft: '0.75rem', color: 'var(--muted)', fontSize: '0.85rem' }}>
                    {new Date(o.created_at).toLocaleString()}
                  </span>
                </div>
                <div style={{ display: 'flex', gap: '0.5rem', alignItems: 'center' }}>
                  <span className="badge badge-info">{o.status}</span>
                  <span className={`badge ${o.is_paid ? 'badge-success' : 'badge-warning'}`}>
                    {o.is_paid ? 'PAID (TEST)' : 'UNPAID'}
                  </span>
                </div>
              </div>
              <p style={{ fontSize: '0.9rem', color: 'var(--muted)', marginBottom: '0.5rem' }}>
                Ship to: {o.shipping_address}
              </p>
              <ul style={{ paddingLeft: '1.25rem', marginBottom: '0.75rem', fontSize: '0.9rem' }}>
                {o.items.map((item) => (
                  <li key={item.id}>
                    {item.product_name} × {item.quantity} @ ${Number(item.unit_price).toFixed(2)}
                  </li>
                ))}
              </ul>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <strong>Total: ${Number(o.total_amount).toFixed(2)}</strong>
                {['PENDING', 'CONFIRMED', 'PROCESSING'].includes(o.status) && (
                  <button
                    className="btn btn-danger"
                    data-testid={`cancel-order-${o.id}`}
                    onClick={() => handleCancel(o.id)}
                  >
                    Cancel Order
                  </button>
                )}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
