import React, { useEffect, useState } from 'react';
import { api } from '../api';
import { useAuth } from '../AuthContext';

export default function AdminPage() {
  const { user } = useAuth();
  const [dashboard, setDashboard] = useState(null);
  const [orders, setOrders] = useState([]);
  const [products, setProducts] = useState([]);
  const [categories, setCategories] = useState([]);
  const [error, setError] = useState('');
  const [message, setMessage] = useState('');

  // New product form
  const [name, setName] = useState('');
  const [price, setPrice] = useState('');
  const [stock, setStock] = useState('');
  const [sku, setSku] = useState('');
  const [categoryId, setCategoryId] = useState('');

  const loadAll = async () => {
    try {
      const [d, o, p, c] = await Promise.all([
        api.getDashboard(),
        api.getAdminOrders(),
        api.getProducts(),
        api.getCategories(),
      ]);
      setDashboard(d);
      setOrders(o);
      setProducts(p);
      setCategories(c);
    } catch (err) {
      setError(err.message);
    }
  };

  useEffect(() => {
    if (user?.role === 'admin') {
      loadAll();
    }
  }, [user]);

  if (!user || user.role !== 'admin') {
    return (
      <div className="container">
        <div className="alert alert-error" data-testid="access-denied">
          Access Denied: Administrator privileges are required to view this page.
        </div>
      </div>
    );
  }

  const handleCreateProduct = async (e) => {
    e.preventDefault();
    setError('');
    setMessage('');
    try {
      await api.createProduct({
        name,
        description: 'Added via Admin Dashboard',
        price: Number(price),
        stock_quantity: Number(stock),
        sku,
        category_id: categoryId ? Number(categoryId) : null,
      });
      setName('');
      setPrice('');
      setStock('');
      setSku('');
      setMessage('Product created successfully!');
      loadAll();
    } catch (err) {
      setError(err.message);
    }
  };

  const handleStockUpdate = async (productId, newStock) => {
    setError('');
    try {
      await api.updateProduct(productId, { stock_quantity: Number(newStock) });
      setMessage('Inventory updated!');
      loadAll();
    } catch (err) {
      setError(err.message);
    }
  };

  const handleOrderStatus = async (orderId, status) => {
    setError('');
    try {
      await api.updateOrderStatus(orderId, status);
      setMessage('Order status updated!');
      loadAll();
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div className="container">
      <h1 style={{ marginBottom: '1.25rem' }}>Admin Dashboard</h1>
      {error && <div className="alert alert-error">{error}</div>}
      {message && <div className="alert alert-success" data-testid="admin-message">{message}</div>}

      {dashboard && (
        <div className="grid grid-4" style={{ marginBottom: '1.5rem' }} data-testid="admin-kpis">
          <div className="card">
            <div style={{ color: 'var(--muted)', fontSize: '0.85rem' }}>Total Customers</div>
            <strong style={{ fontSize: '1.5rem' }}>{dashboard.total_customers}</strong>
          </div>
          <div className="card">
            <div style={{ color: 'var(--muted)', fontSize: '0.85rem' }}>Total Products</div>
            <strong style={{ fontSize: '1.5rem' }}>{dashboard.total_products}</strong>
          </div>
          <div className="card">
            <div style={{ color: 'var(--muted)', fontSize: '0.85rem' }}>Total Orders</div>
            <strong style={{ fontSize: '1.5rem' }}>{dashboard.total_orders}</strong>
          </div>
          <div className="card">
            <div style={{ color: 'var(--muted)', fontSize: '0.85rem' }}>Test Revenue</div>
            <strong style={{ fontSize: '1.5rem' }}>${Number(dashboard.total_revenue).toFixed(2)}</strong>
          </div>
        </div>
      )}

      <div className="card" style={{ marginBottom: '1.5rem' }}>
        <h3 style={{ marginBottom: '1rem' }}>Add New Product</h3>
        <form onSubmit={handleCreateProduct} style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(160px, 1fr))', gap: '0.75rem' }}>
          <input className="input" data-testid="admin-prod-name" placeholder="Product Name" value={name} onChange={(e) => setName(e.target.value)} required />
          <input className="input" data-testid="admin-prod-sku" placeholder="SKU (e.g. TEST-001)" value={sku} onChange={(e) => setSku(e.target.value)} required />
          <input className="input" data-testid="admin-prod-price" type="number" step="0.01" min="0" placeholder="Price" value={price} onChange={(e) => setPrice(e.target.value)} required />
          <input className="input" data-testid="admin-prod-stock" type="number" min="0" placeholder="Stock" value={stock} onChange={(e) => setStock(e.target.value)} required />
          <select className="select" data-testid="admin-prod-category" value={categoryId} onChange={(e) => setCategoryId(e.target.value)}>
            <option value="">Category</option>
            {categories.map((c) => <option key={c.id} value={c.id}>{c.name}</option>)}
          </select>
          <button type="submit" className="btn btn-primary" data-testid="admin-create-prod-btn">Add Product</button>
        </form>
      </div>

      <div className="card" style={{ marginBottom: '1.5rem' }}>
        <h3 style={{ marginBottom: '1rem' }}>Inventory Management</h3>
        <table className="table">
          <thead>
            <tr><th>ID</th><th>Name</th><th>SKU</th><th>Price</th><th>Stock</th><th>Quick Restock</th></tr>
          </thead>
          <tbody>
            {products.slice(0, 10).map((p) => (
              <tr key={p.id}>
                <td>{p.id}</td>
                <td>{p.name}</td>
                <td>{p.sku}</td>
                <td>${Number(p.price).toFixed(2)}</td>
                <td>{p.stock_quantity}</td>
                <td>
                  <button
                    className="btn btn-outline"
                    data-testid={`restock-${p.id}`}
                    onClick={() => handleStockUpdate(p.id, p.stock_quantity + 10)}
                  >
                    +10 Stock
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="card">
        <h3 style={{ marginBottom: '1rem' }}>Order Management</h3>
        <table className="table">
          <thead>
            <tr><th>Order #</th><th>Total</th><th>Paid</th><th>Status</th><th>Update Status</th></tr>
          </thead>
          <tbody>
            {orders.map((o) => (
              <tr key={o.id}>
                <td>{o.order_number}</td>
                <td>${Number(o.total_amount).toFixed(2)}</td>
                <td>{o.is_paid ? 'Yes' : 'No'}</td>
                <td><span className="badge badge-info">{o.status}</span></td>
                <td>
                  <select
                    className="select"
                    value={o.status}
                    onChange={(e) => handleOrderStatus(o.id, e.target.value)}
                    style={{ width: 160 }}
                  >
                    {['PENDING', 'CONFIRMED', 'PROCESSING', 'SHIPPED', 'DELIVERED', 'CANCELLED'].map((s) => (
                      <option key={s} value={s}>{s}</option>
                    ))}
                  </select>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
