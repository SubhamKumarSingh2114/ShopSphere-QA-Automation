import pytest


@pytest.mark.api
def test_place_order_and_cancel_restores_stock(customer_client):
    products = customer_client.get("/api/products", params={"in_stock_only": True}).json()
    target = next(p for p in products if p["stock_quantity"] >= 5)
    initial_stock = target["stock_quantity"]

    customer_client.post("/api/cart/items", json={"product_id": target["id"], "quantity": 2})
    order_resp = customer_client.post("/api/orders", json={"shipping_address": "100 QA Blvd, Test City"})
    assert order_resp.status_code == 201
    order = order_resp.json()
    assert order["status"] == "PENDING"
    assert float(order["total_amount"]) >= float(target["price"]) * 2

    after_order_stock = customer_client.get(f"/api/products/{target['id']}").json()["stock_quantity"]
    assert after_order_stock == initial_stock - 2

    cancel_resp = customer_client.post(f"/api/orders/{order['id']}/cancel")
    assert cancel_resp.status_code == 200
    assert cancel_resp.json()["status"] == "CANCELLED"

    restored_stock = customer_client.get(f"/api/products/{target['id']}").json()["stock_quantity"]
    assert restored_stock == initial_stock


@pytest.mark.api
def test_customer_cannot_access_other_customer_order(customer_client, second_customer_client):
    orders = customer_client.get("/api/orders").json()
    if orders:
        order_id = orders[0]["id"]
        resp = second_customer_client.get(f"/api/orders/{order_id}")
        assert resp.status_code == 403


@pytest.mark.api
def test_cannot_cancel_delivered_order(customer_client, admin_client):
    products = customer_client.get("/api/products", params={"in_stock_only": True}).json()
    target = next(p for p in products if p["stock_quantity"] >= 2)
    customer_client.post("/api/cart/items", json={"product_id": target["id"], "quantity": 1})
    order = customer_client.post("/api/orders", json={"shipping_address": "200 Delivery Rd"}).json()

    admin_client.put(f"/api/admin/orders/{order['id']}/status", json={"status": "DELIVERED"})
    cancel_resp = customer_client.post(f"/api/orders/{order['id']}/cancel")
    assert cancel_resp.status_code == 400
