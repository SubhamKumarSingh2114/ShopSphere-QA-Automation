import pytest


@pytest.mark.api
def test_checkout_empty_cart_fails(customer_client):
    # Ensure cart is empty first
    cart = customer_client.get("/api/cart").json()
    for item in cart["items"]:
        customer_client.delete(f"/api/cart/items/{item['id']}")

    resp = customer_client.post("/api/orders", json={"shipping_address": "123 Empty Cart St"})
    assert resp.status_code in (400, 422)


@pytest.mark.api
def test_pay_nonexistent_order_returns_404(customer_client):
    resp = customer_client.post("/api/payments", json={"order_id": 999999, "simulate_outcome": "SUCCESS"})
    assert resp.status_code == 404


@pytest.mark.api
def test_add_exceeding_stock_rejected(customer_client):
    products = customer_client.get("/api/products", params={"in_stock_only": True}).json()
    target = products[0]
    resp = customer_client.post(
        "/api/cart/items",
        json={"product_id": target["id"], "quantity": target["stock_quantity"] + 50},
    )
    assert resp.status_code in (400, 422)
