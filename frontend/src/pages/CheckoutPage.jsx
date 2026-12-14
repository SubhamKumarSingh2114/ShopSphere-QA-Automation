import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { api } from '../api';
import { useAuth } from '../AuthContext';

export default function CheckoutPage() {
  const { refreshCartCount } = useAuth();
  const navigate = useNavigate();
  const [address, setAddress] = useState('742 Evergreen Terrace, Springfield, IL 62704');
  const [outcome, setOutcome] = useState('SUCCESS');
  const [error, setError] = useState('');
  const [result, setResult] = useState(null);
  const [submitting, setSubmitting] = useState(false);

  const handleCheckout = async (e) => {
    e.preventDefault();
    setError('');
    setSubmitting(true);
    try {
      const order = await api.placeOrder(address);
      const payment = await api.payOrder(order.id, outcome);
      await refreshCartCount();
      setResult({ order, payment });
    } catch (err) {
      setError(err.message);
    } finally {
      setSubmitting(false);
    }
  };

  if (result) {
    return (
      <div className="container" style={{ maxWidth: 600 }}>
        <div className="card" data-testid="order-confirmation">
          <h2>{result.payment.status === 'SUCCESS' ? 'Order Confirmed!' : 'Order Placed (Payment Failed)'}</h2>
          <p style={{ margin: '0.75rem 0' }}>
            Order Number: <strong data-testid="confirmed-order-number">{result.order.order_number}</strong>
          </p>
          <p>
            Payment Status:{' '}
            <span className={`badge ${result.payment.status === 'SUCCESS' ? 'badge-success' : 'badge-danger'}`} data-testid="payment-status-badge">
              {result.payment.status}
            </span>
          </p>
          <p style={{ margin: '0.5rem 0', fontSize: '0.9rem', color: 'var(--muted)' }}>
            Test Transaction Ref: {result.payment.transaction_reference} (Simulated Test Payment)
          </p>
          <div style={{ marginTop: '1.25rem', display: 'flex', gap: '0.75rem' }}>
            <button className="btn btn-primary" onClick={() => navigate('/orders')}>View Order History</button>
            <button className="btn btn-outline" onClick={() => navigate('/')}>Continue Shopping</button>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="container" style={{ maxWidth: 540 }}>
      <div className="card">
        <h2 style={{ marginBottom: '1rem' }}>Checkout & Simulated Payment</h2>
        <div className="alert alert-success" style={{ background: '#eff6ff', color: '#1e40af', borderColor: '#bfdbfe' }}>
          <strong>Test Mode:</strong> No real financial transaction is processed.
        </div>
        {error && <div className="alert alert-error" data-testid="checkout-error">{error}</div>}
        <form onSubmit={handleCheckout}>
          <div className="form-group">
            <label htmlFor="address">Shipping Address</label>
            <input
              id="address"
              data-testid="shipping-address"
              className="input"
              value={address}
              onChange={(e) => setAddress(e.target.value)}
              required
              minLength={5}
            />
          </div>
          <div className="form-group">
            <label htmlFor="outcome">Simulated Payment Outcome</label>
            <select
              id="outcome"
              data-testid="payment-outcome"
              className="select"
              value={outcome}
              onChange={(e) => setOutcome(e.target.value)}
            >
              <option value="SUCCESS">Simulate Successful Payment (TEST_CARD)</option>
              <option value="FAILED">Simulate Failed Payment (Declined)</option>
            </select>
          </div>
          <button type="submit" className="btn btn-primary" style={{ width: '100%' }} data-testid="place-order-btn" disabled={submitting}>
            {submitting ? 'Processing...' : 'Place Order & Pay (Test)'}
          </button>
        </form>
      </div>
    </div>
  );
}
