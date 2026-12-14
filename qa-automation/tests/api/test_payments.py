import pytest


@pytest.mark.api
def test_simulated_payment_success_and_duplicate_prevention(customer_client):
    products = customer_client.get("/api/products", params={"in_stock_only": True}).json()
    target = next(p for p in products if p["stock_quantity"] >= 2)
    customer_client.post("/api/cart/items", json={"product_id": target["id"], "quantity": 1})
    order = customer_client.post("/api/orders", json={"shipping_address": "300 Payment Way"}).json()

    pay_resp = customer_client.post("/api/payments", json={"order_id": order["id"], "simulate_outcome": "SUCCESS"})
    assert pay_resp.status_code == 201
    payment = pay_resp.json()
    assert payment["status"] == "SUCCESS"
    assert payment["is_test_payment"] is True
    assert payment["transaction_reference"].startswith("TEST-TXN-")

    updated_order = customer_client.get(f"/api/orders/{order['id']}").json()
    assert updated_order["is_paid"] is True
    assert updated_order["status"] == "CONFIRMED"

    dup_resp = customer_client.post("/api/payments", json={"order_id": order["id"], "simulate_outcome": "SUCCESS"})
    assert dup_resp.status_code == 409


@pytest.mark.api
def test_simulated_payment_failed_does_not_mark_paid(customer_client):
    products = customer_client.get("/api/products", params={"in_stock_only": True}).json()
    target = next(p for p in products if p["stock_quantity"] >= 2)
    customer_client.post("/api/cart/items", json={"product_id": target["id"], "quantity": 1})
    order = customer_client.post("/api/orders", json={"shipping_address": "400 Decline St"}).json()

    pay_resp = customer_client.post("/api/payments", json={"order_id": order["id"], "simulate_outcome": "FAILED"})
    assert pay_resp.status_code == 201
    assert pay_resp.json()["status"] == "FAILED"

    updated_order = customer_client.get(f"/api/orders/{order['id']}").json()
    assert updated_order["is_paid"] is False
    assert updated_order["status"] == "PENDING"
