const API_BASE = (import.meta.env.VITE_API_BASE || '').replace(/\/+$/, '');

async function request(path, options = {}) {
  const token = localStorage.getItem('shopsphere_token');
  const headers = {
    'Content-Type': 'application/json',
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
    ...options.headers,
  };

  const res = await fetch(`${API_BASE}${path}`, { ...options, headers });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new Error(data.detail || `Request failed with status ${res.status}`);
  }
  return data;
}

export const api = {
  // Auth
  register: (body) => request('/api/auth/register', { method: 'POST', body: JSON.stringify(body) }),
  login: (body) => request('/api/auth/login', { method: 'POST', body: JSON.stringify(body) }),
  me: () => request('/api/auth/me'),

  // Products
  getCategories: () => request('/api/products/categories'),
  getProducts: (params = {}) => {
    const qs = new URLSearchParams();
    if (params.search) qs.set('search', params.search);
    if (params.category_id) qs.set('category_id', params.category_id);
    if (params.sort_by) qs.set('sort_by', params.sort_by);
    if (params.in_stock_only) qs.set('in_stock_only', 'true');
    const query = qs.toString();
    return request(`/api/products${query ? `?${query}` : ''}`);
  },
  getProduct: (id) => request(`/api/products/${id}`),
  createProduct: (body) => request('/api/products', { method: 'POST', body: JSON.stringify(body) }),
  updateProduct: (id, body) => request(`/api/products/${id}`, { method: 'PUT', body: JSON.stringify(body) }),
  deleteProduct: (id) => request(`/api/products/${id}`, { method: 'DELETE' }),

  // Cart
  getCart: () => request('/api/cart'),
  addToCart: (product_id, quantity = 1) =>
    request('/api/cart/items', { method: 'POST', body: JSON.stringify({ product_id, quantity }) }),
  updateCartItem: (itemId, quantity) =>
    request(`/api/cart/items/${itemId}`, { method: 'PUT', body: JSON.stringify({ quantity }) }),
  removeCartItem: (itemId) => request(`/api/cart/items/${itemId}`, { method: 'DELETE' }),

  // Orders & Payments
  placeOrder: (shipping_address) =>
    request('/api/orders', { method: 'POST', body: JSON.stringify({ shipping_address }) }),
  getOrders: () => request('/api/orders'),
  getOrder: (id) => request(`/api/orders/${id}`),
  cancelOrder: (id) => request(`/api/orders/${id}/cancel`, { method: 'POST' }),
  payOrder: (order_id, simulate_outcome = 'SUCCESS') =>
    request('/api/payments', {
      method: 'POST',
      body: JSON.stringify({ order_id, simulate_outcome, payment_method: 'TEST_CARD' }),
    }),

  // Admin
  getDashboard: () => request('/api/admin/dashboard'),
  getAdminOrders: () => request('/api/admin/orders'),
  updateOrderStatus: (id, status) =>
    request(`/api/admin/orders/${id}/status`, { method: 'PUT', body: JSON.stringify({ status }) }),
  getCustomers: () => request('/api/admin/customers'),
};
