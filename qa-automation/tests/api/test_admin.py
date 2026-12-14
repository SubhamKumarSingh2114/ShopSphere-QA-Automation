import uuid
import pytest


@pytest.mark.api
def test_admin_dashboard_metrics(admin_client):
    resp = admin_client.get("/api/admin/dashboard")
    assert resp.status_code == 200
    data = resp.json()
    assert data["total_customers"] >= 3
    assert data["total_products"] >= 20
    assert "total_revenue" in data
    assert "low_stock_products" in data


@pytest.mark.api
def test_admin_product_crud(admin_client):
    sku = f"ADM-{uuid.uuid4().hex[:6].upper()}"
    create_resp = admin_client.post(
        "/api/products",
        json={
            "name": "Admin QA Monitor",
            "description": "Created by PyTest",
            "price": 199.99,
            "stock_quantity": 10,
            "sku": sku,
        },
    )
    assert create_resp.status_code == 201
    pid = create_resp.json()["id"]

    upd_resp = admin_client.put(f"/api/products/{pid}", json={"stock_quantity": 25})
    assert upd_resp.status_code == 200
    assert upd_resp.json()["stock_quantity"] == 25

    del_resp = admin_client.delete(f"/api/products/{pid}")
    assert del_resp.status_code == 200
