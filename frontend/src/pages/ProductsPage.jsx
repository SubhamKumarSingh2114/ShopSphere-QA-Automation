import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { api } from '../api';
import { useAuth } from '../AuthContext';

export default function ProductsPage() {
  const { user, refreshCartCount } = useAuth();
  const navigate = useNavigate();
  const [products, setProducts] = useState([]);
  const [categories, setCategories] = useState([]);
  const [search, setSearch] = useState('');
  const [categoryId, setCategoryId] = useState('');
  const [sortBy, setSortBy] = useState('');
  const [message, setMessage] = useState('');
  const [error, setError] = useState('');
  const [selectedProduct, setSelectedProduct] = useState(null);

  const loadProducts = async () => {
    try {
      const data = await api.getProducts({ search, category_id: categoryId, sort_by: sortBy });
      setProducts(data);
    } catch (err) {
      setError(err.message);
    }
  };

  useEffect(() => {
    api.getCategories().then(setCategories).catch(() => {});
  }, []);

  useEffect(() => {
    loadProducts();
  }, [search, categoryId, sortBy]);

  const handleAddToCart = async (productId) => {
    setError('');
    setMessage('');
    if (!user) {
      navigate('/login');
      return;
    }
    try {
      await api.addToCart(productId, 1);
      await refreshCartCount();
      setMessage('Added product to cart!');
      setTimeout(() => setMessage(''), 2500);
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div className="container">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.25rem', flexWrap: 'wrap', gap: '1rem' }}>
        <h1>Product Catalog</h1>
        <div style={{ display: 'flex', gap: '0.75rem', flexWrap: 'wrap' }}>
          <input
            type="text"
            className="input"
            placeholder="Search products..."
            data-testid="product-search"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            style={{ width: 220 }}
          />
          <select
            className="select"
            data-testid="category-filter"
            value={categoryId}
            onChange={(e) => setCategoryId(e.target.value)}
            style={{ width: 180 }}
          >
            <option value="">All Categories</option>
            {categories.map((c) => (
              <option key={c.id} value={c.id}>{c.name}</option>
            ))}
          </select>
          <select
            className="select"
            data-testid="price-sort"
            value={sortBy}
            onChange={(e) => setSortBy(e.target.value)}
            style={{ width: 170 }}
          >
            <option value="">Sort: Newest</option>
            <option value="price_asc">Price: Low to High</option>
            <option value="price_desc">Price: High to Low</option>
          </select>
        </div>
      </div>

      {message && <div className="alert alert-success" data-testid="catalog-message">{message}</div>}
      {error && <div className="alert alert-error" data-testid="catalog-error">{error}</div>}

      <div className="grid grid-3" data-testid="product-grid">
        {products.map((p) => (
          <div key={p.id} className="card" data-testid={`product-card-${p.id}`} style={{ display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'start', marginBottom: '0.5rem' }}>
                <span className="badge badge-info">{p.category?.name || 'General'}</span>
                {p.stock_quantity > 0 ? (
                  <span className="badge badge-success">In Stock ({p.stock_quantity})</span>
                ) : (
                  <span className="badge badge-danger">Out of Stock</span>
                )}
              </div>
              <h3 style={{ marginBottom: '0.35rem', cursor: 'pointer' }} onClick={() => setSelectedProduct(p)}>
                {p.name}
              </h3>
              <p style={{ color: 'var(--muted)', fontSize: '0.88rem', marginBottom: '0.75rem' }}>
                {p.description}
              </p>
            </div>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: '0.75rem' }}>
              <strong style={{ fontSize: '1.15rem' }}>${Number(p.price).toFixed(2)}</strong>
              <button
                className="btn btn-primary"
                data-testid={`add-to-cart-${p.id}`}
                disabled={p.stock_quantity <= 0}
                onClick={() => handleAddToCart(p.id)}
              >
                {p.stock_quantity > 0 ? 'Add to Cart' : 'Unavailable'}
              </button>
            </div>
          </div>
        ))}
      </div>

      {selectedProduct && (
        <div
          style={{
            position: 'fixed', inset: 0, background: 'rgba(15,23,42,0.5)',
            display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 50,
          }}
          onClick={() => setSelectedProduct(null)}
        >
          <div className="card" style={{ maxWidth: 480, width: '90%' }} onClick={(e) => e.stopPropagation()}>
            <h2>{selectedProduct.name}</h2>
            <p style={{ color: 'var(--muted)', margin: '0.5rem 0' }}>SKU: {selectedProduct.sku}</p>
            <p style={{ margin: '0.75rem 0' }}>{selectedProduct.description}</p>
            <p style={{ fontWeight: 700, fontSize: '1.2rem', marginBottom: '1rem' }}>
              ${Number(selectedProduct.price).toFixed(2)} • Stock: {selectedProduct.stock_quantity}
            </p>
            <div style={{ display: 'flex', gap: '0.75rem', justifyContent: 'flex-end' }}>
              <button className="btn btn-outline" onClick={() => setSelectedProduct(null)}>Close</button>
              <button
                className="btn btn-primary"
                disabled={selectedProduct.stock_quantity <= 0}
                onClick={() => {
                  handleAddToCart(selectedProduct.id);
                  setSelectedProduct(null);
                }}
              >
                Add to Cart
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
