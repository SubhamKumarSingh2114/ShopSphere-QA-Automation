import pytest


@pytest.mark.api
def test_list_products_catalogue(api_client):
    resp = api_client.get("/api/products")
    assert resp.status_code == 200
    products = resp.json()
    assert len(products) >= 20


@pytest.mark.api
def test_get_valid_product_by_id(api_client):
    products = api_client.get("/api/products").json()
    first_id = products[0]["id"]
    resp = api_client.get(f"/api/products/{first_id}")
    assert resp.status_code == 200
    assert resp.json()["id"] == first_id


@pytest.mark.api
def test_get_nonexistent_product_returns_404(api_client):
    resp = api_client.get("/api/products/999999")
    assert resp.status_code == 404


@pytest.mark.api
def test_search_and_sort_products(api_client):
    resp = api_client.get("/api/products", params={"search": "Laptop", "sort_by": "price_asc"})
    assert resp.status_code == 200
    items = resp.json()
    assert len(items) >= 1
    assert any("laptop" in i["name"].lower() or "laptop" in (i["description"] or "").lower() for i in items)


@pytest.mark.api
@pytest.mark.parametrize("bad_payload", [
    {"name": "Bad Price", "price": -10, "stock_quantity": 5, "sku": "BAD-001"},
    {"name": "Bad Stock", "price": 10, "stock_quantity": -5, "sku": "BAD-002"},
])
def test_create_product_invalid_data(admin_client, bad_payload):
    resp = admin_client.post("/api/products", json=bad_payload)
    assert resp.status_code == 422
