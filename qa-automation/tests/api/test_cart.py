import pytest


@pytest.mark.api
def test_cart_add_update_remove_flow(customer_client):
    products = customer_client.get("/api/products", params={"in_stock_only": True}).json()
    target = next(p for p in products if p["stock_quantity"] >= 3)

    add_resp = customer_client.post("/api/cart/items", json={"product_id": target["id"], "quantity": 1})
    assert add_resp.status_code == 201
    cart = add_resp.json()
    item = next(i for i in cart["items"] if i["product_id"] == target["id"])

    upd_resp = customer_client.put(f"/api/cart/items/{item['id']}", json={"quantity": 2})
    assert upd_resp.status_code == 200
    assert upd_resp.json()["item_count"] >= 2

    del_resp = customer_client.delete(f"/api/cart/items/{item['id']}")
    assert del_resp.status_code == 200
    assert all(i["id"] != item["id"] for i in del_resp.json()["items"])


@pytest.mark.api
def test_cart_invalid_quantity_rejected(customer_client):
    products = customer_client.get("/api/products", params={"in_stock_only": True}).json()
    resp = customer_client.post("/api/cart/items", json={"product_id": products[0]["id"], "quantity": 0})
    assert resp.status_code == 422


@pytest.mark.api
def test_cart_out_of_stock_product_rejected(customer_client):
    products = customer_client.get("/api/products").json()
    oos = next(p for p in products if p["stock_quantity"] == 0)
    resp = customer_client.post("/api/cart/items", json={"product_id": oos["id"], "quantity": 1})
    assert resp.status_code == 400
