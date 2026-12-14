import pytest


@pytest.mark.api
@pytest.mark.security
def test_protected_endpoint_without_token_returns_401(api_client):
    resp = api_client.get("/api/auth/me")
    assert resp.status_code == 401


@pytest.mark.api
@pytest.mark.security
def test_invalid_jwt_returns_401(api_client):
    api_client.set_token("invalid.jwt.token")
    resp = api_client.get("/api/orders")
    assert resp.status_code == 401


@pytest.mark.api
@pytest.mark.security
def test_customer_cannot_access_admin_dashboard(customer_client):
    resp = customer_client.get("/api/admin/dashboard")
    assert resp.status_code == 403


@pytest.mark.api
@pytest.mark.security
def test_customer_cannot_create_product(customer_client):
    resp = customer_client.post(
        "/api/products",
        json={"name": "Hack", "price": 1.0, "stock_quantity": 1, "sku": "HACK-1"},
    )
    assert resp.status_code == 403
